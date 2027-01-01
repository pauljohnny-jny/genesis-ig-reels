from gen import *


def box(x, y, w, h, stroke=LINE, sw=2, fill="#123A57", rx=12):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"/>'


def chip(x, y, w, lab, t, col="#fff", stroke=LINE):
    return (f'<g class="a" data-t="{t:.2f}">{box(x, y, w, 64, stroke, 3 if stroke != LINE else 2)}'
            f'<text x="{x + w/2:.0f}" y="{y + 43}" text-anchor="middle" style="font:700 24px Inter" fill="{col}">{esc(lab)}</text></g>')


# =====================================================================================================
# REEL 67: Height gauge – lower the slider slowly until the scriber just lightly touches; excessive downward force can
# lift the base off the surface plate (measurement error). Target 28.2 s. CTA: SAVE. Hook format: (4) verbatim interview
# question. Options considered:
#   "Why lower it slowly?" (interview question; chosen: the slider already coming down at frame 1 and the base
#       tipping up, EXAGGERATED FOR VISIBILITY; answered in scene 2 at 4.2 s; echoed in scene 5)
#   "Push harder = better contact?" (wrong vs right – rejected: Reel 68 the next slot is wrong vs right)
#   "h 150 vs 100: error × ?" (countdown quiz – rejected: Reel 65 two slots before is the countdown; kept as the
#       scene 3 check: h 150 mm → 1.5 × the error at h 100 mm)
# Source (verified 9 Dec 2026; PDF downloaded through the Composio workbench and text-extracted):
#   Mitutoyo "Quick Guide to Measurement" E11003 (mitutoyo.com/webfoo/wp-content/uploads/E11003-Quick-Guide.pdf),
#     printed p.26 (PDF p.28), General Notes on Use of Height Gages, 3 "Lifting of the base from the reference surface":
#       "After the slider contacts the workpiece, the base may lift from the surface plate if excessive downwards force
#        is used on the slider (measuring force is applied). This results in measurement error. For accurate setting,
#        move the slider slowly downwards until the scriber is just felt to lightly touch the workpiece. Always make
#        certain that the surface plate and height gage base reference surface are free of dust or burrs."
#     printed p.26, Notes on Using the Height Gage: 2 "securely lock the slider in position using the clamping
#       arrangements provided. It is advisable to confirm the setting after clamping because the act of clamping on
#       some height gages can alter the setting slightly." 5 "Because of parallax errors, always look at the scale
#       from the front when taking readings."
#     printed p.25 (PDF p.27), 1 potential causes of error include "Excessive measuring force"; 2 scriber installation:
#       "Install the scriber ... so that it does not protrude too far forward"; example "When h is 150 mm, the error is
#       1.5 times larger than when h is 100 mm."
#   No error value for base lift is claimed. Drawings schematic; base lift exaggerated for visibility.
H67 = dict(hook="Why lower it slowly?", hsize=74, hook2="Height gauge · interview கேள்வி", h2size=38, s=0, e=4.2, svg=f'''
<text class="fig" x="24" y="44">HEIGHT GAUGE</text><text class="fig" x="754" y="44" text-anchor="end" style="fill:{OR}">EXAGGERATED FOR VISIBILITY</text>
<rect x="30" y="640" width="718" height="40" fill="#2E5878" stroke="{LINE}" stroke-width="2"/>
<text x="389" y="668" text-anchor="middle" style="font:700 22px Plex" fill="{LAB}">SURFACE PLATE</text>
<rect x="440" y="420" width="200" height="220" rx="6" fill="{STEEL}" stroke="{LINE}" stroke-width="2"/>
<text x="540" y="540" text-anchor="middle" style="font:700 22px Plex" fill="{LAB}">PART</text>
<g class="move" data-t="1.5" data-d="0.8" data-dy="-18">
<rect x="100" y="600" width="200" height="40" rx="4" fill="#9FB6C8" stroke="{LINE}" stroke-width="2"/>
<rect x="170" y="110" width="34" height="490" fill="#C9D6E0" stroke="{LINE}" stroke-width="2"/></g>
<g class="move" data-t="0" data-d="1.4" data-dy="114">
<rect x="156" y="262" width="62" height="70" rx="6" fill="#6C93B4" stroke="{LINE}" stroke-width="2"/>
<rect x="218" y="288" width="270" height="18" fill="{OR}"/></g>
<g class="a" data-t="2.0"><path d="M90 604v36M310 604v36" stroke="{RED}" stroke-width="4"/>
<text x="320" y="628" style="font:700 24px Inter" fill="{RED}">GAP</text></g>
<g class="move" data-t="0" data-d="1.4" data-dy="114"><path d="M187 150v100" stroke="{RED}" stroke-width="6" marker-end="url(#ar)"/></g>
<text class="a" data-t="0.6" x="230" y="330" style="font:700 26px Inter" fill="{RED}">PUSH HARD</text>
<g class="a shake" data-t="2.2"><text x="40" y="740" style="font:800 40px Inter" fill="{RED}">BASE LIFTS → ERROR</text></g>{cross(700, 726, 2.4)}''')

