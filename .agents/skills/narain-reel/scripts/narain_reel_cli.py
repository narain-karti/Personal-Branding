#!/usr/bin/env python3
"""
narain_reel_cli.py — Programmatic helper CLI for the `narain-reel` skill.
Subcommands:
  probe    Inspect video specs, rotation metadata, loudness, and SNR -> JSON
  palette  Extract dominant studio color clusters from footage -> JSON
  prep     Single-pass rotation bake, CFR 30fps, integer-frame cuts, cinema grade & voice chain -> dir
  mix      Auto-leveled BGM + 9 dB lookahead duck + silence drops + peak-aligned Viewcci SFX + foley -> dual WAVs
  safezone Overlay IG 3:4 Grid (y:240-1680) + bottom-right UI rail (x>910, y:1170-1680) -> JPG sheet
  qa       Full ffprobe + ebur128 + per-section RMS + outro delta + 16-frame rendered QA sheet -> dir
"""
import argparse, json, math, os, subprocess, sys, tempfile, wave
import numpy as np

SR = 48000
FPS = 30

# Exact peak transient times (seconds) measured from Viewcci Sound Effects/
SFX_PEAKS = {
    "click.mp3": ("Popup sounds/Click.MP3", 0.165),
    "pop (bubbly).mp3": ("Popup sounds/Pop (bubbly).MP3", 0.171),
    "pop (deeper).mp3": ("Popup sounds/Pop (deeper).MP3", 0.081),
    "pop.mp3": ("Popup sounds/Pop.MP3", 0.051),
    "magic reveal.mp3": ("Reveal sounds/Magic Reveal.MP3", 0.162),
    "reveal (vine boom).mp3": ("Reveal sounds/Reveal (Vine Boom).mp3", 0.326),
    "reveal 2.mp3": ("Reveal sounds/Reveal 2.MP3", 0.164),
    "reveal.mp3": ("Reveal sounds/Reveal.MP3", 0.100),
    "riser (fades out).mp3": ("Suspense sounds/Riser (fades out).MP3", 3.608),
    "riser (long).mp3": ("Suspense sounds/Riser (long).MP3", 5.854),
    "riser 2.mp3": ("Suspense sounds/Riser 2.MP3", 1.606),
    "riser.mp3": ("Suspense sounds/Riser.MP3", 3.815),
    "camera shutter (cinematic).mp3": ("Transition sounds/Camera Shutter (cinematic).MP3", 0.343),
    "camera shutter.mp3": ("Transition sounds/Camera Shutter.MP3", 0.130),
    "transition (build up).mp3": ("Transition sounds/Transition (build up).MP3", 1.085),
    "transition (riser).mp3": ("Transition sounds/Transition (riser).MP3", 0.327),
    "whoosh (cinematic).mp3": ("Zoom sounds/Whoosh (cinematic).MP3", 0.788),
    "whoosh (deep).mp3": ("Zoom sounds/Whoosh (deep).MP3", 0.186),
    "whoosh 2.mp3": ("Zoom sounds/Whoosh 2.MP3", 0.137),
    "whoosh.mp3": ("Zoom sounds/Whoosh.MP3", 0.159),
}

GRADE_FLT = (
    "hqdn3d=1.2:1.2:4:4,"
    "curves=master='0/0 0.08/0.055 0.28/0.265 0.52/0.54 0.78/0.805 1/0.98',"
    "eq=saturation=1.12,"
    "colorbalance=rs=-0.03:gs=0.00:bs=0.05:rm=0.025:gm=0.00:bm=-0.01:rh=-0.035:gh=-0.01:bh=0.00,"
    "unsharp=5:5:0.78:3:3:0.0"
)
VOICE_FLT = (
    "highpass=f=80,"
    "acompressor=threshold=-20dB:ratio=2.5:attack=15:release=120:makeup=2.2,"
    "equalizer=f=6800:t=q:w=2.0:g=-2.5,"
    "equalizer=f=4200:t=q:w=1.2:g=1.6"
)
BGM_CARVE_FLT = "highpass=f=55,equalizer=f=1800:t=q:w=1.8:g=-4.5,equalizer=f=3200:t=q:w=1.6:g=-3.8"


def run_json(cmd):
    return json.loads(subprocess.check_output(cmd, text=True))


