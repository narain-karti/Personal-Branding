"""
Build V5-Updated audio masters for @narain_karti Reel 05 (80.13s):
- Cuts BOTH repeated phrase (63.35-64.25s raw) AND "next time" gap (55.10-55.4667s post-cut1, 11 frames @ 30fps)
  with 20ms equal-power crossfades so audio & video stay sample-accurate!
- Subtle broadcast vocal chain (80 Hz HPF -> 2.5:1 comp -> 6.8 kHz de-esser -> +1.4 dB @ 4.2 kHz clarity)
- Smooth non-pumping BGM glide + 2 dramatic silence/dim drops:
    1. 10.35 - 10.90s (before myth bust "Not listening / Not your mic")
    2. 70.68 - 73.18s (tense dim while saying "what you have to be scared of")
- Energetic CTA end-card BGM swell (76.60 - 80.13s) — eliminates the 4.3 dB outro drop!
- Crisp storytelling foley for Friend-Talk Hook, Data & Ads Deal, and Data Factories -> Meta HQ (MAX 2 Vine Booms)
"""
import json, math, os, subprocess, wave
import numpy as np

SR = 48000
DUR = 80.1333
N_SAMPLES = int(round(DUR * SR))
CUT1_S, CUT1_E = 63.35, 64.25
CUT2_S, CUT2_E = 55.10, 55.4667   # post-CUT1 coords (exact 11 frames @ 30fps!)
D2 = CUT2_E - CUT2_S

RAW_MOV = r"c:\Users\pnara\Downloads\Personal Branding\01_Raw_Footage\IMG_2112-esv2-71p-bg-15p-music-41p.mov"
BGM_MP3 = r"c:\Users\pnara\Downloads\Personal Branding\04_Audio_Libraries\Viewcci Background Songs\Informational_Educational\Every Living Breathing Moment - Grant Steller.mp3"
SFX_ROOT = r"c:\Users\pnara\Downloads\Personal Branding\04_Audio_Libraries\Viewcci Sound Effects"
ANALYSIS_JSON = r"C:\Users\pnara\.gemini\antigravity\brain\3cbde32c-025e-4508-b6f7-fa136035378d\scratch\audio_analysis.json"
OUT_DIR = r"c:\Users\pnara\Downloads\Personal Branding\reel_04_project\assets\audio"
os.makedirs(OUT_DIR, exist_ok=True)


def decode_f32(path, af=None, start=0.0, dur=None):
    cmd = ["ffmpeg", "-v", "error"]
    if start > 0:
        cmd += ["-ss", f"{start:.4f}"]
    cmd += ["-i", path]
    if dur is not None:
        cmd += ["-t", f"{dur:.4f}"]
    if af:
        cmd += ["-af", af]
    cmd += ["-ar", str(SR), "-ac", "2", "-f", "f32le", "-"]
    raw = subprocess.run(cmd, check=True, stdout=subprocess.PIPE).stdout
    return np.frombuffer(raw, dtype=np.float32).reshape(-1, 2).copy()


def cut_xf(arr, t0, t1, xf_s=0.020):
    i0, i1, xf = int(round(t0 * SR)), int(round(t1 * SR)), int(round(xf_s * SR))
    fo = np.cos(np.linspace(0, math.pi / 2, xf, dtype=np.float32))[:, None]
    fi = np.sin(np.linspace(0, math.pi / 2, xf, dtype=np.float32))[:, None]
    return np.vstack([arr[:i0 - xf], arr[i0 - xf:i0] * fo + arr[i1:i1 + xf] * fi, arr[i1 + xf:]])


def write_wav16(path, arr):
    arr = np.clip(arr, -0.9999, 0.9999)
    with wave.open(path, "wb") as wf:
        wf.setnchannels(2)
        wf.setsampwidth(2)
        wf.setframerate(SR)
        wf.writeframes((arr * 32767.0).astype(np.int16).tobytes())


def soft_limit(arr, ceiling=0.870):
    peak = np.max(np.abs(arr))
    if peak <= ceiling:
        return arr
    out = arr.copy()
    knee = ceiling * 0.90
    span = ceiling - knee
    over = np.abs(out) > knee
    mag = np.abs(out[over])
    out[over] = np.sign(out[over]) * (knee + span * np.tanh((mag - knee) / max(span, 1e-6)))
    return out


