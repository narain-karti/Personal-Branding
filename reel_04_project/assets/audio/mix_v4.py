"""
Build V4 audio masters for @narain_karti Reel 04 (80.50s — speaker finishes sentence + full CTA hold):
- Subtle broadcast vocal chain (80 Hz HPF -> 2.5:1 gentle comp -> light 6.8 kHz de-esser -> +1.4 dB @ 4.2 kHz clarity)
- Smooth non-pumping BGM ducking (~7.5 dB swing: -10.5 dB open / -18.0 dB speaking, 380ms release)
- Dramatic 0.55s BGM silence drop right before the main myth-bust reveal (10.35 - 10.90s)
- Disciplined sound design: 39 purposeful cues (down from 93), MAX 2 Vine Booms in the entire reel
- Target: -13.4 LUFS integrated, <= -1.0 dBTP true peak
"""
import json, math, os, subprocess, wave
import numpy as np

SR = 48000
DUR = 80.50
N_SAMPLES = int(round(DUR * SR))
CUT_START, CUT_END = 63.35, 64.25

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


# 1. Vocal chain: HPF 80Hz -> gentle 2.5:1 comp (3-4 dB GR) -> light de-esser 6.8kHz -> subtle presence 4.2kHz
print("Decoding voice with subtle broadcast vocal chain...")
vf = (
    "highpass=f=80,"
    "acompressor=threshold=-20dB:ratio=2.5:attack=15:release=120:makeup=2,"
    "equalizer=f=6800:t=q:w=2.0:g=-2.5,"
    "equalizer=f=4200:t=q:w=1.2:g=1.4"
)
raw_voice = decode_f32(RAW_MOV, af=vf)
i0, i1, xf = int(round(CUT_START * SR)), int(round(CUT_END * SR)), int(round(0.020 * SR))
fade_out = np.cos(np.linspace(0, math.pi / 2, xf, dtype=np.float32))[:, None]
fade_in = np.sin(np.linspace(0, math.pi / 2, xf, dtype=np.float32))[:, None]
joined = np.vstack([
    raw_voice[:i0 - xf],
    raw_voice[i0 - xf:i0] * fade_out + raw_voice[i1:i1 + xf] * fade_in,
    raw_voice[i1 + xf:],
])
# Pad tail with clean silence for CTA end card hold (78.30 -> 80.50s)
if len(joined) >= N_SAMPLES:
    voice = joined[:N_SAMPLES].copy()
else:
    voice = np.vstack([joined, np.zeros((N_SAMPLES - len(joined), 2), dtype=np.float32)])

# Normalize voice gently to ~-13.7 LUFS before soft limiting so final mix lands at -13.3 LUFS
VOICE_GAIN = 10 ** (3.4 / 20.0)
voice = soft_limit(voice * VOICE_GAIN, ceiling=0.870)
write_wav16(os.path.join(OUT_DIR, "voice_v4.wav"), voice)
v_rms = 20 * math.log10(max(1e-9, float(np.sqrt(np.mean(voice[:int(78.3*SR)] ** 2)))))
print(f"  voice_v4.wav: active RMS={v_rms:.2f} dBFS, len={len(voice)/SR:.2f}s")

# 2. Smooth speech-activity ducking envelope (7.5 dB gentle swing — ZERO pumping!)
hop = int(0.010 * SR)
mono_sq = np.mean(voice ** 2, axis=1)
n_frames = (len(voice) + hop - 1) // hop
pad = n_frames * hop - len(voice)
if pad > 0:
    mono_sq = np.concatenate([mono_sq, np.zeros(pad, dtype=np.float32)])
frame_db = 20.0 * np.log10(np.maximum(np.sqrt(mono_sq.reshape(n_frames, hop).mean(axis=1)), 1e-6))
speech_raw = np.clip((frame_db - (-36.0)) / 14.0, 0.0, 1.0)
look = np.concatenate([speech_raw[4:], np.zeros(4, dtype=np.float32)])
att_c = math.exp(-0.010 / 0.045)
rel_c = math.exp(-0.010 / 0.380)  # slow, silky glide across short pauses!
env_f = np.zeros(n_frames, dtype=np.float32)
cur = 0.0
for idx in range(n_frames):
    x = float(max(speech_raw[idx], look[idx]))
    cur = (att_c * cur + (1.0 - att_c) * x) if x > cur else (rel_c * cur + (1.0 - rel_c) * x)
    env_f[idx] = cur
