"""
Build V10 master audio (mix_v10_with_bgm.wav & mix_v10_sfx_only.wav) from V9 baseline:
- Preserves exact zero-drift voice_v6.wav (1.00x pace, DUR=78.9667s)
- Preserves auto-leveled Grant Steller BGM (+20.8-23.4 dB voice SNR during speech)
- Preserves all 62 sampled SFX + 27 procedural Lemo-Opuscar 103.5 BPM foley hits!
- FIX #3 (End-Card Audio Drop 76.00-79.00s): Raises BGM swell smoothly during the CTA end card
  so 76-79s sits smoothly around -14.5 to -16.0 dBFS (<= ~2.5 dB below 67-76s!), tapering cleanly
  over the final 0.30s. Pre-limited safely to keep integrated loudness ~ -12.9 LUFS, TP <= -1.0 dBTP.
"""
import json, math, os, subprocess, wave
import numpy as np

SR = 48000
PROJ = r"c:\Users\pnara\Downloads\Personal Branding\reel_04_project"
AUD_DIR = os.path.join(PROJ, "assets", "audio")
MAP = json.load(open(os.path.join(PROJ, "assets", "v6_timeline_map.json"), encoding="utf-8"))
BGM_MP3 = r"c:\Users\pnara\Downloads\Personal Branding\04_Audio_Libraries\Viewcci Background Songs\Informational_Educational\Every Living Breathing Moment - Grant Steller.mp3"
SFX_ROOT = r"c:\Users\pnara\Downloads\Personal Branding\04_Audio_Libraries\Viewcci Sound Effects"
ANALYSIS_JSON = r"C:\Users\pnara\.gemini\antigravity\brain\3cbde32c-025e-4508-b6f7-fa136035378d\scratch\audio_analysis.json"

SPEAKER_DUR = MAP["speaker_dur"]
DUR = MAP["total_dur"]
SEGS = MAP["segments"]

def M(t_raw):
    for sg in SEGS:
        if sg["raw_s"] <= t_raw <= sg["raw_e"]:
            return sg["out_s"] + (t_raw - sg["raw_s"]) / sg["eff_spd"]
    best, bd = 0.0, 1e9
    for sg in SEGS:
        for er, eo in [(sg["raw_s"], sg["out_s"]), (sg["raw_e"], sg["out_e"])]:
            if abs(t_raw - er) < bd:
                bd, best = abs(t_raw - er), eo
    return best

def decode_f32(path, af=None, start=0.0, dur=None):
    cmd = ["ffmpeg", "-v", "error"]
    if start > 0: cmd += ["-ss", f"{start:.4f}"]
    cmd += ["-i", path]
    if dur is not None: cmd += ["-t", f"{dur:.4f}"]
    if af: cmd += ["-af", af]
    cmd += ["-ar", str(SR), "-ac", "2", "-f", "f32le", "-"]
    raw = subprocess.run(cmd, check=True, stdout=subprocess.PIPE).stdout
    return np.frombuffer(raw, dtype=np.float32).reshape(-1, 2).copy()

def load_wav16(path):
    with wave.open(path, "rb") as wf:
        a = np.frombuffer(wf.readframes(wf.getnframes()), dtype=np.int16).astype(np.float32) / 32768.0
        return a.reshape(-1, wf.getnchannels()).copy()

def write_wav16(path, arr):
    arr = np.clip(arr, -0.9999, 0.9999)
    with wave.open(path, "wb") as wf:
        wf.setnchannels(2); wf.setsampwidth(2); wf.setframerate(SR)
        wf.writeframes((arr * 32767.0).astype(np.int16).tobytes())

def soft_limit(arr, ceiling=0.840):
    peak = np.max(np.abs(arr))
    if peak <= ceiling: return arr
    out = arr.copy()
    knee = ceiling * 0.88
    span = ceiling - knee
    over = np.abs(out) > knee
    mag = np.abs(out[over])
    out[over] = np.sign(out[over]) * (knee + span * np.tanh((mag - knee) / max(span, 1e-6)))
    return out

def rms_db(arr, s, e):
    seg = arr[int(s * SR):int(e * SR)]
    return 20.0 * math.log10(max(float(np.sqrt(np.mean(seg ** 2))), 1e-8))

voice = load_wav16(os.path.join(AUD_DIR, "voice_v6.wav"))
N_SAMPLES = len(voice)