def ebur128(path):
    r = subprocess.run(["ffmpeg", "-hide_banner", "-i", path, "-af", "ebur128=peak=true", "-f", "null", "-"],
                       capture_output=True, text=True, encoding="utf-8", errors="replace").stderr
    sm = r[r.rfind("Summary:"):] if "Summary:" in r else r
    out = {}
    for k in ("I:", "LRA:", "Peak:"):
        for ln in sm.splitlines():
            if ln.strip().startswith(k):
                out[k.rstrip(":")] = ln.strip().split(None, 1)[1]
    return out


def decode_f32(path, af=None, start=0.0, dur=None, ch=2):
    cmd = ["ffmpeg", "-v", "error"]
    if start > 0:
        cmd += ["-ss", f"{start:.4f}"]
    cmd += ["-i", path]
    if dur is not None:
        cmd += ["-t", f"{dur:.4f}"]
    if af:
        cmd += ["-af", af]
    cmd += ["-ar", str(SR), "-ac", str(ch), "-f", "f32le", "-"]
    raw = subprocess.run(cmd, check=True, stdout=subprocess.PIPE).stdout
    arr = np.frombuffer(raw, dtype=np.float32)
    return arr.reshape(-1, ch).copy() if ch > 1 else arr.copy()


def load_wav16(path):
    with wave.open(path, "rb") as wf:
        a = np.frombuffer(wf.readframes(wf.getnframes()), dtype=np.int16).astype(np.float32) / 32768.0
        ch = wf.getnchannels()
        arr = a.reshape(-1, ch)
        return np.repeat(arr, 2, axis=1) if ch == 1 else arr.copy()


def write_wav16(path, arr):
    os.makedirs(os.path.dirname(os.path.abspath(path)), exist_ok=True)
    arr = np.clip(arr, -0.9999, 0.9999)
    with wave.open(path, "wb") as wf:
        wf.setnchannels(2); wf.setsampwidth(2); wf.setframerate(SR)
        wf.writeframes((arr * 32767.0).astype(np.int16).tobytes())


def soft_limit(arr, ceiling=0.815):
    peak = float(np.max(np.abs(arr)))
    if peak <= ceiling:
        return arr
    out = arr.copy()
    knee = ceiling * 0.86
    span = ceiling - knee
    over = np.abs(out) > knee
    mag = np.abs(out[over])
    out[over] = np.sign(out[over]) * (knee + span * np.tanh((mag - knee) / max(span, 1e-6)))
    return out


def rms_db(arr, s, e):
    seg = arr[int(s * SR):min(len(arr), int(e * SR))]
    if len(seg) == 0:
        return -99.0
    return 20.0 * math.log10(max(float(np.sqrt(np.mean(seg ** 2))), 1e-8))


def resolve_audio_lib(hint):
    cands = [hint] if hint else []
    cur = os.path.abspath(os.getcwd())
    for _ in range(4):
        cands.append(os.path.join(cur, "04_Audio_Libraries"))
        cur = os.path.dirname(cur)
    for c in cands:
        if c and os.path.isdir(c):
            return c
    raise FileNotFoundError("Could not find 04_Audio_Libraries/. Pass --audio-lib <path>.")


def find_bgm(audio_lib, query):
    if os.path.isfile(query):
        return query
    ql = query.lower()
    bgm_root = os.path.join(audio_lib, "Viewcci Background Songs")
    for r, _, fs in os.walk(bgm_root):
        for f in fs:
            if ql in f.lower():
                return os.path.join(r, f)
    raise FileNotFoundError(f"BGM matching {query!r} not found under {bgm_root}")


