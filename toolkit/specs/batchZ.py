from gen import *

SEND = "நண்பருக்கு அனுப்புங்கள்."


def box(x, y, w, h, stroke=LINE, sw=2, fill="#123A57", rx=12):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"/>'


def chip(x, y, w, lab, t, col="#fff", stroke=LINE):
    return (f'<g class="a" data-t="{t:.2f}">{box(x, y, w, 64, stroke, 3 if stroke != LINE else 2)}'
            f'<text x="{x + w/2:.0f}" y="{y + 43}" text-anchor="middle" style="font:700 24px Inter" fill="{col}">{esc(lab)}</text></g>')


# =====================================================================================================
# Rev 2 (reviewer GENESIS-20261208-REVIEW-65-7463ffd2, changes required): E12024 p.7 Before Use item 3 asterisk:
#   "Only for 0-25mm range micrometers." The face-to-face 1.5–2 turn zero check is now labelled 0–25 mm (ratchet stop)
#   in scene 3 and the caption; larger ranges use a setting standard (Reel 55), faces are not closed. Hook option B no
#   longer gives numeric turns for measuring a part ("CONSTANT FORCE"); follow the exact model's manual. Verified again
#   9 Dec 2026 from the E12024 and E11003 PDFs (text-extracted through the Composio workbench).
# REEL 65: Micrometer constant-force device – close the spindle with the ratchet / friction thimble, not with hand force
# on the thimble. Target 28.2 s. CTA: SAVE. Hook format: (2) countdown quiz. Options considered:
#   "Thimble or ratchet?" (countdown quiz; chosen: the spindle already closing on the part at frame 1, 3-2-1 ring with
#       the two options, answered in scene 2 at 4.2 s; echoed in scene 5)
#   "Tight by hand = right size?" (wrong vs right – rejected: Reel 66 the next slot is wrong vs right)
#   "How many ratchet turns?" (interview question – rejected: Reel 63 used the interview question two slots before;
#       kept as the scene 3 check: 1.5 to 2 turns)
# Sources (verified 8 Dec 2026; PDFs downloaded through the Composio workbench and text-extracted):
#   Mitutoyo "Quick Guide to Measurement" E11003 (mitutoyo.com/webfoo/wp-content/uploads/E11003-Quick-Guide.pdf):
#     printed p.10 (PDF p.12), General Notes on Using the Micrometer, 6: "Use the constant-force device correctly so
#       that measurements are performed with the correct measuring force." 8: "Do not rotate the micrometer thimble
#       using excessive force."
#     printed p.7 (PDF p.9), "Measuring Force Limiting Device" table: Ratchet stop – audible yes, one-handed operation
#       unsuitable, "Audible clicking operation causes micro-shocks"; Friction thimble (F type) – audible no, one-handed
#       suitable, "Smooth operation without shock or sound"; Ratchet thimble – audible yes, one-handed suitable,
#       "Audible operation provides confirmation of constant measuring force".
#   Mitutoyo E12024 "Check Points for Measuring Instruments" (mitutoyo.com/Images/E12024_Check_Points_for_Measuring_
#     Instruments.pdf), outside micrometers, pp.6–7: clamp lint-free paper between anvil and spindle and draw it away;
#     "Slowly bring the measuring faces into contact and rotate the ratchet stop (1.5 to 2 turns) to apply constant
#     pressure 3 to 5 times for a zero-point check." "If constant pressure is applied roughly, the anvil side is pressed
#     excessively, which may have effect on measurement accuracy."
#   No error value for hand-tightening is claimed (none is given for a general micrometer). Drawings schematic.
MY = 330   # micrometer axis y in the hook panel