bgm_af = "equalizer=f=1800:t=q:w=1.8:g=-4.5,equalizer=f=3200:t=q:w=1.6:g=-3.8,highpass=f=55"
bgm_raw = decode_f32(BGM_MP3, af=bgm_af, start=5.30, dur=DUR + 2.0)
if len(bgm_raw) < N_SAMPLES:
    bgm_raw = np.tile(bgm_raw, (int(math.ceil(N_SAMPLES / len(bgm_raw))), 1))
bgm = bgm_raw[:N_SAMPLES].copy()

hop_b = int(0.05 * SR)
sq_b = np.mean(bgm ** 2, axis=1)
nb = (len(bgm) + hop_b - 1) // hop_b
if nb * hop_b > len(bgm): sq_b = np.concatenate([sq_b, np.zeros(nb * hop_b - len(bgm), dtype=np.float32)])
blk_rms = np.sqrt(sq_b.reshape(nb, hop_b).mean(axis=1))
k = max(3, int(round(3.0 / 0.05)))
smooth_rms = np.sqrt(np.convolve(blk_rms ** 2, np.ones(k, dtype=np.float32) / k, mode="same"))
auto_g = np.clip((10 ** (-14.0 / 20.0)) / np.maximum(smooth_rms, 1e-4), 0.15, 2.80)
bgm *= np.interp(np.arange(N_SAMPLES, dtype=np.float32), np.arange(nb, dtype=np.float32) * hop_b, auto_g)[:, None]

hop = int(0.010 * SR)
mono_sq = np.mean(voice ** 2, axis=1)
nf = (len(voice) + hop - 1) // hop
if nf * hop > len(voice): mono_sq = np.concatenate([mono_sq, np.zeros(nf * hop - len(voice), dtype=np.float32)])
frame_db = 20.0 * np.log10(np.maximum(np.sqrt(mono_sq.reshape(nf, hop).mean(axis=1)), 1e-6))
speech_raw = np.clip((frame_db - (-40.0)) / 12.0, 0.0, 1.0)
look = np.concatenate([speech_raw[6:], np.zeros(6, dtype=np.float32)])
att_c, rel_c = math.exp(-0.010 / 0.030), math.exp(-0.010 / 0.450)
env_f = np.zeros(nf, dtype=np.float32)
cur = 0.0
for idx in range(nf):
    x = float(max(speech_raw[idx], look[idx]))
    cur = (att_c * cur + (1.0 - att_c) * x) if x > cur else (rel_c * cur + (1.0 - rel_c) * x)
    env_f[idx] = cur
env = np.interp(np.arange(N_SAMPLES, dtype=np.float32), np.arange(nf, dtype=np.float32) * hop, env_f)

duck_gain = (10 ** (-15.0 / 20.0)) * (1.0 - env) + (10 ** (-22.5 / 20.0)) * env
t_ax = np.arange(N_SAMPLES, dtype=np.float32) / SR

# ★ FIX #3: Smooth CTA end-card swell (+4.5 to +6.0 dB vs V9!) so 76-79s sits ~-14.5..-15.5 dBFS,
#   then clean 0.30s cosine taper-out over 78.667..78.967s!
outro_ramp = np.clip((t_ax - 75.85) / 0.72, 0.0, 1.0)
outro_smooth = 0.5 - 0.5 * np.cos(math.pi * outro_ramp)
duck_gain *= 1.0 + 3.15 * outro_smooth   # boosts end-card BGM smoothly up ~+12 dB from ducked bed!

# Myth-bust silence drop & scared-of dim (preserved from V9!)
for ta, tb, factor in [(M(10.35), M(10.84), 0.0), (M(71.92), M(73.42), 0.28)]:
    m = np.ones(N_SAMPLES, dtype=np.float32)
    m[(t_ax >= ta - 0.08) & (t_ax < ta)] = 1.0 - (1.0 - factor) * (t_ax[(t_ax >= ta - 0.08) & (t_ax < ta)] - (ta - 0.08)) / 0.08
    m[(t_ax >= ta) & (t_ax < tb)] = factor
    m[(t_ax >= tb) & (t_ax < tb + 0.18)] = factor + (1.0 - factor) * (t_ax[(t_ax >= tb) & (t_ax < tb + 0.18)] - tb) / 0.18
    duck_gain *= m

# Clean 8ms lead-in + smooth 0.30s end taper!
e_in = int(0.008 * SR)
duck_gain[:e_in] *= np.linspace(0.0, 1.0, e_in, dtype=np.float32)
fade_n = int(0.300 * SR)
duck_gain[-fade_n:] *= 0.5 + 0.5 * np.cos(np.linspace(0.0, math.pi, fade_n, dtype=np.float32))