# ── Procedural stereo foley bank (V11.5 exact synths) ──
def synth_foley(name, seed=11, freq=1046.5):
    rng = np.random.default_rng(seed)
    if name == "scissor_snip":
        t = np.arange(int(0.095 * SR), dtype=np.float32) / SR
        sig = rng.normal(0, 1, len(t)).astype(np.float32) * np.exp(-t * 95.0) * 0.55
        sig += (0.48 * np.sin(2 * math.pi * 4320 * t) * np.exp(-t * 58.0)
                + 0.30 * np.sin(2 * math.pi * 6180 * t) * np.exp(-t * 72.0))
    elif name == "paper_slap":
        t = np.arange(int(0.18 * SR), dtype=np.float32) / SR
        crack = rng.normal(0, 1, len(t)).astype(np.float32) * np.exp(-t * 48.0)
        body = np.convolve(crack, np.ones(14, dtype=np.float32) / 14.0, mode="same")
        thump = 0.85 * np.sin(2 * math.pi * (125.0 - 55.0 * (t / 0.18)) * t) * np.exp(-t * 24.0)
        sig = 0.55 * crack * np.exp(-t * 85.0) + 0.80 * body + thump
    elif name == "rubber_stamp_slam":
        t = np.arange(int(0.28 * SR), dtype=np.float32) / SR
        sig = (np.sin(2 * math.pi * (108.0 * np.exp(-t * 8.5) + 38.0) * t) * np.exp(-t * 11.0)
               + 0.65 * np.sin(2 * math.pi * 240.0 * t) * np.exp(-t * 36.0)
               + rng.normal(0, 1, len(t)).astype(np.float32) * np.exp(-t * 62.0) * 0.42)
    elif name == "neural_zap":
        t = np.arange(int(0.16 * SR), dtype=np.float32) / SR
        f = 420.0 + 1850.0 * np.exp(-t * 22.0)
        sig = (np.sin(2 * math.pi * f * t) * np.exp(-t * 24.0) * 0.65
               + rng.normal(0, 1, len(t)).astype(np.float32) * np.exp(-t * 70.0) * 0.35)
    elif name == "cash_shimmer":
        t = np.arange(int(0.55 * SR), dtype=np.float32) / SR
        sig = np.zeros_like(t)
        for fr, dl in [(1318.5, 0.0), (1760.0, 0.045), (2093.0, 0.09), (2637.0, 0.14), (3136.0, 0.19)]:
            m = t >= dl
            sig[m] += np.sin(2 * math.pi * fr * (t[m] - dl)) * np.exp(-(t[m] - dl) * 7.5) * 0.32
    elif name == "padlock_clank":
        t = np.arange(int(0.24 * SR), dtype=np.float32) / SR
        sig = (np.sin(2 * math.pi * 1680 * t) * np.exp(-t * 55.0) * 0.52
               + np.sin(2 * math.pi * 2460 * t) * np.exp(-t * 68.0) * 0.35
               + np.sin(2 * math.pi * (145.0 * np.exp(-t * 14.0)) * t) * np.exp(-t * 28.0) * 0.80
               + rng.normal(0, 1, len(t)).astype(np.float32) * np.exp(-t * 95.0) * 0.35)
    elif name == "shock_reveal":
        t = np.arange(int(0.55 * SR), dtype=np.float32) / SR
        sig = (np.sin(2 * math.pi * (115.0 * np.exp(-t * 5.2) + 36.0) * t) * np.exp(-t * 4.8)
               + rng.normal(0, 1, len(t)).astype(np.float32) * np.exp(-t * 38.0) * 0.45
               + 0.28 * np.sin(2 * math.pi * 440.0 * t) * np.exp(-t * 6.5)
               + 0.20 * np.sin(2 * math.pi * 659.25 * t) * np.exp(-t * 7.5))
    elif name == "press_stamp":
        t = np.arange(int(0.24 * SR), dtype=np.float32) / SR
        sig = (np.sin(2 * math.pi * (96.0 * np.exp(-t * 6.0)) * t) * np.exp(-t * 16.0)
               + rng.normal(0, 1, len(t)).astype(np.float32) * np.exp(-t * 32.0) * 0.25
               + 0.35 * np.sin(2 * math.pi * 640 * t) * np.exp(-t * 42.0)
               + 0.22 * np.sin(2 * math.pi * 1190 * t) * np.exp(-t * 50.0))
    elif name == "conveyor_tick":
        t = np.arange(int(0.045 * SR), dtype=np.float32) / SR
        sig = (0.7 * np.sin(2 * math.pi * 1180 * t) + 0.4 * rng.normal(0, 1, len(t)).astype(np.float32)) * np.exp(-t * 110.0)
    elif name == "station_chime":
        t = np.arange(int(0.32 * SR), dtype=np.float32) / SR
        sig = (np.sin(2 * math.pi * freq * t) + 0.45 * np.sin(2 * math.pi * freq * 2.0 * t)) * np.exp(-t * 10.5)
    else:
        raise ValueError(f"Unknown foley synth: {name}")
    return sig / max(float(np.max(np.abs(sig))), 1e-6)