R67 = dict(id="67", slug="Height_Gauge_Lower_Slider_Slowly", scenes=[
 H67,
 dict(s=4.2, e=11.2, tag="ANSWER  /  02", title="Force lifts the base", tsize=78, sub="Just touch, lightly", ssize=50,
      svg=fig("MITUTOYO E11003 p.26 · NOTE 3", "SCHEMATIC", orange=True) + f'''
<g class="a" data-t="0.2"><text x="40" y="100" style="font:700 26px Inter" fill="{RED}">EXCESSIVE FORCE</text>
<rect x="40" y="330" width="320" height="20" fill="#2E5878"/>
<g transform="rotate(-6 40 330)"><rect x="40" y="300" width="130" height="30" fill="#9FB6C8" stroke="{LINE}" stroke-width="2"/>
<rect x="86" y="130" width="22" height="170" fill="#C9D6E0"/><rect x="108" y="180" width="170" height="14" fill="{OR}"/></g>
<rect x="230" y="200" width="110" height="130" fill="{STEEL}" stroke="{LINE}" stroke-width="2"/>{cross(330, 110, 0.5)}</g>
<g class="a" data-t="1.0"><text x="420" y="100" style="font:700 26px Inter" fill="{GRN}">SLOW · LIGHT TOUCH</text>
<rect x="420" y="330" width="320" height="20" fill="#2E5878"/>
<rect x="420" y="300" width="130" height="30" fill="#9FB6C8" stroke="{LINE}" stroke-width="2"/>
<rect x="466" y="130" width="22" height="170" fill="#C9D6E0"/><rect x="488" y="186" width="122" height="14" fill="{OR}"/>
<rect x="610" y="200" width="110" height="130" fill="{STEEL}" stroke="{LINE}" stroke-width="2"/>{tick(710, 110, 1.3)}</g>
<text class="m a" data-t="1.6" x="389" y="410" text-anchor="middle" style="font-size:20px">BASE LIFTS FROM THE PLATE → MEASUREMENT ERROR</text>
<text class="m a" data-t="1.8" x="389" y="450" text-anchor="middle" style="font-size:20px">TILT EXAGGERATED FOR VISIBILITY</text>''',
      body="Scriber லேசாகத் தொடும் வரை slider-ஐ மெதுவாக இறக்குங்கள்.", body_t=2.2),
 dict(s=11.2, e=17.0, tag="CHECK  /  03", title="Before you read", tsize=80, sub="Mitutoyo height gauge notes", ssize=46,
      svg=fig("MITUTOYO E11003 pp.25–26", "CHECKS", orange=True) + f'''
{checkrow(100, 1, "Plate and base: no dust, burr", "Surface plate, base-ஐத் துடையுங்கள்", 0.2)}
{checkrow(205, 2, "Clamp, then re-check", "Clamp செய்த பின் setting மாறலாம்", 0.6)}
{checkrow(310, 3, "Read from the front", "Parallax error தவிர்க்க", 1.0)}
{checkrow(415, 4, "Scriber not too far out", "h 150 → error 1.5 × (h 100)", 1.4)}''',
      body="Scriber அதிகம் நீட்டினால் error கூடும் (Mitutoyo).", body_t=2.2),
 dict(s=17.0, e=22.8, tag="INTERVIEW  /  04", title="Say it in one line", tsize=78, sub="Force, base, error", ssize=50,
      svg=fig("INTERVIEW ANSWER", "E11003 p.26", orange=True) + code(40, 70, [
          [("EXCESSIVE DOWN FORCE ", "#E6F0F7"), ("→ BASE LIFTS", RED)],
          [("BASE LIFTS           ", "#E6F0F7"), ("→ READING ERROR", RED)],
          [("SLOW + LIGHT TOUCH   ", "#E6F0F7"), ("→ ACCURATE SET", GRN)]], t0=0.2, dt=0.5, size=28, lh=64, w=698)
          + '<text class="m a" data-t="1.8" x="389" y="330" text-anchor="middle" style="font-size:20px">HEIGHT GAUGE DOES NOT FOLLOW ABBE\'S PRINCIPLE</text>'
          + '<text class="m a" data-t="2.0" x="389" y="370" text-anchor="middle" style="font-size:20px">MEASURING FORCE IS ONE ERROR SOURCE (MITUTOYO)</text>',
      body="Interview-ல்: \"Slider-ஐ மெதுவாக இறக்கி, லேசாகத் தொடுவேன்.\"", body_t=2.4),
 dict(s=22.8, e=28.2, tag="REMEMBER  /  05", title="Slow, light, then read", tsize=72, sub="Base stays on the plate", ssize=48,
      svg=fig("HOW TO SET A HEIGHT GAUGE") + chip(40, 66, 214, "SLOW DOWN", 0.1, GRN, GRN) + chip(282, 66, 214, "LIGHT TOUCH", 0.2, OR, OR)
          + chip(524, 66, 214, "CLAMP + CHECK", 0.3, GRN, GRN) + '''
<text class="w a" data-t="0.6" x="40" y="230" style="font-size:30px">"அதிக force கொடுத்தால் base</text>
<text class="w a" data-t="0.6" x="40" y="276" style="font-size:30px"> plate-ல் இருந்து தூக்கும்;</text>
<text class="w a" data-t="0.6" x="40" y="322" style="font-size:30px"> அதனால் மெதுவாக, லேசாக."</text>
<text class="m a" data-t="1.0" x="40" y="450" style="font-size:22px">MITUTOYO E11003 · SCHEMATIC · EXAGGERATED</text>''',
      cta=True, cta_t=1.6),
])