def mic(y=MY, t_close=0.0, d_close=3.0, part=True):
    """Side view, schematic: C-frame, anvil (left), part, spindle + sleeve + thimble + ratchet (right) moving left."""
    p = (f'<rect x="250" y="{y - 60}" width="120" height="120" rx="6" fill="#4D7DA3" stroke="{LINE}" stroke-width="2"/>'
         f'<text x="310" y="{y + 92}" text-anchor="middle" style="font:700 22px Plex" fill="{LAB}">PART</text>') if part else ""
    return f'''<path d="M150 {y - 36}V{y + 150}H560V{y + 40}" fill="none" stroke="#C9D6E0" stroke-width="26" stroke-linejoin="round"/>
<rect x="196" y="{y - 22}" width="54" height="44" fill="#E6F0F7"/>{p}
<g class="move" data-t="{t_close}" data-d="{d_close}" data-dx="-70"><rect x="440" y="{y - 18}" width="120" height="36" fill="#E6F0F7"/>
<rect x="560" y="{y - 32}" width="70" height="64" fill="#9FB6C8"/><rect x="630" y="{y - 40}" width="66" height="80" rx="6" fill="#6C93B4" stroke="{LINE}" stroke-width="2"/>
<rect x="696" y="{y - 24}" width="40" height="48" rx="6" fill="{OR}"/></g>'''


H65 = dict(hook="Thimble or ratchet?", hsize=82, hook2="3 வினாடியில் பதில்? (Mitutoyo)", h2size=42, s=0, e=4.2, svg=f'''
<text class="fig" x="24" y="44">OUTSIDE MICROMETER</text><text class="fig" x="754" y="44" text-anchor="end" style="fill:{OR}">SCHEMATIC</text>
<circle class="until" data-end="3.0" cx="110" cy="140" r="62" fill="none" stroke="#2E5878" stroke-width="12"/>
<circle class="draw" data-t="0" data-d="3.0" data-lin="1" data-hide="1" pathLength="1" cx="110" cy="140" r="62" fill="none" stroke="{OR}" stroke-width="12" transform="rotate(-90 110 140)"/>
<text class="count" data-t="0" data-n="3" x="110" y="164" text-anchor="middle" style="font:800 64px Inter" fill="#fff">3</text>
<text class="a" data-t="3.1" x="110" y="152" text-anchor="middle" style="font:800 30px Inter" fill="{OR}">TIME</text>
<text x="200" y="130" style="font:700 30px Inter" fill="#fff">HOW DO YOU CLOSE IT?</text>
{mic(MY + 60, 0.0, 3.0)}
<g style="font:700 34px Inter" fill="#fff">
<rect x="40" y="610" width="330" height="110" rx="18" fill="#123A57" stroke="{LINE}" stroke-width="3"/><text x="205" y="660" text-anchor="middle">A  THIMBLE</text>
<text x="205" y="700" text-anchor="middle" style="font:600 24px Inter" fill="#9FC3DD">TIGHT BY HAND</text>
<rect x="408" y="610" width="330" height="110" rx="18" fill="#123A57" stroke="{LINE}" stroke-width="3"/><text x="573" y="660" text-anchor="middle">B  RATCHET</text>
<text x="573" y="700" text-anchor="middle" style="font:600 24px Inter" fill="#9FC3DD">CONSTANT FORCE</text></g>''')