# ── Subcommand: probe ──
def cmd_probe(a):
    pr = run_json(["ffprobe", "-v", "error", "-show_streams", "-show_format", "-of", "json", a.video])
    v = next((s for s in pr["streams"] if s["codec_type"] == "video"), None)
    aud = next((s for s in pr["streams"] if s["codec_type"] == "audio"), None)
    info = {
        "path": os.path.abspath(a.video),
        "size_mb": round(int(pr["format"]["size"]) / 1e6, 2),
        "duration_s": round(float(pr["format"]["duration"]), 3),
        "bit_rate_mbps": round(int(pr["format"].get("bit_rate", 0)) / 1e6, 2),
        "video": v and {
            "codec": v.get("codec_name"),
            "width": v.get("width"),
            "height": v.get("height"),
            "r_frame_rate": v.get("r_frame_rate"),
            "avg_frame_rate": v.get("avg_frame_rate"),
            "nb_frames": v.get("nb_frames"),
            "pix_fmt": v.get("pix_fmt"),
            "color_space": v.get("color_space"),
            "side_data_list": v.get("side_data_list", []),
        },
        "audio": aud and {
            "codec": aud.get("codec_name"),
            "sample_rate": aud.get("sample_rate"),
            "channels": aud.get("channels"),
            "ebur128": ebur128(a.video),
        },
    }
    if aud:
        x = decode_f32(a.video, ch=1)
        win = int(0.05 * SR)
        n = len(x) // win
        if n > 4:
            rms = np.sqrt(np.mean(x[:n * win].reshape(n, win) ** 2, axis=1))
            db = 20 * np.log10(np.maximum(rms, 1e-12))
            p5, p50, p95 = np.percentile(db, [5, 50, 95])
            info["audio"]["noise_floor_p5_db"] = round(float(p5), 1)
            info["audio"]["speech_p95_db"] = round(float(p95), 1)
            info["audio"]["est_snr_db"] = round(float(p95 - p5), 1)
    os.makedirs(os.path.dirname(os.path.abspath(a.output)), exist_ok=True)
    with open(a.output, "w", encoding="utf-8") as f:
        json.dump(info, f, indent=2)
    print(f"Probe saved -> {a.output} ({info['duration_s']}s, {info['size_mb']} MB)")


# ── Subcommand: palette ──
def cmd_palette(a):
    from PIL import Image
    tmp = tempfile.mkdtemp(prefix="nr_pal_")
    dur = float(run_json(["ffprobe", "-v", "error", "-show_format", "-of", "json", a.video])["format"]["duration"])
    fps = 8.0 / max(dur, 1.0)
    subprocess.run(["ffmpeg", "-v", "error", "-i", a.video, "-vf", f"fps={fps:.4f},scale=180:-2",
                    os.path.join(tmp, "f%02d.png")], check=True)
    counts = {}
    for fn in sorted(os.listdir(tmp)):
        im = Image.open(os.path.join(tmp, fn)).convert("RGB").quantize(8).convert("RGB")
        for cnt, col in im.getcolors(64):
            h = "#%02x%02x%02x" % col
            counts[h] = counts.get(h, 0) + cnt
    tot = sum(counts.values()) or 1
    top = [{"hex": k, "pct": round(100.0 * v / tot, 1)} for k, v in sorted(counts.items(), key=lambda kv: -kv[1])[:10]]
    out = {
        "source": os.path.abspath(a.video),
        "dominant_clusters": top,
        "brand_marble_copper": {
            "espresso": "#1A1611",
            "slate": ["#1B2122", "#1D2526", "#252D2E"],
            "teal": ["#3E7A82", "#6DA1A7", "#96C0C4"],
            "parchment": ["#EFE9DF", "#F7F3EC", "#E1D7C8"],
            "brass": "#D49642",
            "kiln_rust": "#C25536",
        },
    }
    os.makedirs(os.path.dirname(os.path.abspath(a.output)), exist_ok=True)
    with open(a.output, "w", encoding="utf-8") as f:
        json.dump(out, f, indent=2)
    print(f"Palette saved -> {a.output} (top={top[0]['hex']} {top[0]['pct']}%)")