# =====================================================================================================
# REEL 68: Micrometer storage – never store it clamped shut; leave the measuring faces slightly open, out of sunlight,
# low humidity, little dust, in a case off the floor. Target 28.2 s. CTA: SAVE. Hook format: (3) wrong vs right.
# Options considered:
#   "Stored clamped shut?" (wrong vs right; chosen: a micrometer closed with the spindle clamp locked at frame 1 (red),
#       then opened to a small gap (green) inside the hook; echoed in scene 5)
#   "How far open: 0.1–1 mm? 3-2-1" (countdown quiz – rejected: Reel 65 is the countdown three slots before)
#   "How do you store your micrometer?" (interview question – rejected: Reel 67 the slot before is the interview)
# Sources (verified 9 Dec 2026; PDFs downloaded through the Composio workbench and text-extracted):
#   Mitutoyo "Quick Guide to Measurement" E11003, printed p.10 (PDF p.12), General Notes on Using the Micrometer,
#     10 "Notes on storage": "Avoid storing the micrometer in direct sunlight." "Store the micrometer in a ventilated
#     place with low humidity." "Store the micrometer in a place with little dust." "Store the micrometer in a case or
#     other container, which should not be kept on the floor." "Store with the measuring faces open about 0.1 to 1 mm."
#     "Do not store the micrometer in a clamped state." 9: "After using the Micrometer for a long period of time or when
#     there is no protective oil film visible, lightly apply anti-corrosion oil by wiping it with a cloth soaked with
#     the oil." 5: wipe dust, chips, stains and fingerprints with a dry cloth (daily maintenance).
#   Mitutoyo E12024 "Check Points for Measuring Instruments", p.7 Outside Micrometers, After Use 2: "Release the
#     spindle clamp, separate the measuring faces by approximately 0.2 to 2 mm, and then store the instrument." 3: "Store
#     the instrument in a room free of excessive heat and moisture, also dust and oil mist."
#   The two Mitutoyo documents give different gaps (about 0.1–1 mm and about 0.2–2 mm); the reel shows both and says to
#   follow the model's manual. No universal gap is claimed. Drawings schematic; gap exaggerated for visibility.
MY = 300


def mic(y=MY, gap_close=True):
    return f'''<path d="M150 {y - 36}V{y + 150}H560V{y + 40}" fill="none" stroke="#C9D6E0" stroke-width="26" stroke-linejoin="round"/>
<rect x="196" y="{y - 22}" width="54" height="44" fill="#E6F0F7"/>
<g class="move" data-t="2.0" data-d="0.8" data-dx="40"><rect x="250" y="{y - 18}" width="310" height="36" fill="#E6F0F7"/>
<rect x="560" y="{y - 32}" width="70" height="64" fill="#9FB6C8"/><rect x="630" y="{y - 40}" width="66" height="80" rx="6" fill="#6C93B4" stroke="{LINE}" stroke-width="2"/>
<rect x="696" y="{y - 24}" width="40" height="48" rx="6" fill="{OR}"/></g>'''


H68 = dict(hook="Stored clamped shut?", hsize=72, hook2="தவறு – faces-ஐத் திறந்து வையுங்கள்", h2size=36, s=0, e=4.2, flash_t=0.8, svg=f'''
<text class="fig" x="24" y="44">OUTSIDE MICROMETER · STORAGE</text><text class="fig" x="754" y="44" text-anchor="end" style="fill:{OR}">GAP EXAGGERATED</text>
{mic()}
<g class="until" data-end="2.0"><rect x="470" y="{MY - 80}" width="60" height="30" rx="6" fill="{RED}"/>
<text x="500" y="{MY - 92}" text-anchor="middle" style="font:700 22px Inter" fill="{RED}">CLAMP LOCKED</text></g>
<g class="a shake" data-t="0.4"><text x="40" y="560" style="font:800 46px Inter" fill="{RED}">FACES SHUT + CLAMPED</text></g>{cross(700, 544, 0.6)}
<g class="a" data-t="2.4"><text x="40" y="660" style="font:800 46px Inter" fill="{GRN}">OPEN ≈ 0.1–1 mm</text></g>{tick(700, 644, 2.6)}
<text class="a" data-t="2.9" x="40" y="720" style="font:600 26px Inter" fill="#9FC3DD">CLAMP RELEASED · MITUTOYO E11003</text>''')