R65 = dict(id="65", slug="Micrometer_Ratchet_Constant_Force", scenes=[
 H65,
 dict(s=4.2, e=11.2, tag="ANSWER  /  02", title="B: the ratchet", tsize=80, sub="Constant-force device", ssize=48,
      svg=fig("SIDE VIEW · SCHEMATIC", "MITUTOYO E11003 p.10", orange=True)
          + f'<g transform="translate(0 -80)">{mic(260, 0.0, 0.01, part=False)}</g>'
          + '<rect x="250" y="150" width="120" height="60" rx="6" fill="#4D7DA3" stroke="#CFE3F2" stroke-width="2"/>'
          + f'<g class="a" data-t="0.3"><text x="736" y="120" text-anchor="end" style="font:700 24px Inter" fill="{OR}">RATCHET</text></g>'
          + f'<g class="a" data-t="0.7"><text x="606" y="120" text-anchor="end" style="font:600 22px Plex" fill="{LAB}">THIMBLE</text></g>'
          + code(40, 370, [[("6. USE THE CONSTANT-FORCE DEVICE", GRN)], [("8. NO EXCESSIVE FORCE ON THIMBLE", RED)]],
                 t0=1.0, dt=0.5, size=24, lh=44, w=698),
      body="Thimble-ஐக் கையால் இறுக்க வேண்டாம்; ratchet-ஐச் சுழற்றுங்கள்.", body_t=2.2),
 dict(s=11.2, e=17.0, tag="CHECK  /  03", title="0–25 mm zero check", tsize=70, sub="Ratchet stop: 1.5–2 turns", ssize=46,
      svg=fig("MITUTOYO E12024 p.7 · 0–25 mm ONLY", "RATCHET STOP", orange=True) + f'''
{checkrow(110, 1, "Faces clean (lint-free paper)", "Anvil, spindle faces-ஐத் துடையுங்கள்", 0.2)}
{checkrow(220, 2, "0–25 mm: close faces slowly", "மெதுவாகத் தொடச் செய்யுங்கள்", 0.6)}
{checkrow(330, 3, "Ratchet 1.5–2 turns, 3–5 times", "Zero-point check", 1.0)}
{checkrow(440, 4, "25 mm+: setting standard", "Faces-ஐ மூட வேண்டாம்; manual பாருங்கள்", 1.4)}''',
      body="Rough-ஆக அழுத்தினால் accuracy பாதிக்கலாம் (Mitutoyo).", body_t=2.2),
 dict(s=17.0, e=22.8, tag="INTERVIEW  /  04", title="3 types of device", tsize=76, sub="All give constant force", ssize=48,
      svg=fig("FORCE LIMITING DEVICE", "MITUTOYO E11003 p.7", orange=True) + code(40, 70, [
          [("RATCHET STOP     ", "#E6F0F7"), ("CLICKS · NOT 1-HAND", OR)],
          [("FRICTION THIMBLE ", "#E6F0F7"), ("SILENT · 1 HAND", GRN)],
          [("RATCHET THIMBLE  ", "#E6F0F7"), ("CLICKS · 1 HAND", GRN)]], t0=0.2, dt=0.5, size=28, lh=64, w=698)
          + '<text class="m a" data-t="1.8" x="389" y="330" text-anchor="middle" style="font-size:20px">RATCHET STOP: ONE-HANDED USE UNSUITABLE</text>'
          + '<text class="m a" data-t="2.0" x="389" y="370" text-anchor="middle" style="font-size:20px">CLICKING CAN CAUSE MICRO-SHOCKS (MITUTOYO)</text>'
          + '<text class="m a" data-t="2.2" x="389" y="430" text-anchor="middle" style="font-size:20px">USE THE DEVICE YOUR MICROMETER HAS</text>',
      body="Interview-ல்: \"Constant-force device-ஆல் மட்டும் மூடுவேன்.\"", body_t=2.4),
 dict(s=22.8, e=28.2, tag="REMEMBER  /  05", title="B: ratchet, not hand", tsize=74, sub="Same force every time", ssize=50,
      svg=fig("HOW TO CLOSE A MICROMETER") + chip(40, 66, 214, "CLOSE SLOWLY", 0.1, GRN, GRN) + chip(282, 66, 214, "RATCHET", 0.2, OR, OR)
          + chip(524, 66, 214, "THEN READ", 0.3, GRN, GRN) + '''
<text class="w a" data-t="0.6" x="40" y="230" style="font-size:30px">"Thimble-ஐ இறுக்க மாட்டேன்;</text>
<text class="w a" data-t="0.6" x="40" y="276" style="font-size:30px"> ratchet / friction thimble-ஆல்</text>
<text class="w a" data-t="0.6" x="40" y="322" style="font-size:30px"> constant force."</text>
<text class="m a" data-t="1.0" x="40" y="450" style="font-size:22px">MITUTOYO E11003 · E12024 · SCHEMATIC</text>''',
      cta=True, cta_t=1.6),
])