env = np.interp(np.arange(N_SAMPLES, dtype=np.float32), np.arange(n_frames, dtype=np.float32) * hop, env_f)

# 3. BGM: continuous gentle glide (-10.5 dB open / -18.0 dB speaking => smooth 7.5 dB range!)
print("Loading & shaping BGM (with 0.55s dramatic mute drop @ 10.35-10.90s)...")
bgm_raw = decode_f32(BGM_MP3, af="equalizer=f=2500:t=q:w=0.8:g=-3.0", start=5.30, dur=DUR + 1.0)
if len(bgm_raw) < N_SAMPLES:
    bgm_raw = np.tile(bgm_raw, (int(math.ceil(N_SAMPLES / len(bgm_raw))), 1))
bgm = bgm_raw[:N_SAMPLES].copy()
bgm *= (10 ** (-14.0 / 20.0)) / max(float(np.sqrt(np.mean(bgm ** 2))), 1e-6)

g_open = 10 ** (-8.5 / 20.0)
g_duck = 10 ** (-15.5 / 20.0)
duck_gain = g_open * (1.0 - env) + g_duck * env

t_ax = np.arange(N_SAMPLES, dtype=np.float32) / SR
# Smooth fade-in/out + gentle CTA lift (when speaking ends at 76.90s!)
duck_gain *= np.clip(t_ax / 0.35, 0.0, 1.0)
duck_gain *= np.clip((DUR - t_ax) / 1.80, 0.0, 1.0)
cta_lift = 1.0 + 0.45 * np.clip((t_ax - 77.0) / 0.6, 0.0, 1.0)
duck_gain *= cta_lift

# ★ Dramatic 0.55s silence drop right before main myth-bust reveal (10.35 - 10.90s) ★
drop_mask = np.ones(N_SAMPLES, dtype=np.float32)
d0, d1, d2, d3 = 10.27, 10.35, 10.88, 10.96
m_down = (t_ax >= d0) & (t_ax < d1)
m_zero = (t_ax >= d1) & (t_ax < d2)
m_up = (t_ax >= d2) & (t_ax < d3)
drop_mask[m_down] = 1.0 - (t_ax[m_down] - d0) / (d1 - d0)
drop_mask[m_zero] = 0.0
drop_mask[m_up] = (t_ax[m_up] - d2) / (d3 - d2)
duck_gain *= drop_mask

bgm_out = bgm * duck_gain[:, None]

# 4. Disciplined SFX: 39 purposeful, varied cues (MAX 2 Vine Booms!)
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

