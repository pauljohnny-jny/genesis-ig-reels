from gen import *


def box(x, y, w, h, stroke=LINE, sw=2, fill="#123A57", rx=12):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"/>'


def chip(x, y, w, lab, t, col="#fff", stroke=LINE):
    return (f'<g class="a" data-t="{t:.2f}">{box(x, y, w, 64, stroke, 3 if stroke != LINE else 2)}'
            f'<text x="{x + w/2:.0f}" y="{y + 43}" text-anchor="middle" style="font:700 24px Inter" fill="{col}">{esc(lab)}</text></g>')


def cutter(cx, cy, r, col=OR, teeth=4):
    """End mill seen from above; spins clockwise (M03 seen from above)."""
    t = "".join(f'<path d="M{cx} {cy - r}l-9 17h18z" fill="{col}" transform="rotate({k*360/teeth:.1f} {cx} {cy})"/>' for k in range(teeth))
    return (f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{col}" fill-opacity="0.22" stroke="{col}" stroke-width="3"/>'
            f'<g class="spin" data-cx="{cx}" data-cy="{cy}" data-r="3">{t}</g>'
            f'<circle cx="{cx}" cy="{cy}" r="7" fill="#fff"/>')


def bore(cx, cy, k):
    """Top view to scale, k px/mm: bore O50, cutter O20, centre path O30. The cutter goes round counter-clockwise (G03, climb, M03)."""
    return (f'<rect x="{cx - 25*k - 34}" y="{cy - 25*k - 20}" width="{50*k + 68}" height="{50*k + 40}" rx="10" fill="#4D7DA3" fill-opacity="0.55" stroke="{LINE}" stroke-width="2"/>'
            f'<circle cx="{cx}" cy="{cy}" r="{25*k}" fill="{PANEL}" stroke="{LINE}" stroke-width="4"/>'
            f'<circle cx="{cx}" cy="{cy}" r="{15*k}" fill="none" stroke="#fff" stroke-width="2.5" stroke-dasharray="10 8"/>'
            f'<g class="spin" data-cx="{cx}" data-cy="{cy}" data-r="-0.6">{cutter(cx + 15*k, cy, 10*k)}</g>')


