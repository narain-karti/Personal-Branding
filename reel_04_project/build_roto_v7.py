"""
Generate crisp, flicker-free person-cutout VP9 alpha (.webm) overlays
directly from speaker_v6_graded.mp4 (EXACT matching color & pixels!)
for depth-masked text & 3D elements BEHIND the speaker:
  1. speaker_fg_00_06.webm  (0.00s - 5.55s, 167 frames @ 30fps)
  2. speaker_fg_12_15.webm  (12.20s - 14.80s, 78 frames @ 30fps)

Uses MediaPipe SelfieSegmentation (model_selection=0 gives cleaner portrait/hair contour)
+ temporal EMA smoothing (0.72/0.28) + morphological cleanup + soft hair-edge feather.
"""
import os, subprocess, tempfile
import cv2
import numpy as np
import mediapipe as mp

SRC = r"c:\Users\pnara\Downloads\Personal Branding\reel_04_project\assets\video\speaker_v6_graded.mp4"
OUT_DIR = r"c:\Users\pnara\Downloads\Personal Branding\reel_04_project\assets\video"
SCR = r"C:\Users\pnara\.gemini\antigravity\brain\3cbde32c-025e-4508-b6f7-fa136035378d\scratch"

RANGES = [
    ("speaker_fg_00_06.webm", 0.00, 5.55, 1.50, "roto_check_150.png"),
    ("speaker_fg_12_15.webm", 12.20, 14.80, 13.20, "roto_check_1320.png"),
]

cap = cv2.VideoCapture(SRC)
fps = cap.get(cv2.CAP_PROP_FPS)
w = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
h = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))
print(f"SOURCE: {w}x{h} @ {fps:.3f} fps")

mp_seg = mp.solutions.selfie_segmentation
seg = mp_seg.SelfieSegmentation(model_selection=0)

k_open = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (5, 5))
k_erode = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (3, 3))

for out_name, t0, t1, chk_t, chk_png in RANGES:
    f0 = int(round(t0 * 30))
    f1 = int(round(t1 * 30))
    n_frames = f1 - f0
    chk_idx = int(round(chk_t * 30)) - f0
    out_path = os.path.join(OUT_DIR, out_name)
    print(f"\nProcessing {out_name}: frames {f0}..{f1-1} ({n_frames} frames, {t0:.2f}-{t1:.2f}s)...")

    cap.set(cv2.CAP_PROP_POS_FRAMES, f0)
    prev_m = None

    # Pipe raw RGBA frames straight into FFmpeg VP9 alpha encoder (zero temp PNG bloat!)
    cmd = [
        "ffmpeg", "-y", "-v", "error",
        "-f", "rawvideo", "-pix_fmt", "rgba", "-s", f"{w}x{h}", "-r", "30", "-i", "-",
        "-c:v", "libvpx-vp9", "-pix_fmt", "yuva420p", "-b:v", "0", "-crf", "24",
        "-deadline", "good", "-cpu-used", "3", "-auto-alt-ref", "0",
        "-metadata:s:v:0", "alpha_mode=1", "-an", out_path
    ]
    proc = subprocess.Popen(cmd, stdin=subprocess.PIPE)

    for i in range(n_frames):
        ok, bgr = cap.read()
        if not ok:
            print(f"  WARN: EOF at i={i}")
            break
        rgb = cv2.cvtColor(bgr, cv2.COLOR_BGR2RGB)
        res = seg.process(rgb)
        m = res.segmentation_mask.astype(np.float32)

        # Temporal EMA smoothing eliminates frame-to-frame edge flicker
        if prev_m is not None:
            m = 0.72 * m + 0.28 * prev_m
        prev_m = m.copy()

        # Soft sigmoid ramp to sharpen silhouette without jagged binary edges
        m_sharp = np.clip((m - 0.42) / 0.30, 0.0, 1.0)
        m_u8 = (m_sharp * 255).astype(np.uint8)
        m_u8 = cv2.morphologyEx(m_u8, cv2.MORPH_OPEN, k_open)
        m_u8 = cv2.erode(m_u8, k_erode, iterations=1)
        m_u8 = cv2.GaussianBlur(m_u8, (5, 5), 1.4)

        rgba = np.dstack([rgb, m_u8])
        proc.stdin.write(rgba.tobytes())

        if i == chk_idx:
            # Visual QA: composite cutout onto #1E293B navy + #2563EB giant text behind head!
            bg = np.full((h, w, 3), (38, 28, 18), dtype=np.uint8)
            cv2.putText(bg, "BEHIND", (60, 560), cv2.FONT_HERSHEY_SIMPLEX, 7.5, (255, 255, 255), 26, cv2.LINE_AA)
            cv2.putText(bg, "HEAD!", (80, 820), cv2.FONT_HERSHEY_SIMPLEX, 7.5, (246, 165, 96), 26, cv2.LINE_AA)
            a = (m_u8.astype(np.float32) / 255.0)[:, :, None]
            comp = (bgr.astype(np.float32) * a + bg.astype(np.float32) * (1.0 - a)).astype(np.uint8)
            cv2.imwrite(os.path.join(SCR, chk_png), comp)

    proc.stdin.close()
    rc = proc.wait()
    if rc != 0:
        raise RuntimeError(f"FFmpeg failed for {out_name} rc={rc}")
    sz = os.path.getsize(out_path) / (1024 * 1024)
    print(f"  DONE {out_name} ({sz:.2f} MB)")

cap.release()
seg.close()
print("\nALL_ROTO_DONE")