R68 = dict(id="68", slug="Micrometer_Storage_Faces_Open", scenes=[
 H68,
 dict(s=4.2, e=11.2, tag="ANSWER  /  02", title="Faces open, unclamped", tsize=62, sub="Follow your model's manual", ssize=46,
      svg=fig("MITUTOYO · AFTER USE / STORAGE", "SCHEMATIC", orange=True) + code(40, 70, [
          [("E11003 p.10   ", "#E6F0F7"), ("OPEN ≈ 0.1–1 mm", GRN)],
          [("E12024 p.7    ", "#E6F0F7"), ("OPEN ≈ 0.2–2 mm", GRN)],
          [("BOTH          ", "#E6F0F7"), ("NOT CLAMPED", OR)]], t0=0.2, dt=0.5, size=30, lh=64, w=698)
          + '<text class="m a" data-t="1.8" x="389" y="330" text-anchor="middle" style="font-size:20px">RELEASE THE SPINDLE CLAMP BEFORE STORAGE</text>'
          + '<text class="m a" data-t="2.0" x="389" y="370" text-anchor="middle" style="font-size:20px">GAP VALUES DIFFER BY DOCUMENT · CHECK YOUR MANUAL</text>',
      body="Spindle clamp-ஐ விடுவித்து, faces-ஐச் சிறிது திறந்து வையுங்கள்.", body_t=2.4),
 dict(s=11.2, e=17.0, tag="CHECK  /  03", title="Where to store it", tsize=80, sub="Mitutoyo E11003 p.10", ssize=48,
      svg=fig("NOTES ON STORAGE", "ITEM 10", orange=True) + f'''
{checkrow(100, 1, "No direct sunlight", "நேரடி வெயில் படக்கூடாது", 0.2)}
{checkrow(205, 2, "Ventilated, low humidity", "ஈரப்பதம் குறைந்த இடம்", 0.6)}
{checkrow(310, 3, "Little dust", "தூசி குறைந்த இடம்", 1.0)}
{checkrow(415, 4, "In a case, not on the floor", "Case-ல் வையுங்கள்; தரையில் அல்ல", 1.4)}''',
      body="Case-ஐ machine அருகே தரையில் வைக்க வேண்டாம்.", body_t=2.2),
 dict(s=17.0, e=22.8, tag="INTERVIEW  /  04", title="Before it goes back", tsize=76, sub="Clean, oil if needed", ssize=50,
      svg=fig("AFTER USE", "MITUTOYO E11003 p.10", orange=True) + f'''
{checkrow(110, 1, "Wipe dust, chips, prints", "Dry cloth-ஆல் துடையுங்கள்", 0.2)}
{checkrow(240, 2, "Oil film gone? light oil", "Anti-corrosion oil, லேசாக", 0.7)}
{checkrow(370, 3, "Release the clamp, open", "Faces-ஐச் சிறிது திறந்து வையுங்கள்", 1.2)}''',
      body="Interview-ல்: \"Clamp செய்து மூடி வைக்க மாட்டேன்.\"", body_t=2.2),
 dict(s=22.8, e=28.2, tag="REMEMBER  /  05", title="Open, not clamped", tsize=80, sub="Case, dry, no sun", ssize=50,
      svg=fig("HOW TO STORE A MICROMETER") + chip(40, 66, 214, "CLEAN", 0.1, GRN, GRN) + chip(282, 66, 214, "FACES OPEN", 0.2, OR, OR)
          + chip(524, 66, 214, "IN A CASE", 0.3, GRN, GRN) + '''
<text class="w a" data-t="0.6" x="40" y="230" style="font-size:30px">"Clamp செய்து மூடி வைப்பது தவறு;</text>
<text class="w a" data-t="0.6" x="40" y="276" style="font-size:30px"> faces-ஐச் சிறிது திறந்து,</text>
<text class="w a" data-t="0.6" x="40" y="322" style="font-size:30px"> case-ல் வையுங்கள்."</text>
<text class="m a" data-t="1.0" x="40" y="450" style="font-size:22px">MITUTOYO E11003 · E12024 · SCHEMATIC</text>''',
      cta=True, cta_t=1.6),
])

REELS = [R67, R68]
