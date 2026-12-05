from gen import *

SEND = "நண்பருக்கு அனுப்புங்கள்."


def box(x, y, w, h, stroke=LINE, sw=2, fill="#123A57", rx=12):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"/>'


def chip(x, y, w, lab, t, col="#fff", stroke=LINE):
    return (f'<g class="a" data-t="{t:.2f}">{box(x, y, w, 64, stroke, 3 if stroke != LINE else 2)}'
            f'<text x="{x + w/2:.0f}" y="{y + 43}" text-anchor="middle" style="font:700 26px Inter" fill="{col}">{esc(lab)}</text></g>')


# =====================================================================================================
# REEL 56: Recap quiz – tap drill (D − P), dial indicator reading, vernier reading. Target ~28 s. CTA: SAVE.
# Hook format: (2) countdown quiz. Options considered:
#   "M10 × 1.5 tap drill = ?" (countdown quiz with 8.5 / 9.0 / 10.0; chosen: specific numbers, 3-2-1 ring from frame 1,
#       answered in scene 2 (before the halfway mark) and echoed in scene 5)
#   "3 கேள்வி, 3 வினாடி" (countdown, no number – rejected) / "Ø10 drill for M10?" (wrong vs right – used by Reel 31)
# Sources: the already-verified teaching points of Reels 31, 20 and 19 (specs files/toolkit/specs/batchJ.py and batchH.py):
#   Reel 31 – Dormer Pramet "Which size should I pre-drill?": cutting tap, nominal size reduced by the pitch (D − P);
#     forming taps need larger pre-drilling (maker's table). M10 × 1.5 → 10 − 1.5 = 8.5 mm.
#   Reel 20 – Mitutoyo dial indicator (e.g. 2046S: 0.01 mm graduation, 1 mm per revolution, revolution counter):
#     reading = counter × 1 mm + pointer divisions × 0.01 mm → 1 + 35 × 0.01 = 1.35 mm.
#   Reel 19 – Mitutoyo vernier caliper, 0.02 mm graduation: reading = main scale + coinciding vernier line × 0.02
#     → 16 + 12 × 0.02 = 16.24 mm.
#   All drawings schematic; values are examples.
# ---- Reel 56 rev 2 diagrams (reviewer GENESIS-20261203-CHANGE-56): true clockwise 0–100 dial with the pointer at 35
# (35 × 3.6° = 126° clockwise from top zero), and true 0.02 mm vernier geometry (50 vernier divisions over 49 main mm,
# division 0.98 mm; Mitutoyo E11003 pp.18–20), shown as a cropped overview plus a magnified view of lines 10–14.
import math as _m
def _dial56(cx=215, cy=275, r=150):
    o = [f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="#0A2236" stroke="{LINE}" stroke-width="4"/>', '<g stroke="#7FA6C4">']
    for k in range(100):
        L = 22 if k % 10 == 0 else (15 if k % 5 == 0 else 9)
        w = 3 if k % 5 == 0 else 2
        o.append(f'<path d="M{cx} {cy - r + 6}V{cy - r + 6 + L}" stroke-width="{w}" transform="rotate({k*3.6:.1f} {cx} {cy})"/>')
    o.append('</g><g style="font:700 20px Inter" fill="#fff" text-anchor="middle">')
    for v in range(0, 100, 10):
        a = _m.radians(v * 3.6); rr = r - 46
        o.append(f'<text x="{cx + rr*_m.sin(a):.1f}" y="{cy - rr*_m.cos(a) + 7:.1f}">{v}</text>')
    o.append('</g>')
    o.append(f'<circle cx="{cx}" cy="{cy - 48}" r="24" fill="#123A57" stroke="{LINE}" stroke-width="2"/>'
             f'<text x="{cx}" y="{cy - 38}" text-anchor="middle" style="font:700 26px Inter" fill="{OR}">1</text>')
    a = _m.radians(126); tx, ty = cx + (r - 14)*_m.sin(a), cy - (r - 14)*_m.cos(a)
    o.append(f'<path d="M{cx} {cy}L{tx:.1f} {ty:.1f}" stroke="{OR}" stroke-width="6" stroke-linecap="round"/><circle cx="{cx}" cy="{cy}" r="11" fill="{OR}"/>')
    mx, my = cx + (r + 26)*_m.sin(a), cy - (r + 26)*_m.cos(a) + 8
    o.append(f'<text class="a" data-t="0.3" x="{mx:.1f}" y="{my:.1f}" text-anchor="middle" style="font:800 26px Inter" fill="{OR}">35</text>')
    o.append(f'<text x="{cx}" y="{cy + r + 40}" text-anchor="middle" style="font:600 20px Plex" fill="#BFD6E8">SMALL DIAL = COUNTER (1)</text>')
    return ''.join(o)
def _vern56():
    o = []
    s1, x1, m0 = 34, 70, 14            # overview: 34 px per mm, main 14…33 mm
    X = lambda mm: x1 + (mm - m0)*s1
    o.append(f'<rect x="40" y="70" width="698" height="62" fill="#123A57" stroke="{LINE}" stroke-width="2"/>')
    o.append('<g stroke="#fff" stroke-width="2">' + ''.join(f'<path d="M{X(mm):.1f} 132V{104 if mm % 5 else 92}"/>' for mm in range(14, 34)) + '</g>')
    o.append('<g style="font:600 18px Plex" fill="#BFD6E8" text-anchor="middle">' + ''.join(f'<text x="{X(mm):.1f}" y="88">{mm}</text>' for mm in (16, 20, 25, 30)) + '</g>')
    o.append(f'<rect x="{X(16.24)-14:.1f}" y="132" width="{X(16.24+17*0.98)-X(16.24)+28:.1f}" height="50" fill="#0A2236" stroke="{OR}" stroke-width="2"/>')
    o.append(f'<g stroke="{OR}" stroke-width="2">' + ''.join(f'<path d="M{X(16.24+k*0.98):.1f} 132V{158 if k % 5 else 168}"/>' for k in range(18)) + '</g>')
    o.append(f'<text x="{X(16.24):.1f}" y="200" text-anchor="middle" style="font:700 18px Inter" fill="{OR}">0</text>')
    o.append(f'<text class="a" data-t="0.2" x="{X(16.24)+10:.1f}" y="226" style="font:700 20px Inter" fill="{OR}">0 between 16 and 17 → 16 + …</text>')
    # magnified view of vernier lines 10–14 around main 26…30 mm (160 px per mm)
    s2, x2 = 160, 70
    Z = lambda mm: x2 + (mm - 26)*s2
    o.append(f'<text x="40" y="262" style="font:600 18px Plex" fill="#9FC3DD">MAGNIFIED: VERNIER LINES 10–14</text>')
    o.append(f'<rect x="40" y="272" width="698" height="56" fill="#123A57" stroke="{LINE}" stroke-width="2"/>')
    o.append('<g stroke="#fff" stroke-width="3">' + ''.join(f'<path d="M{Z(mm):.1f} 328V292"/>' for mm in range(26, 31)) + '</g>')
    o.append('<g style="font:600 16px Plex" fill="#BFD6E8" text-anchor="middle">' + ''.join(f'<text x="{Z(mm)+18:.1f}" y="292">{mm}</text>' for mm in range(26, 31)) + '</g>')
    o.append(f'<rect x="40" y="328" width="698" height="56" fill="#0A2236" stroke="{OR}" stroke-width="2"/>')
    for k in range(10, 15):
        x = Z(16.24 + k*0.98)
        o.append(f'<path d="M{x:.1f} 328V364" stroke="{OR}" stroke-width="3"/><text x="{x:.1f}" y="380" text-anchor="middle" style="font:600 14px Plex" fill="#F5C48A">{k}</text>')
    xg = Z(28.0)
    o.append(f'<path class="pulse" data-t="0.4" d="M{xg:.1f} 286V368" stroke="{GRN}" stroke-width="4"/>')
    o.append(f'<text class="a" data-t="0.4" x="{xg+12:.1f}" y="404" style="font:700 18px Inter" fill="{GRN}">12th LINE = MAIN 28 (ALIGNED)</text>')
    return ''.join(o)
DIAL56 = _dial56()
VERN56 = _vern56()

H56 = dict(hook="M10 × 1.5 tap drill = ?", hsize=70, hook2="3 வினாடியில் பதில்? (cut tap)", h2size=44, s=0, e=4.2, svg=f'''
<text class="fig" x="24" y="44">RECAP QUIZ · 1 OF 3</text><text class="fig" x="754" y="44" text-anchor="end" style="fill:{OR}">METRIC COARSE</text>
<circle class="until" data-end="3.0" cx="389" cy="250" r="140" fill="none" stroke="#2E5878" stroke-width="18"/>
<circle class="draw" data-t="0" data-d="3.0" data-lin="1" data-hide="1" pathLength="1" cx="389" cy="250" r="140" fill="none" stroke="{OR}" stroke-width="18" transform="rotate(-90 389 250)"/>
<text class="count" data-t="0" data-n="3" x="389" y="295" text-anchor="middle" style="font:800 130px Inter" fill="#fff">3</text>
<g style="font:700 50px Inter" fill="#fff">
<rect x="40" y="470" width="210" height="130" rx="18" fill="#123A57" stroke="{LINE}" stroke-width="3"/><text x="145" y="553" text-anchor="middle">8.5</text>
<rect x="284" y="470" width="210" height="130" rx="18" fill="#123A57" stroke="{LINE}" stroke-width="3"/><text x="389" y="553" text-anchor="middle">9.0</text>
<rect x="528" y="470" width="210" height="130" rx="18" fill="#123A57" stroke="{LINE}" stroke-width="3"/><text x="633" y="553" text-anchor="middle">10.0</text></g>
<text x="389" y="660" text-anchor="middle" style="font:600 28px Inter" fill="#9FC3DD">mm · ANSWER IN THIS REEL</text>
<text class="a" data-t="3.1" x="389" y="250" text-anchor="middle" style="font:800 44px Inter" fill="{OR}">TIME'S UP</text>''')

R56 = dict(id="56", slug="Recap_Quiz_Tap_Dial_Vernier", scenes=[
 H56,
 dict(s=4.2, e=10.6, tag="ANSWER 1  /  02", title="Drill = D − P", tsize=80, sub="10 − 1.5 = 8.5 mm", ssize=50,
      svg=fig("CUT TAP · ISO METRIC COARSE", "REEL 31", orange=True) + f'''
<g class="a" data-t="0.2">{box(40, 70, 698, 110, LINE, 2)}<text x="66" y="118" style="font:700 30px Inter" fill="#fff">M10 × 1.5 → D = 10, P = 1.5</text>
<text x="66" y="160" class="mo" style="font-size:28px">DRILL = 10 − 1.5 = 8.5 mm</text></g>{tick(690, 125, 0.6)}
<g class="a" data-t="0.9">{box(40, 210, 698, 110, RED, 3)}<text x="66" y="258" style="font:700 30px Inter" fill="#fff">Ø10 DRILL</text>
<text x="66" y="300" style="font:600 24px Plex" fill="#BFD6E8">NO MATERIAL LEFT FOR THE THREAD</text></g>{cross(690, 265, 1.1)}
<text class="m a" data-t="1.4" x="389" y="390" text-anchor="middle" style="font-size:22px">FORMING TAP: LARGER DRILL · MAKER'S CHART</text>
<text class="m a" data-t="1.4" x="389" y="440" text-anchor="middle" style="font-size:20px">RULE OF THUMB · DORMER PRAMET PRE-DRILL GUIDE</text>''',
      body="Cut tap-க்கு drill = D − P. Forming tap-க்கு tap maker chart பாருங்கள்.", body_t=1.7),
 dict(s=10.6, e=16.8, tag="QUIZ 2  /  03", title="Counter 1, pointer 35", tsize=64, sub="= 1.35 mm", ssize=54,
      svg=fig("DIAL INDICATOR · 0.01 mm · 1 mm/REV", "REEL 20", orange=True) + f'''
{DIAL56}
<g class="a" data-t="0.6">{box(440, 120, 300, 300, OR, 3)}
<text x="590" y="180" text-anchor="middle" style="font:700 26px Inter" fill="#fff">COUNTER × 1 mm</text>
<text x="590" y="222" text-anchor="middle" class="mo" style="font-size:26px">1 × 1 = 1.00</text>
<text x="590" y="280" text-anchor="middle" style="font:700 26px Inter" fill="#fff">POINTER × 0.01</text>
<text x="590" y="322" text-anchor="middle" class="mo" style="font-size:26px">35 × 0.01 = 0.35</text>
<text x="590" y="390" text-anchor="middle" style="font:800 36px Inter" fill="{GRN}">= 1.35 mm</text></g>
<text class="m a" data-t="1.2" x="389" y="490" text-anchor="middle" style="font-size:20px">EXAMPLE · CHECK YOUR MODEL'S MANUAL · SCHEMATIC</text>''',
      body="Pointer மட்டும் படித்தால் 0.35 என்று தவறு; counter-ஐயும் சேர்த்து 1.35 mm.", body_t=1.7),
 dict(s=16.8, e=22.8, tag="QUIZ 3  /  04", title="Vernier: 16 + 12th line", tsize=60, sub="16 + 12 × 0.02 = 16.24", ssize=48,
      svg=fig("VERNIER CALIPER · 0.02 mm", "REEL 19", orange=True) + f'''
{VERN56}
<g class="a" data-t="0.8">{box(40, 414, 698, 66, GRN, 3)}<text x="66" y="457" class="mo" style="font-size:28px;fill:{GRN}">16 + 12 × 0.02 = 16.24 mm  (NOT 16.12)</text></g>
<text class="m a" data-t="1.2" x="389" y="505" text-anchor="middle" style="font-size:18px">MITUTOYO 0.02 mm VERNIER · 50 DIV = 49 mm · CROPPED VIEW</text>''',
      body="ஒத்துப்போகும் கோடு × 0.02 mm; 0.01 என்று எடுத்தால் 16.12 – தவறு.", body_t=1.7),
 dict(s=22.8, e=28.2, tag="REMEMBER  /  05", title="3 answers", tsize=80, sub="8.5 · 1.35 · 16.24 mm", ssize=50,
      svg=fig("RECAP") + chip(40, 66, 214, "D − P = 8.5", 0.1, OR, OR) + chip(282, 66, 214, "1 + 0.35", 0.2, OR, OR)
          + chip(524, 66, 214, "16 + 0.24", 0.3, OR, OR) + '''
<text class="w a" data-t="0.6" x="40" y="230" style="font-size:30px">"Tap drill, dial, vernier – formula</text>
<text class="w a" data-t="0.6" x="40" y="276" style="font-size:30px"> சொல்லி, கணக்கைக் காட்டுவேன்."</text>
<text class="m a" data-t="1.0" x="40" y="450" style="font-size:22px">SOURCES OF REELS 31 · 20 · 19 · SCHEMATIC</text>''',
      cta=True, cta_t=1.6),
])


# =====================================================================================================
# REEL 57: Gauge block stack – fewest blocks, start from the last digit, wring. Target ~28 s. CTA: SEND.
# Hook format: (3) wrong vs right. Options considered:
#   "41.125 mm: 6 blocks?" (wrong vs right: the strike line draws over a 6-block stack and the 4-block stack drops in from frame 1; chosen: specific
#       size and count, answered in scene 2 and echoed in scene 5)
#   "41.125 = ? blocks · 3-2-1" (countdown quiz – Reel 56 is a countdown) / "Gauge block stack எப்படி?" (interview question)
# Sources (read 3 Dec 2026):
#   Mitutoyo "Quick Guide to Precision Measuring Instruments – Gauge Blocks" (catalogue p.E-33; copy hosted at
#     assets.testequity.com/te1/Documents/pdf/mitutoyo/Mitutoyo_Gauge-Blocks-Quick-Guide_Manual_0625.pdf):
#     "Selection, Preparation and Assembly of a Gauge Block Stack ... a. Use the minimum number of blocks whenever possible.
#     b. Select thick gauge blocks whenever possible. c. Select the size from the one that has the least significant digit
#     required, and then work back through the more significant digits." (2) clean; (3) check the measuring faces for burrs
#     with an optical flat; (4) "Apply a very small amount of oil ... (Wipe the face until the oil film is almost removed.)";
#     (5) wring: thick blocks – cross at 90° and rotate with slight force; thin blocks – first wring onto a thick block.
#     "Thermal Stabilization Time": figure of a 100 mm steel block elongating when held with bare hands.
#   Mitutoyo catalogue E section (mitutoyo.com/webfoo/wp-content/uploads/E_section.pdf), Series 516 103-block set:
#     1.005 (1) · 1.01–1.49 step 0.01 (49) · 0.5–24.5 step 0.5 (49) · 25–100 step 25 (4).
#   Worked example (arithmetic, 103-block set): 41.125 → 1.005 (last digit) → 40.12 left → 1.12 → 39 left → 14 → 25 left → 25.
#     1.005 + 1.12 + 14 + 25 = 41.125 (4 blocks). Wrong example: 1.005 + 1.12 + 1.5 + 2.5 + 10 + 25 = 41.125 (6 blocks).
#   Drawing schematic.
def stack(x, y, sizes, hs, col, t0=0.0, dt=0.0, cls="a"):
    out, yy = [], y
    for k, (s, h) in enumerate(zip(sizes, hs)):
        yy -= h
        out.append(f'<g class="{cls}" data-t="{t0 + k*dt:.2f}"><rect x="{x}" y="{yy}" width="200" height="{h}" fill="#9DB9D0" stroke="{col}" stroke-width="2.5"/>'
                   f'<text x="{x+100}" y="{yy + h/2 + 9}" text-anchor="middle" style="font:700 24px Inter" fill="{PANEL}">{esc(s)}</text></g>')
    return "".join(out)


H57 = dict(hook="41.125 mm: 6 blocks?", hsize=76, hook2="தவறு! 4 blocks போதும்", h2size=52, s=0, e=4.2, flash_t=1.0, svg=f'''
<text class="fig" x="24" y="44">GAUGE BLOCK STACK · SCHEMATIC</text><text class="fig" x="754" y="44" text-anchor="end" style="fill:{OR}">MITUTOYO</text>
<g>{stack(90, 560, ["25", "10", "2.5", "1.5", "1.12", "1.005"], [120, 80, 56, 56, 56, 56], RED)}
<path class="draw" data-t="0" data-d="0.8" pathLength="1" d="M70 150L310 560" stroke="{RED}" stroke-width="6"/>
<text x="190" y="620" text-anchor="middle" style="font:800 36px Inter" fill="{RED}">6 BLOCKS</text></g>
<g class="move" data-t="0" data-d="1.0" data-dy="140">{stack(480, 420, ["25", "14", "1.12", "1.005"], [140, 110, 56, 56], GRN)}</g>
<text class="a" data-t="0.8" x="580" y="620" text-anchor="middle" style="font:800 36px Inter" fill="{GRN}">4 BLOCKS</text>
<text class="a" data-t="1.4" x="389" y="700" text-anchor="middle" style="font:800 32px Inter" fill="#fff">SAME SIZE · FEWER JOINTS</text>''')

R57 = dict(id="57", slug="Gauge_Block_Stack_Fewest_Blocks", scenes=[
 H57,
 dict(s=4.2, e=11.2, tag="ANSWER  /  02", title="Start from the last digit", tsize=60, sub="41.125 → 4 blocks", ssize=50,
      svg=fig("103-BLOCK SET · mm", "MITUTOYO p.E-33", orange=True) + code(40, 70, [
          [("41.125 − ", "#E6F0F7"), ("1.005", OR), ("  = 40.12", "#E6F0F7")],
          [("40.12  − ", "#E6F0F7"), ("1.12 ", OR), ("  = 39", "#E6F0F7")],
          [("39     − ", "#E6F0F7"), ("14   ", OR), ("  = 25", "#E6F0F7")],
          [("25     − ", "#E6F0F7"), ("25   ", OR), ("  = 0", GRN)]], t0=0.2, dt=0.4, size=32, lh=56, w=698)
          + '<text class="a" data-t="2.0" x="389" y="380" text-anchor="middle" style="font:800 34px Inter" fill="#7FD18B">1.005 + 1.12 + 14 + 25 = 41.125</text>'
          + '<text class="m a" data-t="2.2" x="389" y="450" text-anchor="middle" style="font-size:20px">MITUTOYO SERIES 516 103-BLOCK SET · EXAMPLE</text>',
      body="கடைசி digit-ல் இருந்து தொடங்குங்கள்; குறைந்த எண்ணிக்கை, தடிமனான blocks (Mitutoyo).", body_t=2.4),
 dict(s=11.2, e=17.0, tag="CHECK  /  03", title="Prepare the faces", tsize=74, sub="Wring-க்கு முன்", ssize=50,
      svg=fig("BEFORE WRINGING", "MITUTOYO", orange=True) + '<path d="M30 190H748M30 330H748" stroke="#2E5878" stroke-width="2"/>'
          + checkrow(115, 1, "CLEAN THE FACES", "Cleaning agent-ஆல் துடையுங்கள்", 0.2)
          + checkrow(255, 2, "CHECK FOR BURRS", "Optical flat-ஆல் சோதனை", 0.7)
          + checkrow(395, 3, "OIL, THEN WIPE ALMOST OFF", "மிகக் குறைந்த oil film", 1.2),
      body="Burr அல்லது அழுக்கு இருந்தால் blocks சரியாக ஒட்டாது; stack அளவு தவறும்.", body_t=1.7),
 dict(s=17.0, e=22.8, tag="WRING  /  04", title="Cross, then rotate", tsize=74, sub="Thin block: thick மேல் முதலில்", ssize=46,
      svg=fig("THICK BLOCKS · TOP VIEW · SCHEMATIC") + f'''
<rect x="180" y="150" width="140" height="260" fill="#9DB9D0" stroke="{LINE}" stroke-width="3"/>
<g class="rock" data-cx="250" data-cy="280" data-off="90" data-amp="-90" data-mode="peak" data-per="4" data-stop="2.0">
<rect x="180" y="150" width="140" height="260" fill="{OR}" fill-opacity="0.75" stroke="#fff" stroke-width="3"/></g>
<text x="250" y="460" text-anchor="middle" style="font:600 22px Plex" fill="#BFD6E8">CROSS AT 90° → ROTATE</text>
<g class="a" data-t="0.8">{box(400, 110, 338, 300, OR, 3)}
<text x="569" y="160" text-anchor="middle" style="font:700 24px Inter" fill="#fff">THICK + THICK</text>
<text x="569" y="196" text-anchor="middle" style="font:600 20px Plex" fill="#BFD6E8">CROSS 90°, SLIGHT FORCE</text>
<text x="569" y="260" text-anchor="middle" style="font:700 24px Inter" fill="#fff">THIN BLOCKS</text>
<text x="569" y="296" text-anchor="middle" style="font:600 20px Plex" fill="#BFD6E8">WRING ONTO A THICK</text>
<text x="569" y="326" text-anchor="middle" style="font:600 20px Plex" fill="#BFD6E8">BLOCK FIRST (NO BENDING)</text>
<text x="569" y="384" text-anchor="middle" style="font:700 22px Inter" fill="{OR}">HANDLE BRIEFLY</text></g>''',
      body="கையின் வெப்பத்தால் block நீளும்; thermal stabilization-க்கு நேரம் கொடுங்கள் (Mitutoyo).", body_t=1.7),
 dict(s=22.8, e=28.2, tag="REMEMBER  /  05", title="6 அல்ல, 4 blocks", tsize=72, sub="41.125 = 1.005 + 1.12 + 14 + 25", ssize=40,
      svg=fig("HOW TO ANSWER") + chip(40, 66, 214, "FEWEST", 0.1, OR, OR) + chip(282, 66, 214, "LAST DIGIT", 0.2, OR, OR)
          + chip(524, 66, 214, "THICK FIRST", 0.3, OR, OR) + '''
<text class="w a" data-t="0.6" x="40" y="230" style="font-size:30px">"கடைசி digit-ல் தொடங்கி, குறைந்த</text>
<text class="w a" data-t="0.6" x="40" y="276" style="font-size:30px"> blocks-ஆல் stack செய்து wring செய்வேன்."</text>
<text class="m a" data-t="1.0" x="40" y="450" style="font-size:22px">MITUTOYO GAUGE BLOCK QUICK GUIDE · SCHEMATIC</text>''',
      cta=True, cta_t=1.6, cta_icon="send", cta_text=SEND),
])

REELS = [R56, R57]