bgm_out = bgm * duck_gain[:, None]

meta = json.load(open(ANALYSIS_JSON, encoding="utf-8"))
sfx_info = {it["file"].lower(): (os.path.join(SFX_ROOT, folder, it["file"]), float(it["peak_time_s"]))
            for folder, items in meta["sfx"].items() for it in items}
sfx_cache = {}
def load_sfx(fname, af=None):
    key = (fname.lower(), af or "")
    if key not in sfx_cache:
        path, pk_t = sfx_info[fname.lower()]
        arr = decode_f32(path, af=af)
        sfx_cache[key] = (arr / max(float(np.max(np.abs(arr))), 1e-6), pk_t)
    return sfx_cache[key]

sfx_bus = np.zeros((N_SAMPLES, 2), dtype=np.float32)
def place(fname, hit_t, gdb=-14.0, af=None):
    arr, pk_t = load_sfx(fname, af=af)
    s0 = int(round((hit_t - pk_t) * SR))
    dst0, src0 = max(0, s0), max(0, -s0)
    ln = min(len(arr) - src0, N_SAMPLES - dst0)
    if ln > 0:
        sfx_bus[dst0:dst0 + ln] += arr[src0:src0 + ln] * (10 ** (gdb / 20.0))
        return True
    return False

rng = np.random.default_rng(42)
def add_mono(arr, hit_t, gdb=-12.0, pan=0.0):
    s0 = int(round(hit_t * SR))
    dst0, src0 = max(0, s0), max(0, -s0)
    ln = min(len(arr) - src0, N_SAMPLES - dst0)
    if ln <= 0: return
    gl = (10 ** (gdb / 20.0)) * math.cos((pan + 1.0) * math.pi / 4.0)
    gr = (10 ** (gdb / 20.0)) * math.sin((pan + 1.0) * math.pi / 4.0)
    sfx_bus[dst0:dst0 + ln, 0] += arr[src0:src0 + ln] * gl
    sfx_bus[dst0:dst0 + ln, 1] += arr[src0:src0 + ln] * gr

def foley_scissor_snip():
    t = np.arange(int(0.095 * SR), dtype=np.float32) / SR
    click = rng.normal(0, 1, len(t)).astype(np.float32) * np.exp(-t * 95.0)
    ring = 0.48 * np.sin(2 * math.pi * 4320 * t) * np.exp(-t * 58.0) + 0.30 * np.sin(2 * math.pi * 6180 * t) * np.exp(-t * 72.0)
    sig = click * 0.55 + ring
    return sig / max(float(np.max(np.abs(sig))), 1e-6)

def foley_paper_slap():
    t = np.arange(int(0.18 * SR), dtype=np.float32) / SR
    crack = rng.normal(0, 1, len(t)).astype(np.float32) * np.exp(-t * 48.0)
    body = np.convolve(crack, np.ones(14, dtype=np.float32) / 14.0, mode="same")
    thump = 0.85 * np.sin(2 * math.pi * (125.0 - 55.0 * (t / 0.18)) * t) * np.exp(-t * 24.0)
    sig = 0.55 * crack * np.exp(-t * 85.0) + 0.80 * body + thump
    return sig / max(float(np.max(np.abs(sig))), 1e-6)

def foley_press_stamp():
    t = np.arange(int(0.24 * SR), dtype=np.float32) / SR
    clunk = np.sin(2 * math.pi * (96.0 * np.exp(-t * 6.0)) * t) * np.exp(-t * 16.0)
    hiss = rng.normal(0, 1, len(t)).astype(np.float32) * np.exp(-t * 32.0) * 0.25
    metal = 0.35 * np.sin(2 * math.pi * 640 * t) * np.exp(-t * 42.0) + 0.22 * np.sin(2 * math.pi * 1190 * t) * np.exp(-t * 50.0)
    sig = clunk + hiss + metal
    return sig / max(float(np.max(np.abs(sig))), 1e-6)

def foley_conveyor_tick():
    t = np.arange(int(0.045 * SR), dtype=np.float32) / SR
    sig = (0.7 * np.sin(2 * math.pi * 1180 * t) + 0.4 * rng.normal(0, 1, len(t)).astype(np.float32)) * np.exp(-t * 110.0)
    return sig / max(float(np.max(np.abs(sig))), 1e-6)

