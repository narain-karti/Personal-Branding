"""
V11.5 SAFE-ZONE POLISH (Instagram Reels 1080x1920 -> 3:4 Grid View 1080x1440 [y:240-1680] + UI Icon Rail [x>910, y:1170-1680])
Run AFTER patch_v11_anime_master.py so everything is reproducible from scratch/index_v11_pre_b5.html.
"""
import os, re

PROJ = r"c:\Users\pnara\Downloads\Personal Branding\reel_04_project"
INDEX = os.path.join(PROJ, "index.html")
html = open(INDEX, encoding="utf-8").read()

def must_replace(s, old, new, label):
    assert old in s, f"Missing target for {label}: {old[:120]!r}"
    return s.replace(old, new, 1)

# ── 1. Behind-head punch words: keep wide & legible ABOVE/BEHIND hair for 9:16 playback!
#    (At y>=268 the close-up head width ~646px completely hides short words behind the skull;
#     keep them at top:124-138px and pick any full-screen graphic or clean live frame for the 3:4 grid cover.) ──
#    (Intentionally preserved from V11.4 base.)

# ── 2. Split #1 / #3 / #4 phone mockups: fit strictly inside y:248-710 (clear of y<240 & caption@730) ──
html = must_replace(html,
    """.phone-light {
    position: absolute; left: 50%; margin-left: -136px; top: 150px;
    width: 272px; height: 552px; border-radius: 34px; background: #1A1611; padding: 7px;""",
    """.phone-light {
    position: absolute; left: 50%; margin-left: -120px; top: 248px;
    width: 240px; height: 462px; border-radius: 30px; background: #1A1611; padding: 6px;""",
    "phone-light-safe")
html = must_replace(html,
    'class="phone-light" style="top:190px;height:520px;"><video id="vid-ig3"',
    'class="phone-light" style="top:248px;height:462px;"><video id="vid-ig3"',
    "phone-ig3-safe")

# Lift Split #4 "Algorithm Predicted" pill below y=240 if present
html = re.sub(r'(id="b16-pred"[^>]*top:\s*)(?:[0-9]{1,3})px', r'\g<1>252px', html)

# ── 3. Beat 5 Anime (8.92-12.32s): chips >=266, title >=334, sprites inside x:56-988, bar above y=1650 & clear of UI rail ──
b5_repls = [
    ('style="position:absolute;left:58px;right:58px;top:172px;z-index:26;display:flex;justify-content:space-between;align-items:flex-start;"',
     'style="position:absolute;left:68px;right:68px;top:266px;z-index:26;display:flex;justify-content:space-between;align-items:flex-start;"',
     "b5-hdr-chips"),
    ('style="position:absolute;left:58px;right:58px;top:248px;z-index:26;font-family:\'Archivo\',sans-serif;font-weight:900;font-size:66px;line-height:0.94;color:#F7F3EC;text-shadow:7px 7px 0 #3E7A82;"',
     'style="position:absolute;left:68px;right:68px;top:334px;z-index:26;font-family:\'Archivo\',sans-serif;font-weight:900;font-size:60px;line-height:0.94;color:#F7F3EC;text-shadow:7px 7px 0 #3E7A82;"',
     "b5-title"),
    ('    position: absolute; left: 112px; top: 446px; z-index: 20;',
     '    position: absolute; left: 112px; top: 484px; z-index: 20;', "b5-bubble-y"),
    ('style="right:92px;top:450px;transform:rotate(6deg);">MIC ON?',
     'style="right:98px;top:488px;transform:rotate(6deg);">MIC ON?', "b5-sticky1"),
    ('style="right:132px;top:526px;background:#EFE9DF;transform:rotate(-5deg);">COINCIDENCE?',
     'style="right:138px;top:562px;background:#EFE9DF;transform:rotate(-5deg);">COINCIDENCE?', "b5-sticky2"),
    ('style="position:absolute;left:22px;top:635px;width:548px;z-index:12;',
     'style="position:absolute;left:56px;top:662px;width:496px;z-index:12;', "b5-char-susp"),
    ('style="position:absolute;left:18px;top:625px;width:552px;z-index:12;',
     'style="position:absolute;left:52px;top:654px;width:500px;z-index:12;', "b5-char-shock"),
    ('style="position:absolute;left:602px;top:705px;width:342px;height:520px;border-radius:42px;',
     'style="position:absolute;left:584px;top:716px;width:326px;height:496px;border-radius:40px;', "b5-ph-front"),
    ('style="position:absolute;left:508px;top:630px;width:540px;opacity:0;z-index:16;',
     'style="position:absolute;left:504px;top:662px;width:482px;opacity:0;z-index:16;', "b5-ph-xray"),
    ("""  .b5-stamp {
    position: absolute; left: 50%; margin-left: -305px; top: 1300px; width: 610px; z-index: 25;""",
     """  .b5-stamp {
    position: absolute; left: 50%; margin-left: -300px; top: 1286px; width: 560px; z-index: 25;""", "b5-stamp"),
    ("""  .b5-verdict-bar {
    position: absolute; left: 74px; right: 74px; bottom: 192px; z-index: 26;
    background: #EFE9DF; border: 5px solid #1A1611; border-radius: 12px;
    padding: 16px 24px; box-shadow: 9px 9px 0 #D49642;
    display: flex; justify-content: space-between; align-items: center;
    font-family: 'GeistMono', monospace; font-weight: 900; font-size: 21px; color: #1A1611;
  }""",
     """  .b5-verdict-bar {
    position: absolute; left: 74px; right: 178px; bottom: 274px; z-index: 26;
    background: #EFE9DF; border: 5px solid #1A1611; border-radius: 12px;
    padding: 13px 20px; box-shadow: 9px 9px 0 #D49642;
    display: flex; justify-content: space-between; align-items: center;
    font-family: 'GeistMono', monospace; font-weight: 900; font-size: 19px; color: #1A1611;
  }""", "b5-verdict-bar"),
]
for old, new, lbl in b5_repls:
    html = must_replace(html, old, new, lbl)