# =====================================================================================================
# REEL 95: Internal circular milling – the programmed F moves the cutter centre; the cutting edge at the bore wall moves
# faster, so centre feed vf = vfm x (Dm - Dcap) / Dm.
# Target 28.2 s. CTA: SAVE. Hook format: (4) interview question. Options considered:
#   "Ø50 bore: F500 or F300?" (interview question; chosen: a specific number, the cutter goes round the bore from frame 1,
#       answer F300 at 2.4 s; worked out in scene 2 and echoed in scene 5)
#   "Same F, faster edge" (cold-open – rejected: Reel 93 is a cold open on 24 Dec; also gives no number to work out)
#   "F500 in the bore ✗" (wrong vs right – rejected: kept for Reel 96, the next slot)
# Sources (read 23 Dec 2026, text layer with label positions; pages not viewed as images):
#   Sandvik Coromant Threading Application guide C-2920:031 (cdn.sandvik.coromant.com, 28330026 bytes, SHA-256
#   5c4f55d8922504b1c958b6111ba47d11ac0443122d3bea051fe30ec7b7a65a44)
#     p.42: "many machines require a tool centre feed (vf). In internal applications, the tool path of the periphery is faster
#       than the movement of the tool centre line. Feed rate programming on most milling machines is based on the centre line
#       of the spindle"
#     p.117: internal: vfm = n x fz x zc; vf = vfm x (Dm - Dcap) / Dm. External: vf = vfm x (Dm + Dcap) / Dm.
#   Cross-check for hole milling: Sandvik Coromant Technical Guide – Drilling, p.E18: helical interpolation of a O80 hole with
#     a O50 cutter lists vf 430 (vfm = 1150): 1150 x (80 - 50) / 80 = 431.
# Worked numbers: 500 x (50 - 20) / 50 = 300 mm/min. If F500 is put at the centre: 500 x 50 / 30 = 833 mm/min at the edge.
H95 = dict(hook="Ø50 bore: F500 or F300?", hsize=60, hook2="Interview கேள்வி: centre feed எது?", h2size=42, s=0, e=4.2, svg=f'''
<text class="fig" x="24" y="44">INTERNAL CIRCULAR MILLING · TOP VIEW</text><text class="fig" x="754" y="44" text-anchor="end" style="fill:{OR}">G94</text>
{bore(230, 280, 7)}
<g><text x="470" y="140" style="font:700 26px Inter" fill="{LAB}">BORE Dm</text><text x="470" y="180" style="font:800 38px Inter" fill="#fff">Ø50 mm</text>
<text x="470" y="244" style="font:700 26px Inter" fill="{LAB}">CUTTER Dcap</text><text x="470" y="284" style="font:800 38px Inter" fill="{OR}">Ø20 mm</text>
<text x="470" y="348" style="font:700 26px Inter" fill="{LAB}">FEED AT THE EDGE</text><text x="470" y="388" style="font:800 38px Inter" fill="#fff">500 mm/min</text></g>
<text x="230" y="526" text-anchor="middle" style="font:700 22px Inter" fill="#fff">DASHED: PATH OF THE CUTTER CENTRE</text>
{box(40, 560, 336, 96, LINE, 2, "#123A57", 16)}<text x="208" y="622" text-anchor="middle" class="until" data-end="2.45" style="font:800 42px Inter" fill="#fff">F500</text>
{box(402, 560, 336, 96, LINE, 2, "#123A57", 16)}<text x="570" y="622" text-anchor="middle" class="until" data-end="2.45" style="font:800 42px Inter" fill="#fff">F300</text>
<g class="a" data-t="2.4">{box(40, 560, 336, 96, RED, 4, "#3A1A1A", 16)}<text x="208" y="622" text-anchor="middle" style="font:800 42px Inter" fill="{RED}">F500 ✗</text>
{box(402, 560, 336, 96, GRN, 4, "#12361F", 16)}<text x="570" y="622" text-anchor="middle" style="font:800 42px Inter" fill="{GRN}">F300 ✓</text>
<text x="389" y="712" text-anchor="middle" style="font:700 24px Inter" fill="{LAB}">CENTRE FEED · SANDVIK C-2920:031 p.117</text></g>''')