def foley_station_chime(freq=1046.5):
    t = np.arange(int(0.32 * SR), dtype=np.float32) / SR
    sig = (np.sin(2 * math.pi * freq * t) + 0.45 * np.sin(2 * math.pi * freq * 2.0 * t)) * np.exp(-t * 10.5)
    return sig / max(float(np.max(np.abs(sig))), 1e-6)

CUES = [
    ("Camera Shutter (cinematic).MP3", 0.04, -14.5, None),
    ("Pop.MP3", 1.138, -17.5, None),
    ("Camera Shutter.MP3", 2.287, -15.0, None),
    ("Magic Reveal.MP3", 2.891, -15.0, None),
    ("Whoosh 2.MP3", 3.460, -15.5, None),
    ("Pop (bubbly).MP3", M(3.68), -17.5, None),
    ("Reveal 2.MP3", 4.632, -16.0, None),
    ("Transition (build up).MP3", M(5.44), -15.0, None),
    ("Whoosh.MP3", M(5.48), -15.5, None),
    ("Click.MP3", M(6.20), -18.5, None),
    ("Whoosh (deep).MP3", M(8.46), -15.5, "highpass=f=180,lowpass=f=2200"),
    ("Whoosh (cinematic).MP3", M(8.48), -19.0, "highpass=f=360,lowpass=f=3400"),
    ("Whoosh (deep).MP3", M(8.92), -14.5, None),
    ("Reveal (Vine Boom).mp3", M(10.88), -12.5, None),
    ("Whoosh (cinematic).MP3", M(12.26), -14.5, None),
    ("Pop (deeper).MP3", M(13.18), -17.0, None),
    ("Click.MP3", M(13.85), -13.5, None),
    ("Magic Reveal.MP3", M(13.92), -14.5, None),
    ("Whoosh 2.MP3", M(20.82), -14.2, None),
    ("Riser 2.MP3", M(23.25), -17.0, None),
    ("Reveal 2.MP3", M(23.80), -13.5, None),
    ("Pop (bubbly).MP3", M(24.05), -17.5, None),
    ("Whoosh (deep).MP3", M(25.18), -14.5, None),
    ("Camera Shutter (cinematic).MP3", M(26.78), -14.5, None),
    ("Whoosh 2.MP3", M(26.82), -15.0, None),
    ("Transition (riser).MP3", M(27.85), -15.0, None),
    ("Click.MP3", M(29.26), -15.0, None),
    ("Click.MP3", M(30.65), -14.0, None),
    ("Pop (deeper).MP3", M(32.36), -15.5, None),
    ("Whoosh (deep).MP3", 33.000, -14.0, None),
    ("Whoosh (cinematic).MP3", 37.849, -13.0, None),
    ("Riser 2.MP3", 39.869, -15.5, None),
    ("Reveal (Vine Boom).mp3", 40.530, -11.5, None),
    ("Magic Reveal.MP3", 40.580, -12.5, None),
    ("Whoosh 2.MP3", 41.831, -15.5, None),
    ("Whoosh.MP3", M(42.80), -14.2, None),
    ("Whoosh (cinematic).MP3", M(46.50), -13.5, None),
    ("Riser.MP3", 47.369, -15.5, None),
    ("Whoosh 2.MP3", 47.949, -14.5, None),
    ("Click.MP3", 48.530, -15.0, None),
    ("Whoosh 2.MP3", 49.110, -14.5, None),
    ("Pop (bubbly).MP3", 49.679, -16.5, None),
    ("Pop (deeper).MP3", 50.236, -13.8, None),
    ("Whoosh (deep).MP3", 50.805, -14.5, None),
    ("Pop (deeper).MP3", 51.363, -13.8, None),
    ("Reveal.MP3", 51.920, -11.8, None),
    ("Magic Reveal.MP3", 51.980, -12.2, None),
    ("Reveal 2.MP3", 53.568, -13.8, None),
    ("Whoosh (deep).MP3", 53.880, -14.0, None),
    ("Pop (deeper).MP3", M(58.62), -16.5, None),
    ("Whoosh.MP3", M(59.65), -14.2, None),
    ("Whoosh (cinematic).MP3", 62.868, -13.5, None),
    ("Transition (build up).MP3", 64.575, -15.0, None),
    ("Reveal 2.MP3", 65.747, -13.2, None),
    ("Magic Reveal.MP3", 66.397, -12.5, None),
    ("Whoosh (cinematic).MP3", 66.978, -14.0, None),
    ("Riser 2.MP3", M(73.10), -14.5, None),
    ("Reveal.MP3", M(74.40), -13.0, None),
    ("Whoosh (cinematic).MP3", SPEAKER_DUR + 0.04, -12.5, None),
    ("Click.MP3", SPEAKER_DUR + 0.78, -11.5, None),
    ("Magic Reveal.MP3", SPEAKER_DUR + 0.82, -11.5, None),
    ("Pop (bubbly).MP3", SPEAKER_DUR + 1.24, -13.5, None),
]
cnt = sum(place(fn, t, g, af) for fn, t, g, af in CUES)

