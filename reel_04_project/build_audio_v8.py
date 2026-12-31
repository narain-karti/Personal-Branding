"""
Build V8 audio masters cleanly using existing zero-drift voice_v6.wav (exact 1.00x V5/V6/V7 pace, DUR=78.9667s)
and auto-leveled Grant Steller BGM (+20.8-23.4 dB voice SNR), adding crisp transition SFX into & back out
of EVERY scene PLUS the new Beat 14 3D AI War Room whip-pans, decoy rejections, and 98.4% lock-on!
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
        wf.setnchannels(2)
        wf.setsampwidth(2)
        wf.setframerate(SR)
        wf.writeframes((arr * 32767.0).astype(np.int16).tobytes())

def soft_limit(arr, ceiling=0.880):
    peak = np.max(np.abs(arr))
    if peak <= ceiling: return arr
    out = arr.copy()
    knee = ceiling * 0.90
    span = ceiling - knee
    over = np.abs(out) > knee
    mag = np.abs(out[over])
    out[over] = np.sign(out[over]) * (knee + span * np.tanh((mag - knee) / max(span, 1e-6)))
    return out

voice = load_wav16(os.path.join(AUD_DIR, "voice_v6.wav"))
N_SAMPLES = len(voice)

# Auto-leveled ultra-clean BGM (exact verified V6 curve!)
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
duck_gain *= 1.0 + 1.15 * np.clip((t_ax - (SPEAKER_DUR + 0.14)) / 0.45, 0.0, 1.0)
e_n = int(0.008 * SR)
duck_gain[:e_n] *= np.linspace(0.0, 1.0, e_n, dtype=np.float32)
duck_gain[-e_n:] *= np.linspace(1.0, 0.0, e_n, dtype=np.float32)

# Myth-bust drop & scared-of dim
for ta, tb, factor in [(M(10.35), M(10.84), 0.0), (M(71.92), M(73.42), 0.28)]:
    m = np.ones(N_SAMPLES, dtype=np.float32)
    m[(t_ax >= ta - 0.08) & (t_ax < ta)] = 1.0 - (1.0 - factor) * (t_ax[(t_ax >= ta - 0.08) & (t_ax < ta)] - (ta - 0.08)) / 0.08
    m[(t_ax >= ta) & (t_ax < tb)] = factor
    m[(t_ax >= tb) & (t_ax < tb + 0.18)] = factor + (1.0 - factor) * (t_ax[(t_ax >= tb) & (t_ax < tb + 0.18)] - tb) / 0.18
    duck_gain *= m

bgm_out = bgm * duck_gain[:, None]

# Comprehensive V8 Transition + Redesigned Beat 14 War Room SFX!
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

CUES = [
    # Hook + behind-head swaps + Bulb
    ("Camera Shutter (cinematic).MP3", 0.04, -14.5, None),
    ("Pop.MP3", 1.12, -18.0, None),
    ("Camera Shutter.MP3", M(2.22), -15.0, None),
    ("Magic Reveal.MP3", M(2.88), -15.0, None),
    ("Whoosh 2.MP3", M(3.45), -16.0, None),           # Shared to FRIEND + frosted cards
    ("Pop (bubbly).MP3", M(3.68), -17.5, None),
    ("Reveal 2.MP3", M(4.56), -16.0, None),           # SUDDENLY + IG Ad ping

    # B4 Split #1 IG Ad IN + Light Airy "FAHH" + Iris IN to B5
    ("Transition (build up).MP3", M(5.44), -15.0, None),
    ("Whoosh.MP3", M(5.48), -15.5, None),
    ("Click.MP3", M(6.20), -18.5, None),
    ("Whoosh (deep).MP3", M(8.46), -15.5, "highpass=f=180,lowpass=f=2200"),
    ("Whoosh (cinematic).MP3", M(8.48), -19.0, "highpass=f=360,lowpass=f=3400"),

    # B5 Mic Off Iris IN + Myth Boom + Diagonal Curtain OUT to speaker (B6)!
    ("Whoosh (deep).MP3", M(8.92), -14.5, None),
    ("Reveal (Vine Boom).mp3", M(10.88), -12.5, None),
    ("Whoosh (cinematic).MP3", M(12.26), -14.5, None),  # Diagonal Curtain peel back to speaker!
    ("Pop (deeper).MP3", M(13.18), -17.0, None),        # Strike LISTENING
    ("Click.MP3", M(13.85), -13.5, None),
    ("Magic Reveal.MP3", M(13.92), -14.5, None),

    # B8 Digital Behavior Iris IN + Reverse Iris OUT back to speaker!
    ("Whoosh 2.MP3", M(20.82), -14.2, None),
    ("Riser 2.MP3", M(23.25), -17.0, None),
    ("Reveal 2.MP3", M(23.80), -13.5, None),
    ("Pop (bubbly).MP3", M(24.05), -17.5, None),
    ("Whoosh (deep).MP3", M(25.18), -14.5, None),       # Iris Collapse back to speaker!

    # B10A Shutter Blades IN -> B10B Curtain Split IN -> B11 Skew Wipe IN -> B12 Dual Gate IN -> B13 IN!
    ("Camera Shutter (cinematic).MP3", M(26.78), -14.5, None),
    ("Whoosh 2.MP3", M(26.82), -15.0, None),
    ("Transition (riser).MP3", M(27.85), -15.0, None),
    ("Click.MP3", M(29.26), -15.0, None),
    ("Click.MP3", M(30.65), -14.0, None),
    ("Pop (deeper).MP3", M(32.36), -15.5, None),
    ("Whoosh (deep).MP3", M(33.00), -14.2, None),       # Skew Wipe into B11!
    ("Pop.MP3", M(34.48), -17.0, None),
    ("Pop (bubbly).MP3", M(35.04), -17.0, None),
    ("Pop (deeper).MP3", M(35.60), -17.0, None),
    ("Whoosh (cinematic).MP3", M(37.80), -13.5, None),  # Dual Gate into B12 Deal!
    ("Pop (deeper).MP3", M(38.68), -15.5, None),
    ("Pop.MP3", M(39.85), -14.5, None),
    ("Riser 2.MP3", M(40.48), -15.5, None),
    ("Reveal (Vine Boom).mp3", M(40.82), -11.8, None),  # Money Explosion!
    ("Magic Reveal.MP3", M(40.88), -12.5, None),
    ("Pop (bubbly).MP3", M(41.05), -15.5, None),
    ("Reveal 2.MP3", M(41.35), -16.0, None),
    ("Whoosh.MP3", M(42.80), -14.2, None),              # Wipe UP into B13 Split!

    # ★ B14 REDESIGNED AI DETECTIVE WAR ROOM: Portal IN -> Whip-Pans -> Decoy Rejects -> 98.4% Lock -> Portal OUT to Speaker! ★
    ("Whoosh (cinematic).MP3", M(46.50), -13.5, None),  # 3D Portal Crash-Zoom IN!
    ("Riser.MP3", M(47.20), -15.5, None),
    ("Whoosh 2.MP3", M(47.80), -14.5, None),            # Camera Whip-Pan LEFT -> Agent A TRACKER
    ("Click.MP3", M(48.30), -15.0, None),               # Clue #1 scan!
    ("Whoosh 2.MP3", M(49.15), -14.5, None),            # Camera Whip-Pan RIGHT -> Agent B BEHAVIOR
    ("Pop (deeper).MP3", M(50.00), -14.5, None),        # Guess #1 Headphones -> REJECT!
    ("Whoosh (deep).MP3", M(50.45), -15.0, None),       # Camera Tilt-Down -> Holo Table
    ("Pop (deeper).MP3", M(50.90), -14.5, None),        # Guess #2 Watch -> REJECT!
    ("Reveal.MP3", M(51.65), -12.2, None),              # ★ 98.4% SNEAKER LOCK-ON!
    ("Magic Reveal.MP3", M(51.72), -12.5, None),        # Holo deploy sparkle!
    ("Reveal 2.MP3", M(53.88), -13.5, None),            # Portal Collapse OUT back to Live Speaker!
    ("Whoosh (deep).MP3", M(53.94), -14.0, None),

    # B15-B17 + Split Curtains OUT to Speaker + CTA Fold!
    ("Pop (deeper).MP3", M(58.62), -16.5, None),
    ("Whoosh.MP3", M(60.15), -14.2, None),              # Whip into B16 Split #4
    ("Whoosh (cinematic).MP3", M(64.26), -13.8, None),  # Gate into B17 Landlord HQ!
    ("Click.MP3", M(64.58), -16.5, None),
    ("Click.MP3", M(64.86), -16.5, None),
    ("Click.MP3", M(65.14), -16.5, None),
    ("Click.MP3", M(65.42), -16.5, None),
    ("Transition (build up).MP3", M(65.72), -14.5, None),
    ("Reveal 2.MP3", M(67.12), -13.0, None),
    ("Magic Reveal.MP3", M(67.22), -13.8, None),
    ("Whoosh (cinematic).MP3", M(68.02), -14.2, None),  # Twin Split-Curtain OUT back to Live Speaker!
    ("Riser 2.MP3", M(73.10), -14.5, None),
    ("Reveal.MP3", M(74.40), -13.0, None),
    ("Whoosh (cinematic).MP3", SPEAKER_DUR + 0.04, -13.0, None),  # 3D Fold to CTA!
    ("Click.MP3", SPEAKER_DUR + 0.78, -12.0, None),
    ("Magic Reveal.MP3", SPEAKER_DUR + 0.82, -12.0, None),
    ("Pop (bubbly).MP3", SPEAKER_DUR + 1.24, -14.0, None),
]

cnt = sum(place(fn, t, g, af) for fn, t, g, af in CUES)
print(f"Placed {cnt}/{len(CUES)} V8 transition + War Room SFX cues.")

mix_with = soft_limit(voice + bgm_out + sfx_bus, ceiling=0.880)
mix_sfx = soft_limit(voice + sfx_bus, ceiling=0.880)
write_wav16(os.path.join(AUD_DIR, "mix_v8_with_bgm.wav"), mix_with)
write_wav16(os.path.join(AUD_DIR, "mix_v8_sfx_only.wav"), mix_sfx)
print("WROTE mix_v8_with_bgm.wav & mix_v8_sfx_only.wav cleanly!")
