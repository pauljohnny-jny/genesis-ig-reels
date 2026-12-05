from gen import *

SEND = "நண்பருக்கு அனுப்புங்கள்."


def box(x, y, w, h, stroke=LINE, sw=2, fill="#123A57", rx=12):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"/>'


def chip(x, y, w, lab, t, col="#fff", stroke=LINE):
    return (f'<g class="a" data-t="{t:.2f}">{box(x, y, w, 64, stroke, 3 if stroke != LINE else 2)}'
            f'<text x="{x + w/2:.0f}" y="{y + 43}" text-anchor="middle" style="font:700 24px Inter" fill="{col}">{esc(lab)}</text></g>')


def cutter(cx, cy, r, col=OR, teeth=8, spin=True):
    """Face mill seen from above: body circle + teeth; spins clockwise (M03 seen from above)."""
    t = "".join(f'<path d="M{cx} {cy - r}l-9 16h18z" fill="{col}" transform="rotate({k*360/teeth:.1f} {cx} {cy})"/>' for k in range(teeth))
    sp = f' class="spin" data-cx="{cx}" data-cy="{cy}" data-r="1"' if spin else ""
    return (f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{col}" fill-opacity="0.18" stroke="{col}" stroke-width="3"/>'
            f'<g{sp}>{t}<path d="M{cx} {cy - r + 22}V{cy + r - 22}M{cx - r + 22} {cy}H{cx + r - 22}" stroke="{col}" stroke-opacity="0.5" stroke-width="2"/></g>'
            f'<circle cx="{cx}" cy="{cy}" r="6" fill="{col}"/>')


# =====================================================================================================
# REEL 58: Face milling – cutter position: off-centre, not on the centre line; Dc = 20–50 % larger than ae.
# Target ~28 s. CTA: SAVE. Hook format: (4) verbatim interview question. Options considered:
#   "Face mill on the centre line?" (interview question; chosen: the exact question, cutter already moving on the
#       centre line at frame 1, answered in scene 2 (4.2 s, before halfway) and echoed in scene 5)
#   "ae 80: Ø80 or Ø100 cutter?" (countdown quiz – kept as the scene 3 worked example)
#   "Thick chip at exit = ?" (cold-open – rejected: needs the chip-thickness idea first)
# Source (verified 4 Dec 2026, Sandvik Coromant knowledge pages, read through the Composio workbench):
#   "Cutter path and chip formation in milling" (sandvik.coromant.com/en-us/knowledge/milling/cutter-path-and-chip-formation):
#     "Position the cutter off-centre … to achieve a thicker chip at entry and a thin chip at exit (down milling method).
#      A more constant and favourable direction of the cutting forces is obtained, minimizing vibration tendencies."
#     "If the cutter is positioned symmetrically on the centre line, thick chips will be generated at exit and there is
#      a higher risk for vibration tendencies."  "The cutter diameter, DC, should be 20-50% larger than the width of cut, ae."
#   "Face milling" (…/knowledge/milling/face-milling): "Position the cutter off-center to produce the thinnest chip at exit";
#     "Apply down-milling for favorable chip formation, i.e. thick to thin chips".
# Geometry (top view, M03 = clockwise seen from above, feed to the right): teeth sweep the front of the cutter from the
#   top work edge (entry) to the bottom edge (exit); chip thickness ~ fz × √(1 − (y/R)²), y = distance from the cutter
#   centre line. Ø100 on ae 80: on centre → both edges 40 mm off centre (h ≈ 0.6 fz at exit, thick); centre moved 8 mm
#   towards the entry edge → entry 32 mm (h ≈ 0.77 fz), exit 48 mm (h ≈ 0.28 fz, thin). 8 mm is an example only.
#   100 ÷ 80 = 1.25, inside 1.2–1.5. Drawings schematic, not to scale.
S = 4  # px per mm in the hook panel
H58 = dict(hook="Face mill on the centre line?", hsize=60, hook2="Interview கேள்வி: சரியா?", h2size=50, s=0, e=4.2, svg=f'''
<text class="fig" x="24" y="44">FACE MILLING · TOP VIEW · M03</text><text class="fig" x="754" y="44" text-anchor="end" style="fill:{OR}">ae 80 · Ø100</text>
<rect x="30" y="{380 - 40*S}" width="718" height="{80*S}" fill="#4D7DA3" fill-opacity="0.55" stroke="{LINE}" stroke-width="3"/>
<path d="M30 380H748" stroke="#fff" stroke-width="2" stroke-dasharray="14 10"/>
<text x="740" y="{380 - 40*S - 14}" text-anchor="end" style="font:600 22px Plex" fill="#BFD6E8">WORK EDGE · ae = 80 mm</text>
<g class="move" data-t="0" data-d="3.6" data-dx="230">{cutter(170, 380, 50*S)}</g>
<text class="a" data-t="0" x="40" y="{380 + 40*S + 90}" style="font:700 26px Inter" fill="#fff">CUTTER CENTRE ON THE CENTRE LINE</text>
<path d="M560 {380 + 40*S + 140}h120m-18 -10l18 10-18 10" stroke="#fff" stroke-width="3" fill="none"/>
<text x="540" y="{380 + 40*S + 148}" text-anchor="end" style="font:600 22px Plex" fill="#BFD6E8">FEED</text>
<text class="pulse" data-t="0.6" x="700" y="140" text-anchor="middle" style="font:800 90px Inter" fill="{OR}">?</text>''')