# 1. Vocal chain + BOTH exact cuts
vf = (
    "highpass=f=80,"
    "acompressor=threshold=-20dB:ratio=2.5:attack=15:release=120:makeup=2,"
    "equalizer=f=6800:t=q:w=2.0:g=-2.5,"
    "equalizer=f=4200:t=q:w=1.2:g=1.4"
)
raw_voice = decode_f32(RAW_MOV, af=vf)
joined = cut_xf(raw_voice, CUT1_S, CUT1_E)
joined = cut_xf(joined, CUT2_S, CUT2_E)
if len(joined) >= N_SAMPLES:
    voice = joined[:N_SAMPLES].copy()
else:
    voice = np.vstack([joined, np.zeros((N_SAMPLES - len(joined), 2), dtype=np.float32)])

VOICE_GAIN = 10 ** (3.4 / 20.0)
voice = soft_limit(voice * VOICE_GAIN, ceiling=0.870)
write_wav16(os.path.join(OUT_DIR, "voice_v5.wav"), voice)

# 2. Smooth speech-activity ducking envelope
hop = int(0.010 * SR)
mono_sq = np.mean(voice ** 2, axis=1)
n_frames = (len(voice) + hop - 1) // hop
pad = n_frames * hop - len(voice)
if pad > 0:
    mono_sq = np.concatenate([mono_sq, np.zeros(pad, dtype=np.float32)])
frame_db = 20.0 * np.log10(np.maximum(np.sqrt(mono_sq.reshape(n_frames, hop).mean(axis=1)), 1e-6))
speech_raw = np.clip((frame_db - (-36.0)) / 14.0, 0.0, 1.0)
look = np.concatenate([speech_raw[4:], np.zeros(4, dtype=np.float32)])
att_c, rel_c = math.exp(-0.010 / 0.045), math.exp(-0.010 / 0.380)
env_f = np.zeros(n_frames, dtype=np.float32)
cur = 0.0
for idx in range(n_frames):
    x = float(max(speech_raw[idx], look[idx]))
    cur = (att_c * cur + (1.0 - att_c) * x) if x > cur else (rel_c * cur + (1.0 - rel_c) * x)
    env_f[idx] = cur
env = np.interp(np.arange(N_SAMPLES, dtype=np.float32), np.arange(n_frames, dtype=np.float32) * hop, env_f)

# 3. BGM: smooth glide + myth-bust silence drop + "scared of" tension dim + strong CTA swell!
bgm_raw = decode_f32(BGM_MP3, af="equalizer=f=2500:t=q:w=0.8:g=-3.0", start=5.30, dur=DUR + 1.0)
if len(bgm_raw) < N_SAMPLES:
    bgm_raw = np.tile(bgm_raw, (int(math.ceil(N_SAMPLES / len(bgm_raw))), 1))
bgm = bgm_raw[:N_SAMPLES].copy()
bgm *= (10 ** (-14.0 / 20.0)) / max(float(np.sqrt(np.mean(bgm ** 2))), 1e-6)

g_open = 10 ** (-8.5 / 20.0)
g_duck = 10 ** (-15.5 / 20.0)
duck_gain = g_open * (1.0 - env) + g_duck * env
t_ax = np.arange(N_SAMPLES, dtype=np.float32) / SR
duck_gain *= np.clip(t_ax / 0.45, 0.0, 1.0)
duck_gain *= np.clip((DUR - t_ax) / 0.85, 0.0, 1.0)

# ★ Strong triumphant CTA end-card swell (eliminates 4.3 dB outro drop!) ★
cta_lift = 1.0 + 1.45 * np.clip((t_ax - (76.60)) / 0.55, 0.0, 1.0)
duck_gain *= cta_lift

# ★ Dramatic Drop #1: 0.55s full mute right before myth-bust reveal (10.35 - 10.90s) ★
m1 = np.ones(N_SAMPLES, dtype=np.float32)
m1[(t_ax >= 10.27) & (t_ax < 10.35)] = 1.0 - (t_ax[(t_ax >= 10.27) & (t_ax < 10.35)] - 10.27) / 0.08
m1[(t_ax >= 10.35) & (t_ax < 10.88)] = 0.0
m1[(t_ax >= 10.88) & (t_ax < 10.96)] = (t_ax[(t_ax >= 10.88) & (t_ax < 10.96)] - 10.88) / 0.08
duck_gain *= m1

