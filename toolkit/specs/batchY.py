from gen import *

SEND = "நண்பருக்கு அனுப்புங்கள்."


def box(x, y, w, h, stroke=LINE, sw=2, fill="#123A57", rx=12):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"/>'


def chip(x, y, w, lab, t, col="#fff", stroke=LINE):
    return (f'<g class="a" data-t="{t:.2f}">{box(x, y, w, 64, stroke, 3 if stroke != LINE else 2)}'
            f'<text x="{x + w/2:.0f}" y="{y + 43}" text-anchor="middle" style="font:700 24px Inter" fill="{col}">{esc(lab)}</text></g>')


# =====================================================================================================
# REEL 63: Caliper inside measurement – read the MAXIMUM for an inside diameter; MINIMUM for groove width and depth.
# Target 28.2 s. CTA: SAVE. Hook format: (4) verbatim interview question. Options considered:
#   "Inside Ø: max or min?" (interview question; chosen: jaws already sweeping across the bore at frame 1, the chord
#       readings 16.00 → 19.60 → 20.00 appear as it moves; answered in scene 2 at 4.2 s; echoed in scene 5)
#   "Bore reads 19.60?" (wrong vs right – rejected: Reel 62 the slot before is wrong vs right)
#   "3-2-1: max or min?" (countdown quiz – rejected: Reel 61 used the countdown)
# Source (verified 7 Dec 2026, Mitutoyo "Quick Guide to Measurement" E11003, printed p.21 (PDF p.23), downloaded from
#   mitutoyo.com/webfoo/wp-content/uploads/E11003-Quick-Guide.pdf and text-extracted):
#     "2. Inside measurement: Insert the inside jaw as deeply as possible before measurement. Read the maximum indicated
#      value during inside measurement. Read the minimum indicated value during groove width measurement.
#      3. Depth measurement: Read the minimum indicated value during depth measurement." Figure: L < ΦD.
#   Geometry (why): a chord off the centre is shorter than the diameter, L = 2√(R² − e²); Ø20 example, e = 2 mm →
#   2√(100 − 4) = 19.596 ≈ 19.60; e = 6 mm → 2√64 = 16.00; e = 0 → 20.00. A tilted jaw pair in a groove or a tilted
#   depth bar spans a longer, slanted line, so it reads more than the true size → the minimum is the true value.
#   Values are examples. Drawings schematic, offsets exaggerated for visibility.
CX, CY, R = 389, 400, 200   # bore Ø20 at 20 px/mm


def bore(cy=CY, r=R, lab=True):
    return (f'<circle cx="{CX}" cy="{cy}" r="{r}" fill="#0A2236" stroke="{LINE}" stroke-width="3"/>'
            f'<circle cx="{CX}" cy="{cy}" r="4" fill="{LAB}"/>'
            + (f'<text x="{CX}" y="{cy + r + 40}" text-anchor="middle" style="font:700 26px Inter" fill="{LAB}">BORE Ø20 · EXAMPLE</text>' if lab else ""))


def chord(y, e_px, col, sw=5, dash=""):
    import math
    half = math.sqrt(R * R - e_px * e_px)
    d = f' stroke-dasharray="{dash}"' if dash else ""
    return f'<path d="M{CX - half:.0f} {y}H{CX + half:.0f}" stroke="{col}" stroke-width="{sw}"{d} marker-start="url(#ao)" marker-end="url(#ao)"/>'