R95 = dict(id="95", slug="Bore_Circular_Milling_Centre_Feed", scenes=[
 H95,
 dict(s=4.2, e=11.2, tag="ANSWER  /  02", title="Centre is slower", tsize=80, sub="Edge path is longer", ssize=48,
      svg=fig("INSIDE A BORE", "SANDVIK p.117", orange=True) + code(40, 70, [
          [("vf = ", OR), ("vfm × (Dm − Dcap) / Dm", "#E6F0F7")],
          [("vf = ", OR), ("500 × (50 − 20) / 50", "#E6F0F7")],
          [("vf = ", OR), ("300 mm/min", GRN)],
          [("PROGRAM: ", OR), ("G03 ... F300", GRN)]], t0=0.2, dt=0.8, size=32, lh=66, w=698)
          + '''<text class="m a" data-t="3.2" x="40" y="412" style="font-size:24px">vfm = FEED AT THE EDGE (BORE WALL)</text>
<text class="m a" data-t="3.2" x="40" y="450" style="font-size:24px">vf = FEED OF THE CUTTER CENTRE</text>''',
      body="பெரும்பாலான machine-களில் F என்பது cutter centre-ன் feed.", body_t=1.8),
 dict(s=11.2, e=17.0, tag="CHECK  /  03", title="F500 at centre?", tsize=80, sub="Edge runs at 833 mm/min", ssize=48,
      svg=fig("SAME BORE, SAME CUTTER", "CHECKS", orange=True) + f'''
{checkrow(100, 1, "500 × 50 / 30 = 833", "Edge feed: 500-ன் 1.67 மடங்கு", 0.2)}
{checkrow(230, 2, "Outside a boss: use +", "vf = vfm × (Dm + Dcap) / Dm", 0.7)}
{checkrow(360, 3, "Does the control correct F?", "Control / CAM manual-ஐப் பாருங்கள்", 1.2)}''',
      body="உள்ளே centre feed குறையும்; வெளியே அதிகரிக்கும்.", body_t=2.0),
 dict(s=17.0, e=22.8, tag="INTERVIEW  /  04", title="Why less F inside?", tsize=76, sub="Say it in one line", ssize=50,
      svg=fig("INTERVIEW ANSWER", "SANDVIK p.42", orange=True) + code(40, 70, [
          [("Q: ", OR), ("WHY REDUCE F WHEN", "#E6F0F7")],
          [("   ", OR), ("MILLING INSIDE A BORE?", "#E6F0F7")],
          [("A: ", GRN), ("THE EDGE MOVES FASTER", "#E6F0F7")],
          [("   ", GRN), ("THAN THE CUTTER CENTRE", "#E6F0F7")]], t0=0.2, dt=0.5, size=28, lh=60, w=698)
          + '<text class="m a" data-t="2.4" x="389" y="400" text-anchor="middle" style="font-size:26px">F IS SET AT THE CENTRE LINE</text>',
      body="Interview-ல்: \"Edge வேகமாக நகரும், அதனால் F குறைப்பேன்.\"", body_t=2.4),
 dict(s=22.8, e=28.2, tag="REMEMBER  /  05", title="F300, not F500", tsize=84, sub="Ø20 cutter in a Ø50 bore", ssize=48,
      svg=fig("INTERNAL CIRCULAR MILLING") + chip(40, 66, 214, "EDGE 500", 0.1, OR, OR) + chip(282, 66, 214, "× 30 / 50", 0.2)
          + chip(524, 66, 214, "F300 ✓", 0.3, GRN, GRN) + '''
<text class="w a" data-t="0.6" x="40" y="230" style="font-size:30px">"Bore உள்ளே circular milling-ல்</text>
<text class="w a" data-t="0.6" x="40" y="276" style="font-size:30px"> centre feed-ஐக் கணக்கிட்டு</text>
<text class="w a" data-t="0.6" x="40" y="322" style="font-size:30px"> F-ல் கொடுங்கள்."</text>
<text class="m a" data-t="1.0" x="40" y="450" style="font-size:26px">SANDVIK C-2920:031 p.42, p.117 · G94</text>''',
      cta=True, cta_t=1.6),
])


# =====================================================================================================
# REEL 96: Drilling an inclined face with a solid carbide drill – over 10 deg: do not drill straight in, mill a small flat first.
# Target 28.2 s. CTA: SEND. Hook format: (3) wrong vs right. Options considered:
#   "Drill into a 15° slope ✗" (wrong vs right; chosen: the drill comes down on the slope and slides at frame 1, the milled
#       flat with a straight drill follows at 1.6 s; explained in scene 2 and echoed in scene 5)
#   "15° slope: which first?" (countdown quiz – rejected: Reel 94 is a quiz on 24 Dec)
#   "How do you drill a slope?" (interview question – rejected: Reel 95, the slot before; kept as scene 4)
# Source (read 23 Dec 2026, text layer with block positions; the pages were not viewed as images): Sandvik Coromant Technical
#   Guide – Drilling (chapter E; PDF 25941073 bytes, SHA-256 60af89444ab821017a93b54a62b24e304bc5a839ab60d712de33146db80cfe5a)
#     p.E20 CoroDrill Delta-C (solid carbide): "Drilling of non-flat surfaces inclined to a maximum of 10° is acceptable. However,
#       a reduction of feed upon entry is essential to prevent drill sliding; and also upon exit"
#     p.E22 right-hand column (solid carbide): "at an angle smaller than 5 degrees ... feed should be reduced to around 1/3 of the
#       normal feed rate until the full diameter of the drill is engaged. The same recommendations should be followed when
#       exiting"; "5-10° should be started by performing a centreing operation using a short drill that has the same point angle
#       as the surface"; "larger than 10° cannot be drilled. One alternative is to mill a small flat surface before drilling".
#     p.E22 left-hand column (CoroDrill 880, indexable): different rule (> 2° → 1/3 feed); "uneven loads require a stable drill –
#       a short length in relation to diameter".
# Worked number: 1/3 of 0.24 mm/rev = 0.08 mm/rev (example value, not a recommendation).
def drill(cx, tip, col="#E6F0F7", h=190, r=27):
    """Side view of a drill, tip at (cx, tip), 140 deg point."""
    p = r*0.364
    fl = "".join(f'<path d="M{cx - r} {tip - p - 14 - k*42:.1f}L{cx + r} {tip - p - 44 - k*42:.1f}" stroke="#5F7E96" stroke-width="6"/>' for k in range(3))
    return (f'<path d="M{cx - r} {tip - h}H{cx + r}V{tip - p:.1f}L{cx} {tip}L{cx - r} {tip - p:.1f}Z" fill="{col}" stroke="{LINE}" stroke-width="2"/>{fl}')