# ── 4. Beat 8 Blueprint (20.82-25.18s): title >=266, exhibits in x:76-896, footer above y=1650 & clear of UI rail ──
b8_repls = [
    ('style="position:absolute;left:70px;right:70px;top:168px;display:flex;justify-content:space-between;align-items:flex-end;border-bottom:3px solid rgba(239,233,223,0.6);padding-bottom:16px;z-index:10;"',
     'style="position:absolute;left:94px;right:94px;top:264px;display:flex;justify-content:space-between;align-items:flex-end;border-bottom:3px solid rgba(239,233,223,0.6);padding-bottom:14px;z-index:10;"',
     "b8-hdr"),
    ('    position: absolute; width: 356px; padding: 18px 22px; background: #EFE9DF;',
     '    position: absolute; width: 320px; padding: 16px 20px; background: #EFE9DF;', "bp-ex-w"),
    ('id="bp-ex1" class="bp-ex-card" style="left:66px;top:565px;"',
     'id="bp-ex1" class="bp-ex-card" style="left:78px;top:572px;"', "bp-ex1"),
    ('id="bp-ex2" class="bp-ex-card" style="right:66px;top:565px;box-shadow:9px 9px 0 #D49642;"',
     'id="bp-ex2" class="bp-ex-card" style="left:576px;top:572px;box-shadow:9px 9px 0 #D49642;"', "bp-ex2"),
    ('id="bp-ex3" class="bp-ex-card" style="left:66px;top:1215px;box-shadow:9px 9px 0 #C25536;"',
     'id="bp-ex3" class="bp-ex-card" style="left:78px;top:1215px;box-shadow:9px 9px 0 #C25536;"', "bp-ex3"),
    ('id="bp-ex4" class="bp-ex-card" style="right:66px;top:1215px;"',
     'id="bp-ex4" class="bp-ex-card" style="left:576px;top:1215px;"', "bp-ex4"),
    ('style="position:absolute;left:70px;right:70px;bottom:84px;display:flex;justify-content:space-between;',
     'style="position:absolute;left:102px;right:184px;bottom:268px;display:flex;justify-content:space-between;',
     "b8-foot"),
]
for old, new, lbl in b8_repls:
    html = must_replace(html, old, new, lbl)

# ── 5. Beat 11-12 Comic (33.00-42.76s): panel tag >=262, caption clear of bottom-right UI rail ──
html = must_replace(html,
    'position: absolute; left: 54px; top: 184px; padding: 14px 26px; z-index: 18;',
    'position: absolute; left: 72px; top: 262px; padding: 12px 24px; z-index: 18;', "comic-tag-safe")