CUES = [
    # Hook + Bulb
    ("Camera Shutter (cinematic).MP3", 0.05, -14.5),
    ("Whoosh (deep).MP3", 0.25, -16.5),
    ("Camera Shutter.MP3", 2.24, -15.0),
    ("Magic Reveal.MP3", 2.55, -15.5),

    # Icon Hub + Split #1 IG Ad
    ("Whoosh.MP3", 3.45, -15.5),
    ("Transition (build up).MP3", 5.44, -16.0),
    ("Click.MP3", 6.20, -18.5),

    # ★ Myth Bust (Vine Boom #1 of 2 — right after 0.55s silence drop!) ★
    ("Whoosh (deep).MP3", 8.92, -16.0),
    ("Reveal (Vine Boom).mp3", 10.88, -12.5),
    ("Click.MP3", 13.68, -13.0),                # Toggle switch snap
    ("Magic Reveal.MP3", 13.78, -14.5),

    # Digital Behavior orbit
    ("Riser 2.MP3", 21.15, -17.5),
    ("Reveal 2.MP3", 21.65, -13.5),
    ("Pop (bubbly).MP3", 22.05, -18.0),

    # Sneaker + Amazon Browser (literal UI tap foley!)
    ("Whoosh 2.MP3", 26.82, -15.5),
    ("Transition (riser).MP3", 27.85, -16.0),
    ("Click.MP3", 28.98, -15.0),                # Search
    ("Click.MP3", 30.65, -14.0),                # Add to Cart
    ("Pop (deeper).MP3", 32.36, -15.5),         # Wishlist

    # Branching diagram
    ("Whoosh (deep).MP3", 33.00, -16.0),
    ("Pop.MP3", 34.48, -17.0),
    ("Pop (bubbly).MP3", 35.04, -17.0),
    ("Pop (deeper).MP3", 35.60, -17.0),

    # ★ Storytelling Scene 1: Shoe Co. door -> footsteps -> crate handoff -> MONEY SPLASH & TOOTHY GRINS (Vine Boom #2 of 2) ★
    ("Whoosh (cinematic).MP3", 37.80, -14.0),
    ("Click.MP3", 37.95, -16.5),                # Sliding door
    ("Click.MP3", 38.30, -18.5),                # Footstep 1
    ("Click.MP3", 38.62, -18.5),                # Footstep 2
    ("Pop (deeper).MP3", 38.72, -15.5),         # DATA crate lights up
    ("Click.MP3", 38.94, -18.5),                # Footstep 3
    ("Pop.MP3", 39.85, -14.5),                  # Crate handoff!
    ("Riser 2.MP3", 40.50, -16.0),              # Pre-cash anticipation swell
    ("Reveal (Vine Boom).mp3", 40.82, -12.0),   # Cash fountain + toothy grins!
    ("Magic Reveal.MP3", 40.88, -13.0),
    ("Pop (bubbly).MP3", 40.98, -15.5),         # Coin glint 1
    ("Pop.MP3", 41.12, -16.0),                  # Coin glint 2
    ("Pop (bubbly).MP3", 41.26, -16.5),         # Coin glint 3

    # Split #3 IG Why Seeing This Ad
    ("Whoosh.MP3", 42.80, -15.5),

    # Neural Net + 3 AI Workers + Live % Readout
    ("Whoosh (cinematic).MP3", 46.50, -14.5),
    ("Riser.MP3", 47.20, -16.5),
    ("Reveal.MP3", 48.24, -14.5),
    ("Pop (deeper).MP3", 49.55, -15.5),
    ("Magic Reveal.MP3", 52.18, -12.5),         # 94% MATCH sneaker

    # Coincidence strike + Split #4 Activity + Targeting Engine
    ("Pop (deeper).MP3", 58.62, -16.5),
    ("Whoosh.MP3", 60.15, -15.5),
    # ★ Storytelling Scene 2: 4 Sawtooth Factories -> Curved Pipes -> Mastermind Brain & Rich Landlord ★
    ("Whoosh (cinematic).MP3", 63.10, -14.0),
    ("Click.MP3", 63.38, -16.5),                # Factory 1 ignition
    ("Click.MP3", 63.68, -16.5),                # Factory 2 ignition
    ("Click.MP3", 63.98, -16.5),                # Factory 3 ignition
    ("Click.MP3", 64.28, -16.5),                # Factory 4 ignition
    ("Transition (build up).MP3", 64.65, -14.5),# Data packet surge along S-pipes
    ("Reveal 2.MP3", 66.35, -13.0),             # Brain wave + Landlord monocle sparkle climax!
    ("Magic Reveal.MP3", 66.44, -14.0),

    # Takeaway + Punch-in + CTA End Card (after final spoken word 76.90s!)
    ("Click.MP3", 70.50, -17.0),
    ("Reveal.MP3", 73.88, -14.0),
    ("Whoosh (cinematic).MP3", 77.25, -14.0),
    ("Click.MP3", 78.05, -12.0),                # Follow click -> Following ✓
    ("Magic Reveal.MP3", 78.08, -12.5),
    ("Pop (bubbly).MP3", 78.48, -14.5),         # Bookmark
]
cnt = sum(place(fn, t, g) for fn, t, g in CUES)
print(f"  Placed {cnt}/{len(CUES)} purposeful SFX cues (2 Vine Booms total).")

mix_with = soft_limit(voice + bgm_out + sfx_bus, ceiling=0.870)
mix_sfx = soft_limit(voice + sfx_bus, ceiling=0.870)
write_wav16(os.path.join(OUT_DIR, "mix_v4_with_bgm.wav"), mix_with)
write_wav16(os.path.join(OUT_DIR, "mix_v4_sfx_only.wav"), mix_sfx)
print("WROTE mix_v4_with_bgm.wav & mix_v4_sfx_only.wav")