def slope(x, y, w=320, h=190, flat=None):
    """Block with a 15 deg top face (falls to the right); flat = (from, to) offsets of a milled spot flat."""
    k = 0.268
    top = f"L{x + w} {y + w*k:.0f}"
    if flat:
        a, b = flat
        top = f"L{x + a} {y + a*k:.0f}V{y + b*k:.0f}H{x + b}L{x + w} {y + w*k:.0f}"
    return f'<path d="M{x} {y}{top}V{y + h}H{x}Z" fill="#4D7DA3" fill-opacity="0.6" stroke="{LINE}" stroke-width="3"/>'


H96 = dict(hook="Drill into a 15° slope ✗", hsize=60, hook2="முதலில் flat mill செய்யுங்கள்", h2size=42, s=0, e=4.2, flash_t=0.8, svg=f'''
<text class="fig" x="24" y="44">INCLINED FACE · SOLID CARBIDE DRILL</text><text class="fig" x="754" y="44" text-anchor="end" style="fill:{OR}">SCHEMATIC</text>
<path d="M389 70V500" stroke="#2E5878" stroke-width="2"/>
<text x="200" y="98" text-anchor="middle" style="font:800 28px Inter" fill="{RED}">STRAIGHT IN ✗</text>
{slope(40, 310)}
<g class="move" data-t="0.8" data-d="0.5" data-dx="34" data-dy="9"><g class="move" data-t="0" data-d="0.8" data-dx="0" data-dy="40"><g class="rock" data-per="4" data-amp="0" data-off="0" data-cx="190" data-cy="120">{drill(190, 311)}</g></g></g>
<path d="M40 310H150" stroke="#fff" stroke-width="2" stroke-dasharray="8 6"/><text x="62" y="300" style="font:800 28px Inter" fill="#fff">15°</text>
<g class="a" data-t="0.9"><path d="M264 300l72 19" stroke="{RED}" stroke-width="3" marker-end="url(#ar)"/><text x="314" y="272" text-anchor="middle" style="font:800 24px Inter" fill="{RED}">SLIDES</text></g>
<g class="a" data-t="1.6"><text x="578" y="98" text-anchor="middle" style="font:800 28px Inter" fill="{GRN}">FLAT FIRST ✓</text>
{slope(418, 310, flat=(100, 220))}
<path d="M518 369H638" stroke="{GRN}" stroke-width="7"/></g>
<g class="a" data-t="2.0"><g class="move" data-t="2.0" data-d="1.2" data-dx="0" data-dy="62">{drill(578, 350)}</g></g>
<text x="389" y="538" text-anchor="middle" style="font:700 20px Inter" fill="{OR}">SLIDING: EXAGGERATED FOR VISIBILITY</text>
<g class="a" data-t="2.4">{box(40, 566, 698, 96, GRN, 3, "#12361F", 16)}
<text x="389" y="626" text-anchor="middle" style="font:800 34px Inter" fill="{GRN}">OVER 10°: MILL A SMALL FLAT ✓</text>
<text x="389" y="712" text-anchor="middle" style="font:700 24px Inter" fill="{LAB}">SANDVIK TECHNICAL GUIDE, DRILLING p.E22</text></g>''')


def band(y, a, b, c, col, t):
    return (f'<g class="a" data-t="{t}">{box(40, y, 698, 104, col, 3)}'
            f'<text x="70" y="{y + 65}" style="font:800 38px Inter" fill="{col}">{esc(a)}</text>'
            f'<text x="270" y="{y + 46}" style="font:700 28px Inter" fill="#fff">{esc(b)}</text>'
            f'<text x="270" y="{y + 82}" style="font:600 23px Inter,NTamil" fill="#BFD6E8">{esc(c)}</text></g>')