H63 = dict(hook="Inside Ø: max or min?", hsize=78, hook2="Interview: எந்த reading சரி?", h2size=50, s=0, e=4.2, svg=f'''
<text class="fig" x="24" y="44">TOP VIEW · CALIPER INSIDE JAWS</text><text class="fig" x="754" y="44" text-anchor="end" style="fill:{OR}">SCHEMATIC</text>
{bore()}
{chord(CY - 120, 120, "#7FA6C4", 3, "10 8")}
<text class="a" data-t="0.3" x="{CX}" y="{CY - 134}" text-anchor="middle" style="font:700 30px Inter" fill="{RED}">16.00</text>
{chord(CY - 40, 40, "#7FA6C4", 3, "10 8")}
<text class="a" data-t="1.2" x="{CX}" y="{CY - 54}" text-anchor="middle" style="font:700 30px Inter" fill="{OR}">19.60</text>
<g class="until" data-end="2.3"><g class="move" data-t="0" data-d="2.2" data-dy="120"><path d="M{CX - 160} {CY - 120}H{CX + 160}" stroke="{OR}" stroke-width="7"/>
<circle cx="{CX - 160}" cy="{CY - 120}" r="9" fill="{OR}"/><circle cx="{CX + 160}" cy="{CY - 120}" r="9" fill="{OR}"/></g></g>
<g class="a" data-t="2.3"><path d="M{CX - R} {CY}H{CX + R}" stroke="{GRN}" stroke-width="6" marker-start="url(#ao)" marker-end="url(#ao)"/>
<text x="{CX}" y="{CY + 44}" text-anchor="middle" style="font:800 34px Inter" fill="{GRN}">20.00</text></g>
<text class="pulse" data-t="2.8" x="389" y="730" text-anchor="middle" style="font:800 36px Inter" fill="{OR}">WHICH ONE IS THE Ø?</text>''')

R63 = dict(id="63", slug="Caliper_Inside_Max_Groove_Depth_Min", scenes=[
 H63,
 dict(s=4.2, e=11.2, tag="ANSWER  /  02", title="Inside Ø = MAX", tsize=80, sub="Off-centre = chord, smaller", ssize=48,
      svg=fig("BORE Ø20 · EXAMPLE VALUES", "MITUTOYO E11003", orange=True)
          + '<circle cx="200" cy="290" r="170" fill="#0A2236" stroke="#CFE3F2" stroke-width="3"/><circle cx="200" cy="290" r="4" fill="#9FC3DD"/>'
          + f'<path class="a" data-t="0.3" d="M33 256H367" stroke="{OR}" stroke-width="5" stroke-dasharray="10 8"/>'
          + f'<path class="a" data-t="0.9" d="M30 290H370" stroke="{GRN}" stroke-width="6" marker-start="url(#ao)" marker-end="url(#ao)"/>'
          + code(400, 100, [
              [("e 2 mm  → 19.60", OR)],
              [("e 0     → 20.00", GRN)],
              [("MAX = Ø", GRN)]], t0=0.4, dt=0.5, size=28, lh=56, w=350)
          + '<text class="m a" data-t="1.8" x="420" y="340" style="font-size:20px">L = 2√(R² − e²)</text>'
          + '<text class="m a" data-t="1.8" x="420" y="376" style="font-size:20px">e = OFFSET FROM CENTRE</text>'
          + '<text class="m a" data-t="2.0" x="420" y="440" style="font-size:20px">EXAGGERATED FOR VISIBILITY</text>',
      body="Jaws-ஐ ஆழமாக நுழைத்து, அதிகபட்ச reading-ஐப் படியுங்கள்.", body_t=2.4),
 dict(s=11.2, e=17.0, tag="CHECK  /  03", title="Groove, depth = MIN", tsize=76, sub="Tilt = reads bigger", ssize=50,
      svg=fig("TILT ADDS LENGTH · SCHEMATIC", "MITUTOYO E11003", orange=True) + f'''
<g class="a" data-t="0.2"><text x="40" y="100" style="font:700 26px Inter" fill="#fff">GROOVE WIDTH</text>
<rect x="40" y="130" width="90" height="250" fill="{STEEL}" stroke="{LINE}" stroke-width="2"/><rect x="250" y="130" width="90" height="250" fill="{STEEL}" stroke="{LINE}" stroke-width="2"/>
<path d="M130 300H250" stroke="{GRN}" stroke-width="6" marker-start="url(#ao)" marker-end="url(#ao)"/>
<path d="M130 200L250 150" stroke="{RED}" stroke-width="4" stroke-dasharray="10 8"/></g>
<text class="a" data-t="0.8" x="190" y="430" text-anchor="middle" style="font:700 26px Inter" fill="{GRN}">MIN = WIDTH</text>
<g class="a" data-t="1.2"><text x="420" y="100" style="font:700 26px Inter" fill="#fff">DEPTH</text>
<path d="M420 160H520V380H640V160H740" stroke="{LINE}" stroke-width="3" fill="none"/>
<path d="M580 160V380" stroke="{GRN}" stroke-width="6" marker-end="url(#ao)"/>
<path d="M540 160L620 380" stroke="{RED}" stroke-width="4" stroke-dasharray="10 8"/></g>
<text class="a" data-t="1.8" x="580" y="430" text-anchor="middle" style="font:700 26px Inter" fill="{GRN}">MIN = DEPTH</text>
<text class="m a" data-t="2.0" x="389" y="490" text-anchor="middle" style="font-size:20px">RED = TILTED · READS MORE</text>''',
      body="Groove width, depth: குறைந்தபட்ச reading.", body_t=2.2),
 dict(s=17.0, e=22.8, tag="INTERVIEW  /  04", title="Say the reason", tsize=80, sub="Chord short · tilt long", ssize=50,
      svg=fig("CALIPER READING RULE", "MITUTOYO QUICK GUIDE p.21", orange=True) + code(40, 70, [
          [("INSIDE Ø      → ", "#E6F0F7"), ("MAX", GRN)],
          [("GROOVE WIDTH  → ", "#E6F0F7"), ("MIN", OR)],
          [("DEPTH         → ", "#E6F0F7"), ("MIN", OR)],
          [("JAWS: AS DEEP AS POSSIBLE", "#E6F0F7")]], t0=0.2, dt=0.45, size=30, lh=60, w=698)
          + '<text class="m a" data-t="2.2" x="389" y="430" text-anchor="middle" style="font-size:20px">VALUES ARE EXAMPLES · DRAWING TOLERANCE GOVERNS</text>',
      body="காரணம்: chord Ø-ஐ விடச் சிறியது; tilt அளவைக் கூட்டும்.", body_t=2.4),
 dict(s=22.8, e=28.2, tag="REMEMBER  /  05", title="Inside Ø → MAX", tsize=80, sub="Groove, depth → MIN", ssize=50,
      svg=fig("HOW TO ANSWER") + chip(40, 66, 214, "BORE: MAX", 0.1, GRN, GRN) + chip(282, 66, 214, "GROOVE: MIN", 0.2, OR, OR)
          + chip(524, 66, 214, "DEPTH: MIN", 0.3, OR, OR) + '''
<text class="w a" data-t="0.6" x="40" y="230" style="font-size:30px">"Bore-ல் jaws-ஐ அசைத்து max = 20.00;</text>
<text class="w a" data-t="0.6" x="40" y="276" style="font-size:30px"> 19.60 என்பது off-centre chord."</text>
<text class="m a" data-t="1.0" x="40" y="450" style="font-size:22px">MITUTOYO E11003 · SCHEMATIC</text>''',
      cta=True, cta_t=1.6),
])