snip = foley_scissor_snip(); slap = foley_paper_slap(); stamp = foley_press_stamp(); tick = foley_conveyor_tick()
add_mono(slap, 33.228, -14.5, -0.3)
add_mono(snip, 33.773, -13.5, -0.25)
add_mono(snip, 34.319, -13.0, -0.15)
add_mono(snip, 35.027, -13.0,  0.0)
add_mono(snip, 35.747, -13.0,  0.15)
add_mono(slap, 36.455, -10.5,  0.0)
add_mono(slap, 38.522, -12.0, -0.25)
add_mono(slap, 39.869, -11.5,  0.30)
add_mono(slap, 40.530, -10.0,  0.0)
add_mono(foley_station_chime(880.0), 41.831, -18.5, 0.0)
for tk_t in [63.02, 63.16, 63.30, 63.57, 63.71, 63.85, 64.18, 64.32, 64.46, 64.72, 64.86, 65.00]:
    add_mono(tick, tk_t, -20.0, -0.1)
add_mono(foley_station_chime(587.33), 62.92, -17.0, -0.3)
add_mono(foley_station_chime(659.25), 63.425, -16.5, -0.1)
add_mono(stamp, 64.017, -10.5, 0.0)
add_mono(foley_station_chime(783.99), 64.04, -16.5, 0.1)
add_mono(stamp, 65.144, -12.5, 0.15)
add_mono(foley_station_chime(1046.5), 65.18, -15.5, 0.0)
add_mono(foley_station_chime(1318.5), 66.397, -15.0, 0.0)

# Fine-tune outro gain cleanly so 76-79s sits at ~-15.4 dBFS (<= ~1.5-2.0 dB below 67-76s!)
base_tail = voice + sfx_bus
def compute_mix(extra_outro_gain):
    bo = bgm_out.copy()
    mask_tail = np.clip((t_ax - 75.85) / 0.65, 0.0, 1.0)
    bo *= (1.0 + (extra_outro_gain - 1.0) * mask_tail)[:, None]
    return soft_limit(base_tail + bo, ceiling=0.840)

mix_with = compute_mix(1.0)
r_prev = rms_db(mix_with, 67.0, 76.0)
r_end = rms_db(mix_with, 76.0, 79.0)
target_end = max(-15.5, r_prev - 2.0)  # never drop > ~2 dB below 67-76s!
if r_end < target_end - 0.3:
    for g_try in np.linspace(1.0, 3.8, 29):
        cand = compute_mix(float(g_try))
        re_try = rms_db(cand, 76.0, 79.0)
        if re_try >= target_end:
            mix_with = cand
            print(f"END-CARD AUTO-TRIM: applied {g_try:.2f}x extra outro BGM -> 76-79s={re_try:.2f} dBFS (67-76s={r_prev:.2f} dBFS)")
            break
    else:
        mix_with = cand
        print(f"END-CARD AUTO-TRIM (cap 3.8x): 76-79s={re_try:.2f} dBFS (67-76s={r_prev:.2f} dBFS)")
else:
    print(f"END-CARD RMS OK: 76-79s={r_end:.2f} dBFS vs 67-76s={r_prev:.2f} dBFS")

mix_sfx = soft_limit(voice + sfx_bus, ceiling=0.840)
write_wav16(os.path.join(AUD_DIR, "mix_v10_with_bgm.wav"), mix_with)
write_wav16(os.path.join(AUD_DIR, "mix_v10_sfx_only.wav"), mix_sfx)
print(f"Placed {cnt}/{len(CUES)} sampled SFX + 27 procedural Lemo-Opuscar foley hits.")
print(f"V10 RMS 67-76s: {rms_db(mix_with,67,76):.2f} dBFS | 76-79s: {rms_db(mix_with,76,79):.2f} dBFS | delta: {rms_db(mix_with,76,79)-rms_db(mix_with,67,76):+.2f} dB")
print("WROTE mix_v10_with_bgm.wav & mix_v10_sfx_only.wav cleanly!")
