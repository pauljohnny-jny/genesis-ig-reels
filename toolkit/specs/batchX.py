from gen import *

SEND = "நண்பருக்கு அனுப்புங்கள்."


def box(x, y, w, h, stroke=LINE, sw=2, fill="#123A57", rx=12):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"/>'


def chip(x, y, w, lab, t, col="#fff", stroke=LINE):
    return (f'<g class="a" data-t="{t:.2f}">{box(x, y, w, 64, stroke, 3 if stroke != LINE else 2)}'
            f'<text x="{x + w/2:.0f}" y="{y + 43}" text-anchor="middle" style="font:700 24px Inter" fill="{col}">{esc(lab)}</text></g>')


# =====================================================================================================
# REEL 62: Metal removal rate in milling – Q = ap × ae × vf ÷ 1000 (cm³/min); forgetting ÷ 1000 gives mm³/min.
# Target ~28 s. CTA: SEND. Hook format: (3) wrong vs right. Options considered:
#   "Q = 20 000 cm³/min?" (wrong vs right; chosen: the wrong number first, a cutter already cutting the slot at frame 1,
#       corrected to 20 cm³/min inside the hook (~2.4 s) and in scene 2, echoed in scene 5)
#   "2 × 20 × 500 = ? 3-2-1" (countdown quiz – rejected: Reel 61 the day before is the countdown)
#   "Which cut removes more metal?" (interview question – kept as the scene 3 check)
# Source (verified 6 Dec 2026, Sandvik Coromant "Milling formulas and definitions",
#   sandvik.coromant.com/en-us/knowledge/machining-formulas-definitions/milling-formulas-definitions, read through the
#   Composio workbench; the formula is an image, metalremovalratecm_jpg.webp, viewed directly):
#     "Metal removal rate, Q (cm3/min)": Q = ap × ae × vf / 1000.
#     Symbol table: ae radial depth of cut (mm); ap axial depth of cut (mm); vf table feed (mm/min); Q metal removal rate (cm3/min).
#   Arithmetic: 1 cm³ = 1000 mm³. 2 × 20 × 500 = 20 000 mm³/min = 20 cm³/min. 4 × 10 × 500 = 20 000 → 20 cm³/min.
#   2 × 20 × 1000 = 40 000 → 40 cm³/min. Values are examples, not cutting-data recommendations. Drawings schematic.
H62 = dict(hook="Q = 20 000 cm³/min?", hsize=70, hook2="தவறு – ÷ 1000 விடுபட்டது", h2size=48, s=0, e=4.2, flash_t=1.2, svg=f'''
<text class="fig" x="24" y="44">MILLING · ap 2 mm DEEP CUT</text><text class="fig" x="754" y="44" text-anchor="end" style="fill:{OR}">SCHEMATIC</text>
<rect x="60" y="130" width="658" height="200" fill="#4D7DA3" stroke="{LINE}" stroke-width="2"/>
<rect class="grow" data-t="0" data-d="3.6" data-w="560" x="100" y="130" width="0" height="80" fill="#0F2D44" stroke="{OR}" stroke-width="2"/>
<g class="move" data-t="0" data-d="3.6" data-dx="560"><rect x="60" y="80" width="80" height="140" rx="8" fill="#C9D6E0" stroke="#fff" stroke-width="2"/>
<path d="M70 100h60M70 130h60M70 160h60M70 190h60" stroke="#7E95A8" stroke-width="4"/></g>
<text x="389" y="372" text-anchor="middle" style="font:700 28px Inter" fill="#fff">ap 2 mm · ae 20 mm · vf 500 mm/min</text>
<g class="a shake" data-t="0.6"><text x="389" y="470" text-anchor="middle" style="font:800 64px Inter" fill="{RED}">20 000 cm³/min</text>
<line x1="150" y1="452" x2="628" y2="452" stroke="{RED}" stroke-width="6"/></g>{cross(690, 450, 1.2)}
<g class="a" data-t="2.2"><text x="389" y="580" text-anchor="middle" style="font:800 64px Inter" fill="{GRN}">= 20 cm³/min</text></g>{tick(690, 560, 2.4)}
<text class="a" data-t="2.8" x="389" y="660" text-anchor="middle" style="font:600 28px Inter" fill="#9FC3DD">2 × 20 × 500 ÷ 1000 (SANDVIK)</text>''')