def topview(cx0, label, off, ok, t):
    """Mini top view, 2 px/mm: work ae 80 (y 150…310), cutter Ø100 (r 100 px); off = cutter-centre shift towards the entry edge, mm."""
    cy = 230 - off*2
    col = GRN if ok else RED
    out = [f'<rect x="{cx0 - 175}" y="150" width="350" height="160" fill="#4D7DA3" fill-opacity="0.5" stroke="{LINE}" stroke-width="2"/>',
           f'<path d="M{cx0 - 175} 230H{cx0 + 175}" stroke="#fff" stroke-width="1.5" stroke-dasharray="10 8"/>',
           cutter(cx0, cy, 100, col),
           f'<text x="{cx0}" y="92" text-anchor="middle" style="font:800 26px Inter" fill="{col}">{esc(label)}</text>',
           f'<text x="{cx0 + 150}" y="142" text-anchor="end" style="font:600 18px Plex" fill="#fff">ENTRY {"THICK" if ok else "THICK"}</text>',
           f'<text x="{cx0 + 150}" y="338" text-anchor="end" style="font:700 18px Plex" fill="{col}">EXIT {"THIN" if ok else "THICK"}</text>']
    return f'<g class="a" data-t="{t}">' + "".join(out) + '</g>'


R58 = dict(id="58", slug="Face_Milling_Cutter_Off_Centre", scenes=[
 H58,
 dict(s=4.2, e=11.2, tag="ANSWER  /  02", title="No: off-centre", tsize=78, sub="Thick entry, thin exit", ssize=50,
      svg=fig("TOP VIEW · M03 · DOWN MILLING", "SANDVIK COROMANT", orange=True)
          + topview(200, "CENTRE LINE", 0, False, 0.2) + cross(330, 92, 0.4)
          + topview(585, "OFF-CENTRE", 8, True, 0.8) + tick(715, 92, 1.0)
          + '<path d="M330 400h120m-18 -10l18 10-18 10" stroke="#fff" stroke-width="3" fill="none"/>'
          + '<text x="310" y="408" text-anchor="end" style="font:600 20px Plex" fill="#BFD6E8">FEED</text>'
          + '<text class="m a" data-t="1.2" x="389" y="460" text-anchor="middle" style="font-size:18px">CENTRE MOVED 8 mm TOWARDS THE ENTRY EDGE · EXAMPLE</text>'
          + '<text class="m a" data-t="1.2" x="389" y="495" text-anchor="middle" style="font-size:18px">SCHEMATIC · NOT TO SCALE</text>',
      body="Centre line-ல் exit chip தடிமன் → vibration அபாயம். Off-centre: thick entry, thin exit (Sandvik).", body_t=1.6),
 dict(s=11.2, e=17.0, tag="EXAMPLE  /  03", title="Dc = 1.2–1.5 × ae", tsize=74, sub="ae 80 → Ø96 to Ø120", ssize=50,
      svg=fig("CUTTER DIAMETER vs WIDTH OF CUT", "SANDVIK", orange=True) + code(40, 70, [
          [("ae          = ", "#E6F0F7"), ("80 mm", OR)],
          [("1.2 × 80    = ", "#E6F0F7"), ("96", OR)],
          [("1.5 × 80    = ", "#E6F0F7"), ("120", OR)],
          [("Ø100 ÷ 80   = ", "#E6F0F7"), ("1.25", GRN)]], t0=0.2, dt=0.4, size=32, lh=56, w=698)
          + tick(690, 296, 1.6)
          + f'<text class="a" data-t="1.8" x="389" y="390" text-anchor="middle" style="font:800 32px Inter" fill="{GRN}">Ø100 = 20–50 % LARGER THAN ae ✓</text>'
          + '<text class="m a" data-t="2.0" x="389" y="450" text-anchor="middle" style="font-size:20px">CHECK POWER, PITCH AND YOUR TOOL MAKER\'S DATA</text>',
      body="Sandvik: cutter Ø, width of cut ae-ஐ விட 20–50% பெரியதாக இருக்கட்டும்.", body_t=2.2),
 dict(s=17.0, e=22.8, tag="INTERVIEW  /  04", title="How to answer", tsize=78, sub="3 points", ssize=50,
      svg=fig("FACE MILLING · CUTTER POSITION") + '<path d="M30 190H748M30 330H748" stroke="#2E5878" stroke-width="2"/>'
          + checkrow(115, 1, "OFF-CENTRE POSITION", "Thick entry, thin exit chip", 0.2)
          + checkrow(255, 2, "NOT ON THE CENTRE LINE", "Exit chip தடிமன் → vibration", 0.7)
          + checkrow(395, 3, "Dc = 1.2–1.5 × ae", "ae 80 → Ø100 cutter", 1.2),
      body="Down milling-ல் thick-to-thin chip; exit-ல் thin chip முக்கியம்.", body_t=1.7),
 dict(s=22.8, e=28.2, tag="REMEMBER  /  05", title="Centre line? இல்லை", tsize=72, sub="Off-centre · thin exit", ssize=50,
      svg=fig("HOW TO ANSWER") + chip(40, 66, 214, "OFF-CENTRE", 0.1, OR, OR) + chip(282, 66, 214, "THIN EXIT", 0.2, OR, OR)
          + chip(524, 66, 214, "1.2–1.5 × ae", 0.3, OR, OR) + '''
<text class="w a" data-t="0.6" x="40" y="230" style="font-size:30px">"Centre line-ல் அல்ல; off-centre வைத்து</text>
<text class="w a" data-t="0.6" x="40" y="276" style="font-size:30px"> thin exit chip பெறுவேன்."</text>
<text class="m a" data-t="1.0" x="40" y="450" style="font-size:22px">SANDVIK COROMANT MILLING KNOWLEDGE · SCHEMATIC</text>''',
      cta=True, cta_t=1.6),
])