# =====================================================================================================
# REEL 66: Face milling – entering angle and chip thickness: with a 45° cutter, fz = 1.4 × hex (fz 0.14 for hex 0.10).
# Target 28.2 s. CTA: SEND. Hook format: (3) wrong vs right. Options considered:
#   "45° cutter: fz 0.10?" (wrong vs right; chosen: a 45° insert already cutting at frame 1, the wrong value first –
#       copying the 90° feed gives a thin chip ≈ 0.07 – then fz 0.14 → hex 0.10 inside the hook; echoed in scene 5)
#   "90° vs 45°: same fz? 3-2-1" (countdown quiz – rejected: Reel 65 the slot before is the countdown)
#   "Why can a 10° cutter feed so fast?" (interview question – kept as the scene 3 check, 5.8 factor)
# Source (verified 8 Dec 2026, Sandvik Coromant "Entering angle and chip thickness in milling",
#   sandvik.coromant.com/en-us/knowledge/milling/entering-angle-and-chip-thickness, read through the Composio workbench):
#     "When the entering angle decreases, the chip thickness, hex, decreases for a given feed rate, fz."
#     "With 90-degree cutters, the feed per tooth equals the maximum chip thickness (fz = hex). When decreasing the
#      entering angle, increase the feed per tooth to make sure you keep the same chip thickness."
#     "Example: If maximum hex = 0.1 mm and KAPR = 45° Recommended feed, fz = 1.4 x 0.1 = 0.14 mm/tooth"
#     Table (modification factor; fz for hex 0.10): 90° 1.0 → 0.10; 75° 1.0 → 0.10; 65° 1.1 → 0.11; 45° 1.4 → 0.14;
#       10° 5.8 → 0.58. "thinning the chip out by a factor of almost six times."
#     "A thin chip with an hex value that is too low is the most common cause of poor performance, resulting in low
#      productivity. This can negatively affect tool life and chip formation. A hex value that is too high will overload
#      the cutting edge, which can lead to breakage."
#     Chip thinning also comes from round inserts at small ap and from small radial engagement ae/De (not included here).
#   Arithmetic (ours, from the Sandvik factor): fz 0.10 on a 45° cutter → hex ≈ 0.10 ÷ 1.4 ≈ 0.07 mm.
#   Values are examples; the tool maker's recommended hex and cutting data govern. Drawings schematic.
def insert45(x, y, col=OR):
    return f'<path d="M{x} {y}l90 0l-90 90z" fill="{col}" stroke="#fff" stroke-width="2"/>'


H66 = dict(hook="45° cutter: fz 0.10?", hsize=80, hook2="தவறு – chip 0.07 தான்", h2size=52, s=0, e=4.2, flash_t=1.0, svg=f'''
<text class="fig" x="24" y="44">FACE MILL · KAPR 45° · SECTION</text><text class="fig" x="754" y="44" text-anchor="end" style="fill:{OR}">SCHEMATIC</text>
<rect x="40" y="250" width="698" height="150" fill="#4D7DA3" stroke="{LINE}" stroke-width="2"/>
<g class="move" data-t="0" data-d="3.6" data-dx="360"><path d="M120 170h120v80l-80 0z" fill="#C9D6E0" stroke="#fff" stroke-width="2"/>
<path d="M160 250l80 -80v80z" fill="{OR}" stroke="#fff" stroke-width="2"/></g>
<text x="389" y="140" text-anchor="middle" style="font:700 30px Inter" fill="#fff">SAME fz AS A 90° CUTTER?</text>
<g class="a shake" data-t="0.6"><text x="40" y="500" style="font:800 46px Inter" fill="{RED}">fz 0.10 → hex ≈ 0.07</text></g>{cross(690, 484, 0.8)}
<text class="a" data-t="1.4" x="40" y="550" style="font:600 26px Inter" fill="#9FC3DD">CHIP TOO THIN · 0.10 ÷ 1.4</text>
<g class="a" data-t="2.2"><text x="40" y="640" style="font:800 46px Inter" fill="{GRN}">fz 0.14 → hex 0.10</text></g>{tick(690, 624, 2.4)}
<text class="a" data-t="2.8" x="40" y="700" style="font:600 26px Inter" fill="#9FC3DD">1.4 × 0.10 = 0.14 mm/tooth (SANDVIK)</text>''')