# ── Subcommand: prep ──
def cmd_prep(a):
    os.makedirs(a.output_dir, exist_ok=True)
    dur = float(run_json(["ffprobe", "-v", "error", "-show_format", "-of", "json", a.video])["format"]["duration"])
    cuts = []
    if a.cuts:
        for tok in a.cuts.split(","):
            s0, s1 = map(float, tok.strip().split("-"))
            cuts.append((max(0.0, s0), min(dur, s1)))
    cuts.sort()
    keep, cur = [], float(a.start)
    end_t = min(dur, float(a.end)) if a.end else dur
    for s0, s1 in cuts:
        if s0 > cur:
            keep.append((cur, min(s0, end_t)))
        cur = max(cur, s1)
    if cur < end_t:
        keep.append((cur, end_t))
    segs, fc = [], 0
    for idx, (s0, s1) in enumerate(keep):
        out_f = max(1, int(round((s1 - s0) * FPS)))
        segs.append({"idx": idx, "raw_s": round(s0, 4), "raw_e": round(s1, 4),
                     "out_s": round(fc / FPS, 4), "out_e": round((fc + out_f) / FPS, 4), "out_frames": out_f})
        fc += out_f
    spk_dur = fc / FPS
    v_parts = [f"[0:v]trim=start={sg['raw_s']:.4f}:end={sg['raw_e']:.4f},setpts=PTS-STARTPTS,fps={FPS},trim=end_frame={sg['out_frames']},setpts=N/({FPS}*TB)[v{sg['idx']}]"
               for sg in segs]
    flt = ";".join(v_parts) + ";" + "".join(f"[v{sg['idx']}]" for sg in segs) + f"concat=n={len(segs)}:v=1:a=0,{GRADE_FLT}[vout]"
    vid_out = os.path.join(a.output_dir, "speaker_graded.mp4")
    fc_file = os.path.join(tempfile.gettempdir(), "nr_prep_flt.txt")
    with open(fc_file, "w", encoding="utf-8") as f:
        f.write(flt)
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", a.video, "-filter_complex_script", fc_file,
                    "-map", "[vout]", "-c:v", "libx264", "-crf", "15", "-preset", "fast",
                    "-r", str(FPS), "-g", str(FPS), "-pix_fmt", "yuv420p", "-an", vid_out], check=True)
    # Sample-accurate voice WAV with CTA tail + 12ms anti-click edges
    fade_n = int(0.012 * SR)
    fi, fo = np.linspace(0, 1, fade_n, dtype=np.float32)[:, None], np.linspace(1, 0, fade_n, dtype=np.float32)[:, None]
    chunks = []
    for sg in segs:
        tn = int(round((sg["out_frames"] / FPS) * SR))
        ch = decode_f32(a.video, af=VOICE_FLT, start=sg["raw_s"], dur=(sg["raw_e"] - sg["raw_s"]) + 0.04)
        ch = ch[:tn].copy() if len(ch) >= tn else np.vstack([ch, np.zeros((tn - len(ch), 2), dtype=np.float32)])
        if len(ch) > 2 * fade_n:
            ch[:fade_n] *= fi; ch[-fade_n:] *= fo
        chunks.append(ch)
    tot_n = int(round((spk_dur + a.cta_tail) * SR))
    voice = np.zeros((tot_n, 2), dtype=np.float32)
    jv = np.vstack(chunks)
    voice[:min(len(jv), tot_n)] = jv[:min(len(jv), tot_n)]
    voice = soft_limit(voice * (10 ** (3.8 / 20.0)), ceiling=0.880)
    vox_out = os.path.join(a.output_dir, "voice.wav")
    write_wav16(vox_out, voice)
    map_out = os.path.join(a.output_dir, "timeline_map.json")
    with open(map_out, "w", encoding="utf-8") as f:
        json.dump({"speaker_dur": round(spk_dur, 4), "total_dur": round(spk_dur + a.cta_tail, 4),
                   "cta_tail": a.cta_tail, "segments": segs}, f, indent=2)
    print(f"Prep complete -> {vid_out}, {vox_out}, {map_out} ({spk_dur:.3f}s + {a.cta_tail:.2f}s CTA)")