# =====================================================================================================
# REEL 59: Countersink angle for ISO metric countersunk screws – 90°, not 82°. Target ~28 s. CTA: SEND.
# Hook format: (3) wrong vs right. Options considered:
#   "82° countersink for M8?" (wrong vs right; chosen: specific number, the wrong 82° seat shown at frame 1 with the
#       head dropping in, answered in the hook itself / scene 2, echoed in scene 5)
#   "90° or 82°: 3-2-1" (countdown quiz – rejected, used by Reel 56 the day before)
#   "Head sits proud – why?" (cold-open – rejected: several causes, not only the angle)
# Sources (verified 4 Dec 2026):
#   ISO 10642:1997 (hexagon socket countersunk head screws, M2–M20; official iTeh preview of the standard,
#     cdn.standards.iteh.ai/samples/18737/…/ISO-10642-1997.pdf) Figure 1 note 4: head angle "a = 90° to 92°".
#   Unbrako socket screw catalogue (copy: wp.optics.arizona.edu/optomech/…/UnBrako-fasteners.pdf):
#     inch flat head socket screws, ANSI/ASME B18.3: "Uniform 82° angle under head for maximum contact", 82° +0° −2°;
#     metric flat head cap screws: "For sizes up to and including M20, head angle shall be 92°/90°. For larger sizes head
#     angle shall be 62°/60°."
#   Mismatch picture: an 82° seat under a 90° head touches only at the rim (the head cone is flatter than the seat).
#   Drawn exaggerated for visibility and labelled. All drawings schematic.
def seat(cx, half, col, label):
    """Section of plate with a countersink of half-angle `half` (deg) and a 90° head (half 45°) dropping in. 12 px/mm, M8."""
    import math
    R, top, r8 = 96, 330, 48                     # head Ø16 → r 96 px at the plate top; shank Ø8 → 48 px
    dz = (R - r8) / math.tan(math.radians(half))  # depth of the seat cone to Ø8
    hz = (R - r8) / math.tan(math.radians(45))    # head cone height (90°)
    plate = (f'<path d="M{cx-180} {top}H{cx-R}L{cx-r8} {top+dz:.0f}V560H{cx-180}Z" fill="#4D7DA3" stroke="{LINE}" stroke-width="2"/>'
             f'<path d="M{cx+180} {top}H{cx+R}L{cx+r8} {top+dz:.0f}V560H{cx+180}Z" fill="#4D7DA3" stroke="{LINE}" stroke-width="2"/>')
    head = (f'<g class="move" data-t="0" data-d="0.9" data-dy="120"><g transform="translate(0 -120)">'
            f'<path d="M{cx-R} {top}H{cx+R}L{cx+r8} {top+hz:.0f}V640H{cx-r8}V{top+hz:.0f}Z" fill="#C9D6E0" stroke="#fff" stroke-width="2"/>'
            f'<path d="M{cx-r8} 600H{cx+r8}" stroke="#8AA7BF" stroke-width="2"/></g></g>')
    return (plate + head + f'<text x="{cx}" y="130" text-anchor="middle" style="font:800 34px Inter" fill="{col}">{esc(label)}</text>')