# =====================================================================================================
# REEL 64: Micrometer parallax – look directly at the index (fiducial) line; an angled view shifts the reading.
# Target 28.2 s. CTA: SEND. Hook format: (1) cold-open demo. Options considered:
#   "6.24 or 6.25?" (cold-open demo; chosen: the eye already looking at an angle at frame 1, the oblique sight line lands
#       on 24 (red) at ~1.2 s, the eye moves straight over the index line and reads 25 (green) at ~3.2 s; echoed in scene 5)
#   "Read from the side?" (interview question – rejected: Reel 63 the slot before is the interview question)
#   "3-2-1: which line?" (countdown quiz – kept for a later reel)
# Sources (verified 7 Dec 2026):
#   Mitutoyo "Quick Guide to Measurement" E11003, printed p.10 (PDF p.12), General Notes on Using the Micrometer, 3:
#     "Look directly at the fiducial line when taking a reading against the thimble graduations. If the graduation lines
#      are viewed from an angle, the correct alignment position of the lines cannot be read due to parallax error."
#     Figure: (a) from above the index line, (b) looking directly at the index line, (c) from below the index line.
#   Same guide, printed p.21 (PDF p.23), Calipers 4: look straight at the vernier graduation line; an oblique view shifts
#     the matching position by ΔX; "the JIS stipulates that the step height should be no more than 0.3 mm."
#   Mitutoyo E12024 "Check Points for Measuring Instruments": dial calipers, vernier calipers and height gages – read the
#     graduations from directly above to avoid parallax error (pp.14, 15, 20, 21).
#   Reading arithmetic (metric 0.01 mm micrometer, see Reel 15): sleeve 6 mm (0.5 line not showing) + thimble 25 × 0.01
#   = 6.25 mm; one line off = 6.24 mm. The size of the shift depends on viewing angle and step height; the drawing is
#   exaggerated for visibility and the values are examples.
TL = 400   # thimble graduation level
SL = 520   # sleeve / index-line level
FX = 389   # index line x