# ★ Dramatic Drop #2: Tense dim during "what you have to be scared of" (70.68 - 73.18s post-CUT2!) ★
m2 = np.ones(N_SAMPLES, dtype=np.float32)
s0, s1, s2, s3 = 70.48, 70.68, 73.18, 73.50
m2[(t_ax >= s0) & (t_ax < s1)] = 1.0 - 0.78 * (t_ax[(t_ax >= s0) & (t_ax < s1)] - s0) / (s1 - s0)
m2[(t_ax >= s1) & (t_ax < s2)] = 0.22
m2[(t_ax >= s2) & (t_ax < s3)] = 0.22 + 0.78 * (t_ax[(t_ax >= s2) & (t_ax < s3)] - s2) / (s3 - s2)
duck_gain *= m2

bgm_out = bgm * duck_gain[:, None]

# 4. Disciplined Storytelling SFX (shifted cleanly by -D2 for every cue after 55.47s!)
meta = json.load(open(ANALYSIS_JSON, encoding="utf-8"))
sfx_info = {it["file"].lower(): (os.path.join(SFX_ROOT, folder, it["file"]), float(it["peak_time_s"]))
            for folder, items in meta["sfx"].items() for it in items}
sfx_cache = {}
def load_sfx(fname):
    key = fname.lower()
    if key not in sfx_cache:
        path, pk_t = sfx_info[key]
        arr = decode_f32(path)
        mx = float(np.max(np.abs(arr)))
        sfx_cache[key] = (arr / max(mx, 1e-6), pk_t)
    return sfx_cache[key]

sfx_bus = np.zeros((N_SAMPLES, 2), dtype=np.float32)
def place(fname, hit_t, gdb=-14.0):
    arr, pk_t = load_sfx(fname)
    s0 = int(round((hit_t - pk_t) * SR))
    dst0, src0 = max(0, s0), max(0, -s0)
    ln = min(len(arr) - src0, N_SAMPLES - dst0)
    if ln > 0:
        sfx_bus[dst0:dst0 + ln] += arr[src0:src0 + ln] * (10 ** (gdb / 20.0))
        return True
    return False