H59 = dict(hook="82° countersink for M8?", hsize=68, hook2="தவறு! ISO metric = 90°", h2size=54, s=0, e=4.2, flash_t=1.0, svg=f'''
<text class="fig" x="24" y="44">SECTION · M8</text><text class="fig" x="754" y="44" text-anchor="end" style="fill:{OR}">EXAGGERATED FOR VISIBILITY</text>
{seat(195, 30, RED, "82° SEAT")}{seat(585, 45, GRN, "90° SEAT")}
{cross(320, 120, 1.0)}{tick(710, 120, 1.4)}
<text class="a" data-t="1.0" x="195" y="700" text-anchor="middle" style="font:700 24px Inter" fill="{RED}">RIM CONTACT ONLY</text>
<text class="a" data-t="1.4" x="585" y="700" text-anchor="middle" style="font:700 24px Inter" fill="{GRN}">FULL CONE CONTACT</text>''')

R59 = dict(id="59", slug="Countersink_90_for_ISO_Metric_Screws", scenes=[
 H59,
 dict(s=4.2, e=11.2, tag="RIGHT  /  02", title="ISO 10642: 90°", tsize=80, sub="Head angle 90°–92° (M2–M20)", ssize=46,
      svg=fig("COUNTERSUNK SOCKET SCREWS", "ISO 10642 · UNBRAKO", orange=True) + f'''
<g class="a" data-t="0.2">{box(40, 80, 698, 140, GRN, 3)}<text x="66" y="130" style="font:700 30px Inter" fill="#fff">METRIC · ISO 10642</text>
<text x="66" y="186" class="mo" style="font-size:30px;fill:{GRN}">HEAD 90°–92° → 90° SEAT</text></g>
<g class="a" data-t="0.9">{box(40, 250, 698, 140, OR, 3)}<text x="66" y="300" style="font:700 30px Inter" fill="#fff">INCH FLAT HEAD · ASME B18.3</text>
<text x="66" y="356" class="mo" style="font-size:30px">HEAD 82° → 82° SEAT</text></g>
<text class="m a" data-t="1.4" x="389" y="450" text-anchor="middle" style="font-size:20px">ISO 10642 FIG. 1 · UNBRAKO CATALOGUE · SCHEMATIC</text>''',
      body="Metric countersunk screw-க்கு 90° countersink; inch flat head-க்கு 82°.", body_t=1.7),
 dict(s=11.2, e=17.0, tag="CHECK  /  03", title="Before you cut", tsize=80, sub="M8 ISO 10642 → 90° tool", ssize=48,
      svg=fig("SETUP CHECK") + '<path d="M30 190H748M30 330H748" stroke="#2E5878" stroke-width="2"/>'
          + checkrow(115, 1, "READ THE SCREW STANDARD", "Drawing / BOM-ல் ISO 10642?", 0.2)
          + checkrow(255, 2, "PICK A 90° TOOL", "Countersink / chamfer mill 90°", 0.7)
          + checkrow(395, 3, "TRY THE SCREW", "Head முழுவதும் அமர்கிறதா?", 1.2),
      body="Angle பொருந்தினால் head முழு cone-லும் அமரும்; 82° seat-ல் rim மட்டும்.", body_t=1.7),
 dict(s=17.0, e=22.8, tag="NOTE  /  04", title="Not every screw is 90°", tsize=62, sub="Standard-ஐப் பாருங்கள்", ssize=50,
      svg=fig("HEAD ANGLE BY STANDARD", "UNBRAKO", orange=True) + code(40, 70, [
          [("ISO 10642  M2–M20   ", "#E6F0F7"), ("90°–92°", GRN)],
          [("ASME B18.3 inch     ", "#E6F0F7"), ("82°", OR)],
          [("Unbrako metric >M20 ", "#E6F0F7"), ("60°–62°", OR)]], t0=0.2, dt=0.4, size=30, lh=60, w=698)
          + '<text class="m a" data-t="1.6" x="389" y="330" text-anchor="middle" style="font-size:22px">DRAWING CALLOUT AND SCREW STANDARD FIRST</text>'
          + '<text class="m a" data-t="1.8" x="389" y="380" text-anchor="middle" style="font-size:20px">VALUES FROM ISO 10642 AND UNBRAKO CATALOGUE</text>',
      body="முதலில் drawing-ல் screw standard; பிறகு அதே angle tool.", body_t=2.0),
 dict(s=22.8, e=28.2, tag="REMEMBER  /  05", title="82° அல்ல, 90°", tsize=80, sub="M8 ISO 10642 = 90° seat", ssize=48,
      svg=fig("HOW TO ANSWER") + chip(40, 66, 214, "ISO = 90°", 0.1, OR, OR) + chip(282, 66, 214, "INCH = 82°", 0.2, OR, OR)
          + chip(524, 66, 214, "MATCH ANGLE", 0.3, OR, OR) + '''
<text class="w a" data-t="0.6" x="40" y="230" style="font-size:30px">"Screw standard பார்த்து, அதே angle</text>
<text class="w a" data-t="0.6" x="40" y="276" style="font-size:30px"> countersink tool எடுப்பேன்."</text>
<text class="m a" data-t="1.0" x="40" y="450" style="font-size:22px">ISO 10642 · UNBRAKO · SCHEMATIC</text>''',
      cta=True, cta_t=1.6, cta_icon="send", cta_text=SEND),
])

REELS = [R58, R59]