# ── Subcommand: mix ──
def cmd_mix(a):
    os.makedirs(a.output_dir, exist_ok=True)
    audio_lib = resolve_audio_lib(a.audio_lib)
    voice = load_wav16(a.voice)
    n_smp = len(voice)
    dur = n_smp / SR
    bgm_path = find_bgm(audio_lib, a.bgm)
    bgm_raw = decode_f32(bgm_path, af=BGM_CARVE_FLT, start=a.bgm_start, dur=dur + 2.0)
    if len(bgm_raw) < n_smp:
        bgm_raw = np.tile(bgm_raw, (int(math.ceil(n_smp / len(bgm_raw))), 1))
    bgm = bgm_raw[:n_smp].copy()
    # 3.0s sliding-RMS auto-leveler
    hop_b = int(0.05 * SR)
    sq_b = np.mean(bgm ** 2, axis=1)
    nb = (n_smp + hop_b - 1) // hop_b
    if nb * hop_b > n_smp:
        sq_b = np.concatenate([sq_b, np.zeros(nb * hop_b - n_smp, dtype=np.float32)])
    blk = np.sqrt(sq_b.reshape(nb, hop_b).mean(axis=1))
    k = max(3, int(round(3.0 / 0.05)))
    sm = np.sqrt(np.convolve(blk ** 2, np.ones(k, dtype=np.float32) / k, mode="same"))
    ag = np.clip((10 ** (-14.0 / 20.0)) / np.maximum(sm, 1e-4), 0.15, 2.80)
    bgm *= np.interp(np.arange(n_smp, dtype=np.float32), np.arange(nb, dtype=np.float32) * hop_b, ag)[:, None]
    # Lookahead 9.0 dB duck envelope (-8.5 open / -17.5 speaking)
    hop = int(0.010 * SR)
    msq = np.mean(voice ** 2, axis=1)
    nf = (n_smp + hop - 1) // hop
    if nf * hop > n_smp:
        msq = np.concatenate([msq, np.zeros(nf * hop - n_smp, dtype=np.float32)])
    fdb = 20.0 * np.log10(np.maximum(np.sqrt(msq.reshape(nf, hop).mean(axis=1)), 1e-6))
    sraw = np.clip((fdb - (-40.0)) / 12.0, 0.0, 1.0)
    look = np.concatenate([sraw[6:], np.zeros(6, dtype=np.float32)])
    ac, rc = math.exp(-0.010 / 0.025), math.exp(-0.010 / 0.380)
    ef = np.zeros(nf, dtype=np.float32)
    cur = 0.0
    for i in range(nf):
        x = float(max(sraw[i], look[i]))
        cur = (ac * cur + (1 - ac) * x) if x > cur else (rc * cur + (1 - rc) * x)
        ef[i] = cur
    env = np.interp(np.arange(n_smp, dtype=np.float32), np.arange(nf, dtype=np.float32) * hop, ef)
    dg = (10 ** (a.bgm_open_db / 20.0)) * (1.0 - env) + (10 ** (a.bgm_duck_db / 20.0)) * env
    t_ax = np.arange(n_smp, dtype=np.float32) / SR
    # Smooth CTA swell & 0.30s outro cosine taper
    oramp = np.clip((t_ax - max(0.0, dur - 3.1)) / 0.72, 0.0, 1.0)
    dg *= 1.0 + 0.65 * (0.5 - 0.5 * np.cos(math.pi * oramp))
    if a.drops:
        for tok in a.drops.split(","):
            ta, tb, fac = map(float, tok.strip().split(":"))
            m = np.ones(n_smp, dtype=np.float32)
            m[(t_ax >= ta - 0.08) & (t_ax < ta)] = 1.0 - (1.0 - fac) * (t_ax[(t_ax >= ta - 0.08) & (t_ax < ta)] - (ta - 0.08)) / 0.08
            m[(t_ax >= ta) & (t_ax < tb)] = fac
            m[(t_ax >= tb) & (t_ax < tb + 0.18)] = fac + (1.0 - fac) * (t_ax[(t_ax >= tb) & (t_ax < tb + 0.18)] - tb) / 0.18
            dg *= m
    ei, fo = int(0.008 * SR), int(0.300 * SR)
    dg[:ei] *= np.linspace(0, 1, ei, dtype=np.float32)
    dg[-fo:] *= 0.5 + 0.5 * np.cos(np.linspace(0, math.pi, fo, dtype=np.float32))
    bgm_out = bgm * dg[:, None]
    # Place sampled SFX (peak-aligned!) + procedural foley
    sfx_root = os.path.join(audio_lib, "Viewcci Sound Effects")
    cache, sfx_bus = {}, np.zeros((n_smp, 2), dtype=np.float32)
    cues = json.load(open(a.cues, encoding="utf-8")) if a.cues else []
    placed = 0
    for c in cues:
        t_hit, gdb = float(c["t"]), float(c.get("gain_db", -14.0))
        if c.get("kind") == "foley":
            mono = synth_foley(c["name"], freq=float(c.get("freq", 1046.5)))
            pan = float(c.get("pan", 0.0))
            s0 = int(round(t_hit * SR))
            d0, sr0 = max(0, s0), max(0, -s0)
            ln = min(len(mono) - sr0, n_smp - d0)
            if ln > 0:
                gl = (10 ** (gdb / 20.0)) * math.cos((pan + 1.0) * math.pi / 4.0)
                gr = (10 ** (gdb / 20.0)) * math.sin((pan + 1.0) * math.pi / 4.0)
                sfx_bus[d0:d0 + ln, 0] += mono[sr0:sr0 + ln] * gl
                sfx_bus[d0:d0 + ln, 1] += mono[sr0:sr0 + ln] * gr
                placed += 1
        else:
            fn = c["file"].lower()
            if fn not in SFX_PEAKS:
                raise KeyError(f"SFX {c['file']!r} not in SFX_PEAKS map")
            rel, pk_t = SFX_PEAKS[fn]
            af = c.get("af")
            ck = (fn, af or "")
            if ck not in cache:
                arr = decode_f32(os.path.join(sfx_root, rel), af=af)
                cache[ck] = arr / max(float(np.max(np.abs(arr))), 1e-6)
            arr = cache[ck]
            s0 = int(round((t_hit - pk_t) * SR))
            d0, sr0 = max(0, s0), max(0, -s0)
            ln = min(len(arr) - sr0, n_smp - d0)
            if ln > 0:
                sfx_bus[d0:d0 + ln] += arr[sr0:sr0 + ln] * (10 ** (gdb / 20.0))
                placed += 1
    mix_with = soft_limit((voice + sfx_bus + bgm_out) * (10 ** (-1.1 / 20.0)), ceiling=0.815)
    mix_sfx = soft_limit((voice + sfx_bus) * (10 ** (-0.7 / 20.0)), ceiling=0.815)
    p_with = os.path.join(a.output_dir, "mix_with_bgm.wav")
    p_sfx = os.path.join(a.output_dir, "mix_sfx_only.wav")
    write_wav16(p_with, mix_with); write_wav16(p_sfx, mix_sfx)
    print(f"Mixed {placed}/{len(cues)} cues -> {p_with}, {p_sfx}")