def scale(t0=0.0):
    ticks = "".join(f'<path d="M{FX + k*60} {TL}v-34" stroke="#fff" stroke-width="3"/>'
                    f'<text x="{FX + k*60}" y="{TL - 46}" text-anchor="middle" style="font:700 26px Inter" fill="#fff">{25 + k}</text>'
                    for k in (-3, -2, -1, 0, 1, 2, 3))
    return f'''<g class="a" data-t="{t0}">
<rect x="40" y="{TL}" width="698" height="20" fill="#6C93B4"/><text x="60" y="{TL + 60}" style="font:600 22px Plex" fill="{LAB}">THIMBLE EDGE</text>
<rect x="40" y="{SL}" width="698" height="20" fill="{STEEL}"/><text x="60" y="{SL + 60}" style="font:600 22px Plex" fill="{LAB}">SLEEVE</text>
<path d="M{FX} {SL}v-26" stroke="{OR}" stroke-width="5"/><text x="{FX + 14}" y="{SL - 6}" style="font:700 22px Inter" fill="{OR}">INDEX LINE</text>
{ticks}</g>'''


def eye(x, y, col="#fff"):
    return (f'<ellipse cx="{x}" cy="{y}" rx="34" ry="20" fill="none" stroke="{col}" stroke-width="4"/>'
            f'<circle cx="{x}" cy="{y}" r="9" fill="{col}"/>')


# Oblique eye at (189, 120): the line from the eye to the index line (389, 520) crosses the thimble level y=400 at
# x = 389 − 120 × (200/400) = 329 = the "24" tick (schematic). Straight eye at (389, 120): crosses at 389 = "25".
H64 = dict(hook="6.24 or 6.25?", hsize=96, hook2="கோணத்தில் படித்தால் தவறு", h2size=44, s=0, e=4.2, flash_t=1.2, svg=f'''
<text class="fig" x="24" y="44">END VIEW · MICROMETER · SCHEMATIC</text><text class="fig" x="754" y="44" text-anchor="end" style="fill:{OR}">EXAGGERATED</text>
{scale()}
<path d="M189 120L{FX} {SL}" stroke="{RED}" stroke-width="4" stroke-dasharray="12 8" class="until" data-end="2.0"/>
<g class="move" data-t="2.0" data-d="1.0" data-dx="200"><g class="until" data-end="99">{eye(189, 120)}</g></g>
<g class="a shake" data-t="1.0"><text x="200" y="680" text-anchor="middle" style="font:800 52px Inter" fill="{RED}">6.24</text></g>{cross(290, 662, 1.1)}
<path class="a" data-t="3.0" d="M{FX} 140V{SL}" stroke="{GRN}" stroke-width="4" stroke-dasharray="12 8"/>
<g class="a" data-t="3.1"><text x="560" y="680" text-anchor="middle" style="font:800 52px Inter" fill="{GRN}">6.25</text></g>{tick(660, 662, 3.2)}''')