html = must_replace(html,
    'position: absolute; left: 56px; right: 56px; bottom: 256px; padding: 18px 24px; z-index: 18;',
    'position: absolute; left: 72px; right: 180px; bottom: 268px; padding: 14px 20px; z-index: 18;', "comic-cap-safe")

# ── 6. Beat 14 Halftone Dossier (46.50-53.95s): HUD >=264, title >=332, bots clear of UI rail, meter >=274 ──
b14_repls = [
    ("""  .hd-hud {
    position: absolute; left: 52px; right: 52px; top: 170px; z-index: 22;""",
     """  .hd-hud {
    position: absolute; left: 68px; right: 68px; top: 264px; z-index: 22;""", "hd-hud"),
    ("""  .hd-title {
    position: absolute; left: 52px; right: 52px; top: 248px; z-index: 22; text-align: left;
    font-family: 'Archivo', sans-serif; font-weight: 900; font-size: 74px; line-height: 0.92;""",
     """  .hd-title {
    position: absolute; left: 68px; right: 68px; top: 332px; z-index: 22; text-align: left;
    font-family: 'Archivo', sans-serif; font-weight: 900; font-size: 64px; line-height: 0.94;""", "hd-title"),
    ('<g transform="translate(178, 1345)"><g id="hd-bot-scout">',
     '<g transform="translate(204, 1318)"><g id="hd-bot-scout">', "hd-scout-sz"),
    ('<g transform="translate(902, 1345)"><g id="hd-bot-analyst">',
     '<g transform="translate(796, 1318)"><g id="hd-bot-analyst">', "hd-analyst-sz"),
    ('<g transform="translate(540, 1495)"><g id="hd-bot-chief">',
     '<g transform="translate(500, 1468)"><g id="hd-bot-chief">', "hd-chief-sz"),
    ("""  .hd-stamp {
    position: absolute; left: 50%; margin-left: -208px; top: 1240px; width: 416px; z-index: 24;""",
     """  .hd-stamp {
    position: absolute; left: 50%; margin-left: -206px; top: 1236px; width: 400px; z-index: 24;""", "hd-stamp-sz"),
    ("""  .hd-meter {
    position: absolute; left: 86px; right: 86px; bottom: 205px; z-index: 22;
    background: #EFE9DF; border: 5px solid #1A1611; border-radius: 14px;
    padding: 16px 24px; box-shadow: 9px 9px 0 #D49642;
  }""",
     """  .hd-meter {
    position: absolute; left: 74px; right: 180px; bottom: 254px; z-index: 22;
    background: #EFE9DF; border: 5px solid #1A1611; border-radius: 14px;
    padding: 12px 20px; box-shadow: 9px 9px 0 #D49642;
  }""", "hd-meter-sz"),
]
for old, new, lbl in b14_repls:
    html = must_replace(html, old, new, lbl)

# ── 7. Beat 17 Factory (62.50-67.14s): settle scale 0.87 inside 3:4 band + float ticket above y=1650 & clear of UI rail ──
html = must_replace(html,
    'tl.to("#al-cam", {scale:0.96, x:0, y:-26, duration:0.52, ease:"expo.out"}, 65.70);',
    'tl.to("#al-cam", {scale:0.86, x:-24, y:-40, duration:0.52, ease:"expo.out"}, 65.70);',
    "al-cam-settle-safe")
html = must_replace(html,
    """.al-dock {
    position: absolute; left: 0; right: 0; bottom: 0; height: 174px;
    background: #EFE9DF; border-top: 5px solid #1A1611; z-index: 22;
    display: flex; align-items: center; justify-content: center; padding: 0 56px 26px;
    box-shadow: 0 -10px 28px rgba(26,22,17,0.12);
  }""",
    """.al-dock {
    position: absolute; left: 0; right: 0; bottom: 270px; height: 100px;
    background: transparent; border-top: none; z-index: 22;
    display: flex; align-items: center; justify-content: flex-start; padding: 0 180px 0 74px;
    box-shadow: none; pointer-events: none;
  }""",
    "al-dock-safe")

with open(INDEX, "w", encoding="utf-8") as f:
    f.write(html)
print(f"WROTE V11.5 SAFE-ZONE MASTER {INDEX} ({len(html):,} bytes!)")