CUES_PRE = [
    # Hook + Bulb
    ("Camera Shutter (cinematic).MP3", 0.05, -14.5),
    ("Whoosh (deep).MP3", 0.25, -16.5),
    ("Camera Shutter.MP3", 2.22, -15.0),
    ("Magic Reveal.MP3", 2.88, -15.0),            # Product tag right as "product" completes

    # ★ NEW: Two Friends Talking Hook (3.45 - 5.44s) — sneaker glides mind-to-mind! ★
    ("Whoosh.MP3", 3.45, -15.5),
    ("Pop (bubbly).MP3", 3.85, -16.5),            # Speech bubble pops
    ("Magic Reveal.MP3", 4.55, -15.0),            # Sneaker flies into Friend B's head!

    # Split #1 IG Ad + light airy "fahh" exhale/drop right AFTER "...into your own feed." (8.38s)!
    ("Transition (build up).MP3", 5.44, -16.0),
    ("Click.MP3", 6.20, -18.5),
    ("Whoosh (cinematic).MP3", 8.42, -16.5),
    ("Reveal 2.MP3", 8.46, -21.0),

    # Myth Bust (Vine Boom #1 of 2 — right after 0.55s silence drop!)
    ("Whoosh (deep).MP3", 8.92, -16.0),
    ("Reveal (Vine Boom).mp3", 10.88, -12.5),
    ("Click.MP3", 13.95, -13.0),                  # Toggle snap on "interesting."
    ("Magic Reveal.MP3", 14.05, -14.5),

    # Digital Behavior orbit — STRICT reveal AFTER "behavior." ends @ 23.80s!
    ("Riser 2.MP3", 23.25, -17.0),
    ("Reveal 2.MP3", 23.80, -13.5),
    ("Pop (bubbly).MP3", 24.05, -18.0),

    # Sneaker + Amazon Browser
    ("Whoosh 2.MP3", 26.82, -15.5),
    ("Transition (riser).MP3", 27.85, -16.0),
    ("Click.MP3", 29.26, -15.0),                  # Search end
    ("Click.MP3", 30.65, -14.0),                  # Cart end
    ("Pop (deeper).MP3", 32.36, -15.5),           # Wish list end

    # Branching diagram
    ("Whoosh (deep).MP3", 33.00, -16.0),
    ("Pop.MP3", 34.48, -17.0),
    ("Pop (bubbly).MP3", 35.04, -17.0),
    ("Pop (deeper).MP3", 35.60, -17.0),

    # ★ Storytelling Scene 1: Shoe Co. door -> walk -> crate -> BURST + cash fountain (Vine Boom #2 of 2) ★
    ("Whoosh (cinematic).MP3", 37.80, -14.0),
    ("Click.MP3", 37.95, -16.5),
    ("Click.MP3", 38.30, -18.5),
    ("Click.MP3", 38.62, -18.5),
    ("Pop (deeper).MP3", 38.72, -15.5),
    ("Click.MP3", 38.94, -18.5),
    ("Pop.MP3", 39.85, -14.5),
    ("Riser 2.MP3", 40.50, -16.0),
    ("Reveal (Vine Boom).mp3", 40.82, -12.0),
    ("Magic Reveal.MP3", 40.88, -13.0),
    ("Pop (bubbly).MP3", 40.98, -15.5),
    ("Pop.MP3", 41.12, -16.0),
    ("Pop (bubbly).MP3", 41.26, -16.5),

    # Split #3 + Dark Climax Neural Net
    ("Whoosh.MP3", 42.80, -15.5),
    ("Whoosh (cinematic).MP3", 46.50, -14.5),
    ("Riser.MP3", 47.20, -16.5),
    ("Reveal.MP3", 48.24, -14.5),
    ("Pop (deeper).MP3", 49.55, -15.5),
    ("Magic Reveal.MP3", 52.18, -12.5),
]
CUES_POST = [
    ("Pop (deeper).MP3", 58.62 - D2, -16.5),
    ("Whoosh.MP3", 60.15 - D2, -15.5),
    # ★ Storytelling Scene 2: 4 Spinning Sawtooth Factories -> S-Pipes -> Mastermind Brain & Landlord ★
    ("Whoosh (cinematic).MP3", 63.10 - D2, -14.0),
    ("Click.MP3", 63.38 - D2, -16.5),
    ("Click.MP3", 63.68 - D2, -16.5),
    ("Click.MP3", 63.98 - D2, -16.5),
    ("Click.MP3", 64.28 - D2, -16.5),
    ("Transition (build up).MP3", 64.65 - D2, -14.5),
    ("Reveal 2.MP3", 66.35 - D2, -13.0),
    ("Magic Reveal.MP3", 66.44 - D2, -14.0),
    # ★ Tense "scared of" BGM dim riser + Algorithm > Mic reveal + energetic CTA! ★
    ("Riser 2.MP3", 72.60 - D2, -14.0),
    ("Reveal.MP3", 73.88 - D2, -12.5),
    ("Whoosh (cinematic).MP3", 77.25 - D2, -13.0),
    ("Click.MP3", 78.05 - D2, -12.0),
    ("Magic Reveal.MP3", 78.08 - D2, -12.0),
    ("Pop (bubbly).MP3", 78.48 - D2, -14.0),
]

cnt = sum(place(fn, t, g) for fn, t, g in CUES_PRE + CUES_POST)
print(f"  Placed {cnt}/{len(CUES_PRE)+len(CUES_POST)} SFX cues (2 Vine Booms, 2 BGM drops, CTA energy lift).")

mix_with = soft_limit(voice + bgm_out + sfx_bus, ceiling=0.870)
mix_sfx = soft_limit(voice + sfx_bus, ceiling=0.870)
write_wav16(os.path.join(OUT_DIR, "mix_v5_with_bgm.wav"), mix_with)
write_wav16(os.path.join(OUT_DIR, "mix_v5_sfx_only.wav"), mix_sfx)
print("WROTE mix_v5_with_bgm.wav & mix_v5_sfx_only.wav")