# ── Subcommand: safezone ──
def cmd_safezone(a):
    from PIL import Image, ImageDraw
    ts = [float(x) for x in a.times.split(",") if x.strip()]
    ov = Image.new("RGBA", (1080, 1920), (0, 0, 0, 0))
    d = ImageDraw.Draw(ov)
    d.rectangle([0, 0, 1080, 240], fill=(0, 210, 80, 118))
    d.rectangle([0, 1680, 1080, 1920], fill=(0, 210, 80, 118))
    d.rectangle([0, 240, 55, 1680], fill=(0, 210, 80, 90))
    d.rectangle([1015, 240, 1080, 1680], fill=(0, 210, 80, 90))
    d.rectangle([910, 1170, 1080, 1680], fill=(0, 210, 80, 118))
    d.line([(0, 240), (1080, 240)], fill=(0, 255, 110, 235), width=6)
    d.line([(0, 1680), (1080, 1680)], fill=(0, 255, 110, 235), width=6)
    d.rectangle([910, 1170, 1015, 1680], outline=(0, 255, 110, 235), width=4)
    tw, th = 270, 480
    cols = min(5, len(ts))
    rows = (len(ts) + cols - 1) // cols
    sheet = Image.new("RGB", (tw * cols, th * rows), (15, 15, 15))
    ds = ImageDraw.Draw(sheet)
    tmp = tempfile.mkdtemp(prefix="nr_sz_")
    for i, t in enumerate(ts):
        fp = os.path.join(tmp, f"f_{i}.jpg")
        subprocess.run(["ffmpeg", "-y", "-v", "error", "-ss", f"{t:.3f}", "-i", a.video, "-frames:v", "1", "-q:v", "2", fp], check=True)
        im = Image.open(fp).convert("RGBA")
        if im.size != (1080, 1920):
            im = im.resize((1080, 1920), Image.LANCZOS)
        comp = Image.alpha_composite(im, ov).convert("RGB").resize((tw, th), Image.LANCZOS)
        x, y = (i % cols) * tw, (i // cols) * th
        sheet.paste(comp, (x, y))
        ds.rectangle([x + 4, y + 4, x + 78, y + 26], fill=(0, 0, 0))
        ds.text((x + 9, y + 8), f"{t:.1f}s", fill=(255, 235, 140))
    os.makedirs(os.path.dirname(os.path.abspath(a.output)), exist_ok=True)
    sheet.save(a.output, quality=92)
    print(f"Safe-zone sheet saved -> {a.output} ({len(ts)} frames)")


# ── Subcommand: qa ──
def cmd_qa(a):
    from PIL import Image, ImageDraw
    os.makedirs(a.output_dir, exist_ok=True)
    report = {}
    targets = [("WITH_BGM", a.video)] + ([("SFX_ONLY", a.sfx_only)] if a.sfx_only else [])
    for lbl, p in targets:
        pr = run_json(["ffprobe", "-v", "error", "-show_streams", "-show_format", "-of", "json", p])
        v = next(s for s in pr["streams"] if s["codec_type"] == "video")
        aud = next(s for s in pr["streams"] if s["codec_type"] == "audio")
        report[lbl] = {
            "path": os.path.abspath(p),
            "bytes": os.path.getsize(p),
            "duration_s": round(float(pr["format"]["duration"]), 3),
            "resolution": f"{v['width']}x{v['height']}",
            "fps": v["r_frame_rate"],
            "frames": v.get("nb_frames"),
            "video_mbps": round(int(v["bit_rate"]) / 1e6, 2),
            "audio_kbps": round(int(aud["bit_rate"]) / 1e3, 1),
            "ebur128": ebur128(p),
        }
    arr = decode_f32(a.video, ch=2)
    dur = len(arr) / SR
    tail_a, tail_b = max(0.0, dur - 12.0), max(0.0, dur - 3.0)
    r_prev, r_end = rms_db(arr, tail_a, tail_b), rms_db(arr, tail_b, dur)
    report["rms_check"] = {"prev_db": round(r_prev, 2), "outro_db": round(r_end, 2), "outro_delta_db": round(r_end - r_prev, 2)}
    # 16-frame evenly spaced QA sheet
    times = np.linspace(0.5, max(0.6, dur - 0.3), 16)
    tw, th = 270, 480
    sheet = Image.new("RGB", (tw * 4, th * 4), (15, 15, 15))
    ds = ImageDraw.Draw(sheet)
    tmp = tempfile.mkdtemp(prefix="nr_qa_")
    for i, t in enumerate(times):
        fp = os.path.join(tmp, f"q_{i}.jpg")
        subprocess.run(["ffmpeg", "-y", "-v", "error", "-ss", f"{float(t):.3f}", "-i", a.video, "-frames:v", "1", "-q:v", "2", fp], check=True)
        x, y = (i % 4) * tw, (i // 4) * th
        sheet.paste(Image.open(fp).convert("RGB").resize((tw, th), Image.LANCZOS), (x, y))
        ds.rectangle([x + 4, y + 4, x + 78, y + 26], fill=(0, 0, 0))
        ds.text((x + 9, y + 8), f"{float(t):.1f}s", fill=(255, 235, 140))
    qa_jpg = os.path.join(a.output_dir, "qa_sheet.jpg")
    qa_json = os.path.join(a.output_dir, "qa_report.json")
    sheet.save(qa_jpg, quality=92)
    with open(qa_json, "w", encoding="utf-8") as f:
        json.dump(report, f, indent=2)
    print(f"QA saved -> {qa_json}, {qa_jpg} | outro delta {r_end - r_prev:+.2f} dB")


def main():
    ap = argparse.ArgumentParser(description="CLI toolkit for the narain-reel skill")
    sp = ap.add_subparsers(dest="cmd", required=True)

    p = sp.add_parser("probe"); p.add_argument("video"); p.add_argument("--output", required=True)
    p = sp.add_parser("palette"); p.add_argument("video"); p.add_argument("--output", required=True)
    p = sp.add_parser("prep"); p.add_argument("video"); p.add_argument("--output-dir", required=True)
    p.add_argument("--start", default="0"); p.add_argument("--end", default="")
    p.add_argument("--cuts", default="", help="Comma-separated remove ranges, e.g. '63.35-64.25'")
    p.add_argument("--cta-tail", type=float, default=2.20)
    p = sp.add_parser("mix"); p.add_argument("--voice", required=True); p.add_argument("--bgm", required=True)
    p.add_argument("--audio-lib", default=""); p.add_argument("--cues", default="")
    p.add_argument("--bgm-start", type=float, default=5.30)
    p.add_argument("--bgm-open-db", type=float, default=-8.5); p.add_argument("--bgm-duck-db", type=float, default=-17.5)
    p.add_argument("--drops", default="", help="Silence/dim ranges 'start:end:factor,...', e.g. '10.35:10.84:0.0'")
    p.add_argument("--output-dir", required=True)
    p = sp.add_parser("safezone"); p.add_argument("video"); p.add_argument("--times", required=True); p.add_argument("--output", required=True)
    p = sp.add_parser("qa"); p.add_argument("video"); p.add_argument("--sfx-only", default=""); p.add_argument("--output-dir", required=True)

    a = ap.parse_args()
    try:
        {"probe": cmd_probe, "palette": cmd_palette, "prep": cmd_prep, "mix": cmd_mix, "safezone": cmd_safezone, "qa": cmd_qa}[a.cmd](a)
    except Exception as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()