R64 = dict(id="64", slug="Micrometer_Parallax_Read_Straight", scenes=[
 H64,
 dict(s=4.2, e=11.2, tag="ANSWER  /  02", title="Look straight", tsize=80, sub="Eye in line with index line", ssize=46,
      svg=fig("MITUTOYO E11003 p.10 · (a) (b) (c)", "SCHEMATIC", orange=True) + f'''
<rect x="40" y="300" width="698" height="16" fill="#6C93B4"/><rect x="40" y="380" width="698" height="16" fill="{STEEL}"/>
<path d="M389 380v-22" stroke="{OR}" stroke-width="5"/>
<g class="a" data-t="0.3">{eye(150, 110, RED)}<path d="M150 110L389 380" stroke="{RED}" stroke-width="3" stroke-dasharray="10 8"/>
<text x="150" y="70" text-anchor="middle" style="font:700 24px Inter" fill="{RED}">(a) ✗</text></g>
<g class="a" data-t="0.8">{eye(389, 110, GRN)}<path d="M389 130V380" stroke="{GRN}" stroke-width="4" stroke-dasharray="10 8"/>
<text x="389" y="70" text-anchor="middle" style="font:700 24px Inter" fill="{GRN}">(b) ✓</text></g>
<g class="a" data-t="1.3">{eye(628, 110, RED)}<path d="M628 110L389 380" stroke="{RED}" stroke-width="3" stroke-dasharray="10 8"/>
<text x="628" y="70" text-anchor="middle" style="font:700 24px Inter" fill="{RED}">(c) ✗</text></g>
<text class="m a" data-t="1.8" x="389" y="460" text-anchor="middle" style="font-size:20px">THIMBLE LINES SIT HIGHER THAN THE INDEX LINE</text>''',
      body="கோணத்தில் பார்த்தால் வேறு line ஒத்துப்போவது போல் தெரியும்.", body_t=2.2),
 dict(s=11.2, e=17.0, tag="CHECK  /  03", title="6 + 25 × 0.01", tsize=80, sub="= 6.25 mm", ssize=50,
      svg=fig("METRIC 0.01 mm MICROMETER", "EXAMPLE VALUES", orange=True) + code(40, 70, [
          [("SLEEVE        6.00", "#E6F0F7")],
          [("THIMBLE  25 × 0.01 = 0.25", "#E6F0F7")],
          [("STRAIGHT  → 6.25", GRN)],
          [("ANGLED    → 6.24  (1 LINE OFF)", RED)]], t0=0.2, dt=0.45, size=30, lh=60, w=698)
          + '<text class="m a" data-t="2.0" x="389" y="420" text-anchor="middle" style="font-size:20px">0.5 mm LINE NOT SHOWING · SEE REEL 15</text>',
      body="ஒரு line தவறினால் 0.01 mm தவறு.", body_t=2.2),
 dict(s=17.0, e=22.8, tag="INTERVIEW  /  04", title="Same rule: caliper", tsize=76, sub="Vernier, dial, height gauge", ssize=46,
      svg=fig("READ FROM DIRECTLY IN FRONT", "MITUTOYO", orange=True) + f'''
{checkrow(120, 1, "Micrometer: eye on index line", "Thimble line-ஐ நேராகப் பாருங்கள்", 0.2)}
{checkrow(250, 2, "Vernier caliper: look straight", "JIS: step height ≤ 0.3 mm", 0.7)}
{checkrow(380, 3, "Dial / height gauge: from above", "Mitutoyo E12024", 1.2)}''',
      body="Interview-ல்: parallax error-ஐத் தவிர்க்க நேராகப் படியுங்கள்.", body_t=2.0),
 dict(s=22.8, e=28.2, tag="REMEMBER  /  05", title="6.25, not 6.24", tsize=80, sub="Eye straight, then read", ssize=50,
      svg=fig("HOW TO READ") + chip(40, 66, 214, "EYE STRAIGHT", 0.1, GRN, GRN) + chip(282, 66, 214, "INDEX LINE", 0.2, OR, OR)
          + chip(524, 66, 214, "THEN READ", 0.3, GRN, GRN) + '''
<text class="w a" data-t="0.6" x="40" y="230" style="font-size:30px">"Index line-க்கு நேராகக் கண் வைத்து</text>
<text class="w a" data-t="0.6" x="40" y="276" style="font-size:30px"> படித்தால் 6.25; கோணத்தில் 6.24."</text>
<text class="m a" data-t="1.0" x="40" y="450" style="font-size:22px">MITUTOYO E11003 · SCHEMATIC · EXAGGERATED</text>''',
      cta=True, cta_t=1.6, cta_icon="send", cta_text=SEND),
])

REELS = [R63, R64]