R96 = dict(id="96", slug="Drilling_Inclined_Face_Mill_Flat", scenes=[
 H96,
 dict(s=4.2, e=11.2, tag="BY ANGLE  /  02", title="Check the slope", tsize=82, sub="Solid carbide drill", ssize=50,
      svg=fig("FACE ANGLE", "SANDVIK p.E22", orange=True)
          + band(66, "< 5°", "1/3 FEED AT ENTRY", "முழு Ø engage ஆகும் வரை", GRN, 0.2)
          + band(186, "5–10°", "CENTRE FIRST", "Short drill கொண்டு centring", OR, 0.9)
          + band(306, "> 10°", "DO NOT DRILL IT", "Small flat mill செய்து, பிறகு drill", RED, 1.6)
          + '<text class="m a" data-t="2.4" x="389" y="466" text-anchor="middle" style="font-size:24px">EXAMPLE: 0.24 → 0.08 mm/rev AT ENTRY</text>',
      body="Slope அதிகமானால் drill-ன் edge-களில் force சமமாக இருக்காது.", body_t=2.4),
 dict(s=11.2, e=17.0, tag="CHECK  /  03", title="Before you drill", tsize=80, sub="Sandvik p.E20–E22", ssize=48,
      svg=fig("INCLINED FACE", "CHECKS", orange=True) + f'''
{checkrow(100, 1, "Short, stable drill", "Ø-க்கு ஏற்ற குறைந்த நீளம்", 0.2)}
{checkrow(230, 2, "Sloped exit: 1/3 feed too", "வெளியேறும்போதும் feed குறையுங்கள்", 0.7)}
{checkrow(360, 3, "Check your drill's limits", "Indexable drill-க்கு வேறு விதி", 1.2)}''',
      body="Limit drill வகையைப் பொறுத்தது; maker data பாருங்கள்.", body_t=2.0),
 dict(s=17.0, e=22.8, tag="INTERVIEW  /  04", title="Hole on a 15° face?", tsize=74, sub="Say it in one line", ssize=50,
      svg=fig("INTERVIEW ANSWER", "SANDVIK p.E22", orange=True) + code(40, 70, [
          [("Q: ", OR), ("HOW WOULD YOU DRILL", "#E6F0F7")],
          [("   ", OR), ("A HOLE ON A 15° FACE?", "#E6F0F7")],
          [("A: ", GRN), ("MILL A SMALL FLAT FIRST,", "#E6F0F7")],
          [("   ", GRN), ("THEN DRILL ON THE FLAT", "#E6F0F7")]], t0=0.2, dt=0.5, size=28, lh=60, w=698)
          + '<text class="m a" data-t="2.4" x="389" y="400" text-anchor="middle" style="font-size:26px">WHY: UNEVEN FORCE, DRILL CAN SLIDE</text>',
      body="Interview-ல்: \"முதலில் flat, பிறகு drill.\"", body_t=2.4),
 dict(s=22.8, e=28.2, tag="REMEMBER  /  05", title="Flat, then drill", tsize=84, sub="15° is over the 10° limit", ssize=48,
      svg=fig("INCLINED FACE") + chip(40, 66, 214, "< 5°: 1/3 FEED", 0.1, GRN, GRN) + chip(282, 66, 214, "5–10°: CENTRE", 0.2, OR, OR)
          + chip(524, 66, 214, "> 10°: FLAT", 0.3, RED, RED) + '''
<text class="w a" data-t="0.6" x="40" y="230" style="font-size:30px">"15° slope-ல் நேராக drill</text>
<text class="w a" data-t="0.6" x="40" y="276" style="font-size:30px"> செய்யாமல், முதலில் small</text>
<text class="w a" data-t="0.6" x="40" y="322" style="font-size:30px"> flat mill செய்யுங்கள்."</text>
<text class="m a" data-t="1.0" x="40" y="450" style="font-size:24px">SANDVIK p.E22 · SOLID CARBIDE · SCHEMATIC</text>''',
      cta=True, cta_t=1.6, cta_icon="send", cta_text="நண்பருக்கு அனுப்புங்கள்."),
])

REELS = [R95, R96]