R62 = dict(id="62", slug="Metal_Removal_Rate_Q", scenes=[
 H62,
 dict(s=4.2, e=11.2, tag="ANSWER  /  02", title="Q = 20 cm³/min", tsize=80, sub="Q = ap × ae × vf ÷ 1000", ssize=50,
      svg=fig("METAL REMOVAL RATE Q", "SANDVIK COROMANT", orange=True) + code(40, 70, [
          [("Q  = ap × ae × vf ÷ 1000", OR)],
          [("ap = 2 mm   (axial)", "#E6F0F7")],
          [("ae = 20 mm  (radial)", "#E6F0F7")],
          [("vf = 500 mm/min", "#E6F0F7")],
          [("2 × 20 × 500 = 20 000 mm³", "#E6F0F7")],
          [("÷ 1000 → 20 cm³/min", GRN)]], t0=0.2, dt=0.45, size=30, lh=54, w=698),
      body="1 cm³ = 1000 mm³; அதனால் ÷ 1000.", body_t=3.0),
 dict(s=11.2, e=17.0, tag="CHECK  /  03", title="Which cut: more Q?", tsize=76, sub="ap, ae, vf – multiply", ssize=50,
      svg=fig("SAME FORMULA · EXAMPLE VALUES", "cm³/min", orange=True) + f'''
<g class="a" data-t="0.2">{box(40, 70, 698, 110, LINE, 2)}<text x="66" y="118" style="font:700 28px Inter" fill="#fff">A · ap 4 · ae 10 · vf 500</text>
<text x="66" y="160" class="mo" style="font-size:28px;fill:{OR}">4 × 10 × 500 ÷ 1000 = 20</text></g>
<g class="a" data-t="0.9">{box(40, 210, 698, 110, GRN, 3)}<text x="66" y="258" style="font:700 28px Inter" fill="#fff">B · ap 2 · ae 20 · vf 1000</text>
<text x="66" y="300" class="mo" style="font-size:28px;fill:{GRN}">2 × 20 × 1000 ÷ 1000 = 40</text></g>{tick(690, 265, 1.4)}
<text class="a" data-t="1.6" x="389" y="380" text-anchor="middle" style="font:700 30px Inter" fill="#fff">vf × 2 → Q × 2</text>
<text class="m a" data-t="1.9" x="389" y="440" text-anchor="middle" style="font-size:20px">EXAMPLE VALUES · NOT CUTTING-DATA ADVICE</text>''',
      body="B-ல் vf இரண்டு மடங்கு → Q இரண்டு மடங்கு.", body_t=2.0),
 dict(s=17.0, e=22.8, tag="INTERVIEW  /  04", title="Units first", tsize=80, sub="mm × mm × mm/min", ssize=50,
      svg=fig("SAY THE UNITS", "SANDVIK FORMULA", orange=True) + code(40, 70, [
          [("ap, ae      ", "#E6F0F7"), ("mm", OR)],
          [("vf          ", "#E6F0F7"), ("mm/min", OR)],
          [("ap×ae×vf    ", "#E6F0F7"), ("mm³/min", OR)],
          [("÷ 1000 = Q  ", "#E6F0F7"), ("cm³/min", GRN)]], t0=0.2, dt=0.4, size=30, lh=56, w=698)
          + '<text class="m a" data-t="1.8" x="389" y="390" text-anchor="middle" style="font-size:22px">ap AXIAL · ae RADIAL (WIDTH OF CUT)</text>'
          + '<text class="m a" data-t="2.0" x="389" y="440" text-anchor="middle" style="font-size:20px">SANDVIK COROMANT · MILLING FORMULAS</text>',
      body="Units சொல்லி, கணக்கைக் காட்டிப் பதில் சொல்லுங்கள்.", body_t=2.2),
 dict(s=22.8, e=28.2, tag="REMEMBER  /  05", title="20, 20 000 அல்ல", tsize=80, sub="÷ 1000 → cm³/min", ssize=50,
      svg=fig("HOW TO ANSWER") + chip(40, 66, 214, "ap × ae", 0.1, OR, OR) + chip(282, 66, 214, "× vf", 0.2, OR, OR)
          + chip(524, 66, 214, "÷ 1000", 0.3, GRN, GRN) + '''
<text class="w a" data-t="0.6" x="40" y="230" style="font-size:30px">"2 × 20 × 500 = 20 000 mm³/min;</text>
<text class="w a" data-t="0.6" x="40" y="276" style="font-size:30px"> ÷ 1000 → Q = 20 cm³/min."</text>
<text class="m a" data-t="1.0" x="40" y="450" style="font-size:22px">SANDVIK COROMANT · SCHEMATIC</text>''',
      cta=True, cta_t=1.6, cta_icon="send", cta_text=SEND),
])

REELS = [R62]