R66 = dict(id="66", slug="Face_Mill_45_Chip_Thinning_Feed", scenes=[
 H66,
 dict(s=4.2, e=11.2, tag="ANSWER  /  02", title="45°: fz = 1.4 × hex", tsize=74, sub="Smaller angle, thinner chip", ssize=46,
      svg=fig("CHIP SECTION · EXAMPLE VALUES", "SANDVIK COROMANT", orange=True) + f'''
<g class="a" data-t="0.2"><text x="40" y="96" style="font:700 26px Inter" fill="#fff">KAPR 90°</text>
<rect x="40" y="130" width="200" height="100" fill="{STEEL}" stroke="{LINE}" stroke-width="2"/>
<path d="M240 130v100" stroke="{OR}" stroke-width="6"/><text x="140" y="270" text-anchor="middle" style="font:700 24px Inter" fill="{GRN}">hex = fz</text></g>
<g class="a" data-t="0.9"><text x="420" y="96" style="font:700 26px Inter" fill="#fff">KAPR 45°</text>
<path d="M420 230L520 130H660L560 230Z" fill="{STEEL}" stroke="{LINE}" stroke-width="2"/>
<path d="M560 230L660 130" stroke="{OR}" stroke-width="6"/><text x="540" y="270" text-anchor="middle" style="font:700 24px Inter" fill="{OR}">hex &lt; fz</text></g>'''
          + code(40, 310, [[("hex 0.10 → fz = 1.4 × 0.10", "#E6F0F7")], [("         = 0.14 mm/tooth", GRN)]],
                 t0=1.5, dt=0.5, size=28, lh=50, w=698)
          + '<text class="m a" data-t="2.0" x="389" y="490" text-anchor="middle" style="font-size:20px">CHIP SPREAD ON A LONGER EDGE · SCHEMATIC</text>',
      body="Entering angle குறைந்தால் chip மெலியும்; fz-ஐக் கூட்டுங்கள்.", body_t=2.4),
 dict(s=11.2, e=17.0, tag="CHECK  /  03", title="Sandvik factor table", tsize=76, sub="For hex 0.10 mm", ssize=50,
      svg=fig("KAPR · FACTOR · fz (mm/tooth)", "SANDVIK COROMANT", orange=True) + code(40, 64, [
          [("90°   × 1.0   → 0.10", "#E6F0F7")],
          [("75°   × 1.0   → 0.10", "#E6F0F7")],
          [("65°   × 1.1   → 0.11", "#E6F0F7")],
          [("45°   × 1.4   → 0.14", GRN)],
          [("10°   × 5.8   → 0.58", OR)]], t0=0.2, dt=0.35, size=30, lh=62, w=698)
          + '<text class="m a" data-t="2.0" x="389" y="430" text-anchor="middle" style="font-size:20px">10° HIGH-FEED CUTTER: CHIP ALMOST 6× THINNER</text>',
      body="10° high-feed cutter-ல் fz ஏறக்குறைய 6 மடங்கு.", body_t=2.2),
 dict(s=17.0, e=22.8, tag="INTERVIEW  /  04", title="Why hex matters", tsize=80, sub="Too thin, too thick", ssize=50,
      svg=fig("MAXIMUM CHIP THICKNESS hex", "SANDVIK COROMANT", orange=True) + f'''
{checkrow(120, 1, "hex too low: thin chip", "Productivity குறையும்; tool life பாதிக்கலாம்", 0.2)}
{checkrow(250, 2, "hex too high: edge overload", "Insert உடையலாம் (breakage)", 0.7)}
{checkrow(380, 3, "Match hex to the cutter", "Maker-ன் cutting data-வைப் பாருங்கள்", 1.2)}''',
      body="Interview-ல்: \"45° cutter-க்கு fz-ஐ 1.4 மடங்கு கூட்டுவேன்.\"", body_t=2.2),
 dict(s=22.8, e=28.2, tag="REMEMBER  /  05", title="45°: 0.14, not 0.10", tsize=76, sub="Keep the chip, not the fz", ssize=48,
      svg=fig("HOW TO ANSWER") + chip(40, 66, 214, "90°: fz = hex", 0.1, GRN, GRN) + chip(282, 66, 214, "45°: × 1.4", 0.2, OR, OR)
          + chip(524, 66, 214, "MAKER DATA", 0.3, GRN, GRN) + '''
<text class="w a" data-t="0.6" x="40" y="230" style="font-size:30px">"hex 0.10-க்கு 45° cutter-ல் fz 0.14;</text>
<text class="w a" data-t="0.6" x="40" y="276" style="font-size:30px"> fz 0.10 என்றால் chip ≈ 0.07 தான்."</text>
<text class="m a" data-t="1.0" x="40" y="450" style="font-size:22px">SANDVIK COROMANT · EXAMPLE VALUES · SCHEMATIC</text>''',
      cta=True, cta_t=1.6, cta_icon="send", cta_text=SEND),
])

REELS = [R65, R66]
