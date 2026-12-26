from gen import *


def box(x, y, w, h, stroke=LINE, sw=2, fill="#123A57", rx=12):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"/>'


def chip(x, y, w, lab, t, col="#fff", stroke=LINE):
    return (f'<g class="a" data-t="{t:.2f}">{box(x, y, w, 64, stroke, 3 if stroke != LINE else 2)}'
            f'<text x="{x + w/2:.0f}" y="{y + 43}" text-anchor="middle" style="font:700 24px Inter" fill="{col}">{esc(lab)}</text></g>')


# =====================================================================================================
# REEL 96 rev 2: Drilling an inclined face with a solid carbide drill. Corrects rev 1 (batchAO.py) after the 23 Dec review:
#   the reduced entry feed now covers every slope up to 10 deg (rev 1 limited it to < 5 deg and gave an older Delta-C centring
#   step for 5-10 deg, which is removed); the exit feed is "reduce, per your drill's data", not a fixed fraction.
# Target 28.2 s. CTA: SEND. Hook format: (3) wrong vs right (unchanged; options in batchAO.py).
# Sources (24 Dec 2026):
#   Sandvik Coromant knowledge page "Irregular surface drilling" (sandvik.coromant.com/en-gb/knowledge/drilling/
#     irregular-surface-drilling), wording read through web search extracts, page itself not opened by the producer:
#     "Inclinations up to 10 degrees: reduce feed to 30% of recommended rate until full diameter is in cut"; "Inclinations of
#     more than 10 degrees: not recommended for drilling"; "Alternative for large inclinations - mill a small flat surface,
#     then drill the hole".
#   Sandvik Technical Guide - Drilling p.E20 (CoroDrill Delta-C): max 10 deg acceptable; "a reduction of feed upon entry is
#     essential to prevent drill sliding; and also upon exit". p.E22: uneven loads need a stable, short drill.
# Worked number: 0.24 x 0.30 = 0.072 -> 0.07 mm/rev (example value, not a recommendation).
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
<text x="389" y="712" text-anchor="middle" style="font:700 22px Inter" fill="{LAB}">SANDVIK COROMANT: IRREGULAR SURFACE DRILLING</text></g>''')


def band(y, a, b, c, col, t):
    return (f'<g class="a" data-t="{t}">{box(40, y, 698, 104, col, 3)}'
            f'<text x="70" y="{y + 65}" style="font:800 38px Inter" fill="{col}">{esc(a)}</text>'
            f'<text x="270" y="{y + 46}" style="font:700 28px Inter" fill="#fff">{esc(b)}</text>'
            f'<text x="270" y="{y + 82}" style="font:600 23px Inter,NTamil" fill="#BFD6E8">{esc(c)}</text></g>')


R96 = dict(id="96", slug="Drilling_Inclined_Face_Mill_Flat", scenes=[
 H96,
 dict(s=4.2, e=11.2, tag="BY ANGLE  /  02", title="Check the slope", tsize=82, sub="Solid carbide drill", ssize=50,
      svg=fig("FACE ANGLE", "SANDVIK COROMANT", orange=True)
          + band(76, "≤ 10°", "30% FEED AT ENTRY", "முழு Ø engage ஆகும் வரை", GRN, 0.2)
          + band(212, "> 10°", "DO NOT DRILL IT", "Small flat mill செய்து, பிறகு drill", RED, 1.0)
          + '<text class="m a" data-t="1.8" x="389" y="388" text-anchor="middle" style="font-size:25px">EXAMPLE, 8° FACE: 0.24 × 0.30 = 0.07 mm/rev</text>'
          + '<text class="m a" data-t="1.8" x="389" y="430" text-anchor="middle" style="font-size:25px">THEN BACK TO 0.24 AT FULL Ø</text>',
      body="Slope-ல் cutting edge-களில் force சமமாக இருக்காது; drill சறுக்கலாம்.", body_t=2.2),
 dict(s=11.2, e=17.0, tag="CHECK  /  03", title="Before you drill", tsize=80, sub="Sandvik drilling guide", ssize=48,
      svg=fig("INCLINED FACE", "CHECKS", orange=True) + f'''
{checkrow(100, 1, "Short, stable drill", "Ø-க்கு ஏற்ற குறைந்த நீளம்", 0.2)}
{checkrow(230, 2, "Sloped exit: reduce feed", "எவ்வளவு? Drill maker data-படி", 0.7)}
{checkrow(360, 3, "Check your drill's limits", "Indexable drill-க்கு வேறு விதி", 1.2)}''',
      body="Limit drill வகையைப் பொறுத்தது; maker data பாருங்கள்.", body_t=2.0),
 dict(s=17.0, e=22.8, tag="INTERVIEW  /  04", title="Hole on a 15° face?", tsize=74, sub="Say it in one line", ssize=50,
      svg=fig("INTERVIEW ANSWER", "SANDVIK COROMANT", orange=True) + code(40, 70, [
          [("Q: ", OR), ("HOW WOULD YOU DRILL", "#E6F0F7")],
          [("   ", OR), ("A HOLE ON A 15° FACE?", "#E6F0F7")],
          [("A: ", GRN), ("MILL A SMALL FLAT FIRST,", "#E6F0F7")],
          [("   ", GRN), ("THEN DRILL ON THE FLAT", "#E6F0F7")]], t0=0.2, dt=0.5, size=28, lh=60, w=698)
          + '<text class="m a" data-t="2.4" x="389" y="400" text-anchor="middle" style="font-size:26px">WHY: UNEVEN FORCE, DRILL CAN SLIDE</text>',
      body="Interview-ல்: \"முதலில் flat, பிறகு drill.\"", body_t=2.4),
 dict(s=22.8, e=28.2, tag="REMEMBER  /  05", title="Flat, then drill", tsize=84, sub="15° is over the 10° limit", ssize=48,
      svg=fig("INCLINED FACE") + chip(40, 66, 336, "≤ 10°: 30% FEED", 0.1, GRN, GRN) + chip(402, 66, 336, "> 10°: FLAT FIRST", 0.2, RED, RED) + '''
<text class="w a" data-t="0.6" x="40" y="230" style="font-size:30px">"15° slope-ல் நேராக drill</text>
<text class="w a" data-t="0.6" x="40" y="276" style="font-size:30px"> செய்யாமல், முதலில் small</text>
<text class="w a" data-t="0.6" x="40" y="322" style="font-size:30px"> flat mill செய்யுங்கள்."</text>
<text class="m a" data-t="1.0" x="40" y="450" style="font-size:24px">SANDVIK · SOLID CARBIDE DRILL · SCHEMATIC</text>''',
      cta=True, cta_t=1.6, cta_icon="send", cta_text="நண்பருக்கு அனுப்புங்கள்."),
])


# =====================================================================================================
# REEL 97: End mill deflection falls with the cube of the overhang: 50 -> 40 mm (20 % shorter) = about half the bend.
# Target 28.2 s. CTA: SAVE. Hook format: (1) cold-open demo. Options considered:
#   "10 mm less: half the bend" (cold-open; chosen: two numbers, both tools bend from frame 1, ratio drawn to scale,
#       worked out in scene 2 and echoed in scene 5)
#   "Overhang 50 or 40 mm?" (countdown quiz - rejected: Reel 98, the next slot, is the quiz)
#   "50 mm overhang ✗" (wrong vs right - rejected: Reel 96, the slot before; and 50 mm is not wrong in itself)
# Reel 25 covers chatter and stick-out in general; this one works out the static bend with the formula.
# Source (text layer read 24 Dec 2026, page not viewed as an image): Sandvik Coromant Application guide, Heat resistant super
#   alloys, C-2920:034 (24477583 bytes, SHA-256 1b9aaf1727b530690cf142b9c8d71e3e8628f8290d83cf7df00f66c7a4b8ed0d), printed p.89:
#   "Shallow radial cuts (ae) should be applied to avoid excessive deflection of the cutting tool"; deflection ~ F x l^3 /
#   (E x pi x Dc^4); "20% overhang reduction reduces tool deflection by 50%"; "20% increased Dc (10 to 12 mm) reduces tool
#   deflection by 50%".
# Worked numbers: (40/50)^3 = 0.512; (10/12)^4 = 0.482. Same force, same tool material, rigid holder, solid-bar model.
def bender(cx, y, length, ang, w=44, n=4):
    """End mill hanging from a holder; n nested segments rock from ang to 0 so that the tool bends as a curve."""
    seg = length/n
    g = ""
    for k in reversed(range(n)):
        yk = y + k*seg
        r = f'<rect x="{cx - w/2}" y="{yk - (3 if k else 0):.1f}" width="{w}" height="{seg + 3:.1f}" fill="#E6F0F7"/>'
        if k >= n - 2:
            r += "".join(f'<path d="M{cx - w/2} {yk + seg*(j + 1)/2:.1f}L{cx + w/2} {yk + seg*(j + 1)/2 - 22:.1f}" stroke="#5F7E96" stroke-width="6"/>' for j in range(2))
        g = f'<g class="rock" data-mode="peak" data-per="2.8" data-amp="{ang}" data-off="0" data-cx="{cx}" data-cy="{yk:.1f}">{r}{g}</g>'
    return (g + f'<path d="M{cx - 70} {y - 92}H{cx + 70}V{y - 34}L{cx + 46} {y}H{cx - 46}L{cx - 70} {y - 34}Z" fill="#5F7E96" stroke="{LINE}" stroke-width="3"/>')


H97 = dict(hook="10 mm less: half the bend", hsize=58, hook2="End mill overhang: 50 → 40 mm", h2size=42, s=0, e=4.2, svg=f'''
<text class="fig" x="24" y="44">END MILL · SAME FORCE, SAME Ø</text><text class="fig" x="754" y="44" text-anchor="end" style="fill:{OR}">SCHEMATIC</text>
{bender(210, 170, 300, 4.6)}
{bender(560, 170, 240, 2.95)}
<path d="M210 176V500M560 176V440" stroke="#fff" stroke-width="2" stroke-dasharray="6 8" opacity="0.6"/>
<path d="M70 170V470M56 170H84M56 470H84" stroke="{OR}" stroke-width="3"/><text x="92" y="334" style="font:800 30px Inter" fill="{OR}">50</text>
<path d="M420 170V410M406 170H434M406 410H434" stroke="{OR}" stroke-width="3"/><text x="442" y="304" style="font:800 30px Inter" fill="{OR}">40</text>
<path d="M352 456H262" stroke="{RED}" stroke-width="3" marker-end="url(#ar)"/><text x="320" y="428" text-anchor="middle" style="font:800 24px Inter" fill="{RED}">FORCE</text>
<path d="M702 396H612" stroke="{RED}" stroke-width="3" marker-end="url(#ar)"/><text x="670" y="368" text-anchor="middle" style="font:800 24px Inter" fill="{RED}">FORCE</text>
<text x="389" y="548" text-anchor="middle" style="font:700 20px Inter" fill="{OR}">BENDING: EXAGGERATED FOR VISIBILITY</text>
{box(40, 576, 336, 88, RED, 3, "#3A1A1A", 16)}<text x="208" y="632" text-anchor="middle" style="font:800 34px Inter" fill="{RED}">BEND 100%</text>
<g class="a" data-t="0.8">{box(402, 576, 336, 88, GRN, 3, "#12361F", 16)}<text x="570" y="632" text-anchor="middle" style="font:800 34px Inter" fill="{GRN}">ABOUT 51% ✓</text></g>
<text x="389" y="718" text-anchor="middle" style="font:700 24px Inter" fill="{LAB}">SANDVIK C-2920:034 p.89</text>''')

R97 = dict(id="97", slug="End_Mill_Overhang_Deflection", scenes=[
 H97,
 dict(s=4.2, e=11.2, tag="WHY  /  02", title="Length is cubed", tsize=82, sub="Bend ~ L³ / D⁴", ssize=52,
      svg=fig("TOOL DEFLECTION", "SANDVIK p.89", orange=True) + code(40, 70, [
          [("OVERHANG L: ", OR), ("50 → 40 mm", "#E6F0F7")],
          [("(40 / 50)³ = ", OR), ("0.51", GRN), (" → HALF", GRN)],
          [("DIAMETER D: ", OR), ("10 → 12 mm", "#E6F0F7")],
          [("(10 / 12)⁴ = ", OR), ("0.48", GRN), (" → HALF", GRN)]], t0=0.2, dt=0.7, size=32, lh=66, w=698)
          + '''<text class="m a" data-t="3.0" x="40" y="412" style="font-size:24px">L = OVERHANG · D = TOOL Ø</text>
<text class="m a" data-t="3.0" x="40" y="450" style="font-size:24px">SAME FORCE, SAME TOOL MATERIAL</text>''',
      body="Overhang 20% குறைத்தால், வளைவு சுமார் பாதியாகும்.", body_t=1.8),
 dict(s=11.2, e=17.0, tag="CHECK  /  03", title="Bend it less", tsize=84, sub="Before a finishing cut", ssize=50,
      svg=fig("END MILL SETUP", "CHECKS", orange=True) + f'''
{checkrow(100, 1, "Shortest safe overhang", "Holder, part மீது மோதாத அளவு", 0.2)}
{checkrow(230, 2, "Larger Ø if it fits", "Corner radius-ஐயும் பாருங்கள்", 0.7)}
{checkrow(360, 3, "Shallow radial cut (ae)", "Tool மீதான force குறையும்", 1.2)}''',
      body="Shank பிடிக்கும் நீளத்தைக் குறைக்க வேண்டாம்.", body_t=2.0),
 dict(s=17.0, e=22.8, tag="INTERVIEW  /  04", title="Less deflection?", tsize=80, sub="Say it in one line", ssize=50,
      svg=fig("INTERVIEW ANSWER", "SANDVIK p.89", orange=True) + code(40, 70, [
          [("Q: ", OR), ("HOW DO YOU REDUCE", "#E6F0F7")],
          [("   ", OR), ("END MILL DEFLECTION?", "#E6F0F7")],
          [("A: ", GRN), ("SHORTER OVERHANG, THEN", "#E6F0F7")],
          [("   ", GRN), ("LARGER Ø, SMALLER ae", "#E6F0F7")]], t0=0.2, dt=0.5, size=28, lh=60, w=698)
          + '<text class="m a" data-t="2.4" x="389" y="400" text-anchor="middle" style="font-size:26px">OVERHANG COUNTS AS L³</text>',
      body="Interview-ல்: \"முதலில் overhang-ஐக் குறைப்பேன்.\"", body_t=2.4),
 dict(s=22.8, e=28.2, tag="REMEMBER  /  05", title="10 mm less, half", tsize=80, sub="Overhang 50 → 40 mm", ssize=50,
      svg=fig("END MILL OVERHANG") + chip(40, 66, 214, "50 → 40", 0.1, OR, OR) + chip(282, 66, 214, "0.8³ = 0.51", 0.2)
          + chip(524, 66, 214, "HALF ✓", 0.3, GRN, GRN) + '''
<text class="w a" data-t="0.6" x="40" y="230" style="font-size:30px">"End mill-ஐத் தேவையான அளவு</text>
<text class="w a" data-t="0.6" x="40" y="276" style="font-size:30px"> மட்டும் வெளியே விடுங்கள்;</text>
<text class="w a" data-t="0.6" x="40" y="322" style="font-size:30px"> வளைவு குறையும்."</text>
<text class="m a" data-t="1.0" x="40" y="450" style="font-size:24px">SANDVIK C-2920:034 p.89 · SOLID-BAR MODEL</text>''',
      cta=True, cta_t=1.6),
])


# =====================================================================================================
# REEL 98: Stepped hole with two solid carbide drills - the larger diameter first, then the smaller.
# Target 28.2 s. CTA: SEND. Hook format: (2) countdown quiz. Options considered:
#   "Step hole: Ø14 or Ø8 first?" (countdown quiz; chosen: two sizes, both drills come down from frame 1, answer at 2.6 s,
#       explained in scene 2 and echoed in scene 5)
#   "Small drill first? Chipped edge" (cold-open - rejected: Reel 97 is the cold open)
#   "Why the big drill first?" (interview question - gives the answer away; kept as scene 4)
# Reel 61 covers the counterbore size for an M8 screw; this one is only the drilling order.
# Source (text layer read 24 Dec 2026, page not viewed as an image): Sandvik Coromant Technical Guide - Drilling (chapter E, PDF
#   25941073 bytes, SHA-256 60af89444ab821017a93b54a62b24e304bc5a839ab60d712de33146db80cfe5a)
#   p.E29 (stepped holes by drilling two holes): "Always start drilling the large diameter to assure centering of drill point and
#     avoid chipping of cutting edges. When drilling the small diameter with a CoroDrill Delta-C or a Coromant Delta drill, make
#     sure that the drill point angle is equal or smaller than the large drill to ensure that the point hits the workpiece
#     first." / "First larger diameter, then smaller."
#   p.E23: "It is not possible to enlarge existing holes by counterboring with a solid carbide or brazed drill, because no chip
#     breaking will take place."
# Drill Ø14 / Ø8 and 140 deg points are example values. The drilled step is a cone, not a flat seat (geometry of the point).
def step_target(cx, y):
    """Dashed outline of the stepped hole, 9 px/mm: O14 x 9 deep, 140 deg cone, O8 through."""
    return (f'<path d="M{cx - 63} {y}V{y + 81}L{cx - 36} {y + 91}V{y + 150}M{cx + 63} {y}V{y + 81}L{cx + 36} {y + 91}V{y + 150}" fill="none" '
            f'stroke="#fff" stroke-width="3" stroke-dasharray="9 7"/>')


H98 = dict(hook="Step hole: Ø14 or Ø8 first?", hsize=56, hook2="3 வினாடியில் பதில்?", h2size=44, s=0, e=4.4, svg=f'''
<text class="fig" x="24" y="44">STEPPED HOLE · SECTION</text><text class="fig" x="754" y="44" text-anchor="end" style="fill:{OR}">SOLID CARBIDE DRILLS</text>
<rect x="189" y="320" width="400" height="150" fill="#4D7DA3" fill-opacity="0.6" stroke="{LINE}" stroke-width="3"/>
{step_target(389, 320)}
<g class="move" data-t="0" data-d="2.2" data-dx="0" data-dy="50">{drill(98, 246, h=170, r=36)}{drill(658, 246, h=170, r=63)}</g>
<text x="98" y="350" text-anchor="middle" style="font:800 32px Inter" fill="#fff">A · Ø8</text><text x="684" y="350" text-anchor="middle" style="font:800 32px Inter" fill="#fff">B · Ø14</text>
<text class="count" data-t="0.2" data-n="3" data-step="0.8" x="389" y="250" text-anchor="middle" style="font:800 130px Inter" fill="{OR}">3</text>
<rect x="40" y="500" width="698" height="78" rx="16" fill="#123A57" stroke="{LINE}" stroke-width="2"/>
<text x="70" y="551" style="font:800 32px Inter" fill="#fff">A · Ø8 FIRST, THEN Ø14</text>
<rect x="40" y="596" width="698" height="78" rx="16" fill="#123A57" stroke="{LINE}" stroke-width="2"/>
<text x="70" y="647" style="font:800 32px Inter" fill="#fff">B · Ø14 FIRST, THEN Ø8</text>
<g class="a" data-t="2.6"><rect x="40" y="596" width="698" height="78" rx="16" fill="#12361F" stroke="{GRN}" stroke-width="4"/>
<text x="70" y="647" style="font:800 32px Inter" fill="{GRN}">B · Ø14 FIRST, THEN Ø8 ✓</text>
<text x="389" y="724" text-anchor="middle" style="font:700 24px Inter" fill="{LAB}">SANDVIK TECHNICAL GUIDE, DRILLING p.E29</text></g>''')

R98 = dict(id="98", slug="Step_Hole_Large_Drill_First", scenes=[
 H98,
 dict(s=4.4, e=11.4, tag="ANSWER  /  02", title="B: large Ø first", tsize=80, sub="Then the small drill", ssize=50,
      svg=fig("TWO SOLID CARBIDE DRILLS", "SANDVIK p.E29", orange=True) + f'''
<rect x="40" y="250" width="320" height="200" fill="#4D7DA3" fill-opacity="0.6" stroke="{LINE}" stroke-width="3"/>
<rect x="418" y="250" width="320" height="200" fill="#4D7DA3" fill-opacity="0.6" stroke="{LINE}" stroke-width="3"/>
<g class="move" data-t="0.2" data-d="1.4" data-dx="0" data-dy="104">{drill(200, 250, h=176, r=63)}</g>
<text x="60" y="110" style="font:800 30px Inter" fill="{OR}">1</text><text x="60" y="146" style="font:800 26px Inter" fill="#fff">Ø14</text>
<path d="M515 248V331L578 354L641 331V248Z" fill="{PANEL}" stroke="{LINE}" stroke-width="3"/>
<g class="a" data-t="1.6"><g class="move" data-t="1.9" data-d="1.4" data-dx="0" data-dy="104">{drill(578, 340, h=262, r=36)}</g>
<text x="438" y="110" style="font:800 30px Inter" fill="{OR}">2</text><text x="438" y="146" style="font:800 26px Inter" fill="#fff">Ø8</text></g>
<text class="m a" data-t="2.6" x="389" y="490" text-anchor="middle" style="font-size:24px">THE CONE CENTRES THE SMALL DRILL POINT</text>''',
      body="பெரிய drill விட்ட cone, சிறிய drill point-ஐ மையப்படுத்தும்.", body_t=2.4),
 dict(s=11.4, e=17.0, tag="CHECK  /  03", title="Point angle too", tsize=80, sub="Small ≤ large", ssize=50,
      svg=fig("STEPPED HOLE", "CHECKS", orange=True) + f'''
{checkrow(100, 1, "Small point angle ≤ large", "140° / 140°: point முதலில் தொடும்", 0.2)}
{checkrow(230, 2, "Flat seat on the drawing?", "Drill விடுவது cone; தனி tool தேவை", 0.7)}
{checkrow(360, 3, "Follow your drill's guide", "வேறு drill வகைக்கு வேறு முறை", 1.2)}''',
      body="Point முதலில் தொடாவிட்டால், cutting edge chip ஆகலாம்.", body_t=2.0),
 dict(s=17.0, e=22.8, tag="INTERVIEW  /  04", title="Why large first?", tsize=80, sub="Say it in one line", ssize=50,
      svg=fig("INTERVIEW ANSWER", "SANDVIK p.E29", orange=True) + code(40, 70, [
          [("Q: ", OR), ("STEP HOLE, TWO DRILLS:", "#E6F0F7")],
          [("   ", OR), ("WHY THE LARGE Ø FIRST?", "#E6F0F7")],
          [("A: ", GRN), ("IT CENTRES THE SMALL DRILL", "#E6F0F7")],
          [("   ", GRN), ("AND AVOIDS EDGE CHIPPING", "#E6F0F7")]], t0=0.2, dt=0.5, size=28, lh=60, w=698)
          + '<text class="m a" data-t="2.4" x="389" y="400" text-anchor="middle" style="font-size:26px">SOLID CARBIDE DRILLS</text>',
      body="Interview-ல்: \"முதலில் பெரிய Ø, பிறகு சிறிய Ø.\"", body_t=2.4),
 dict(s=22.8, e=28.2, tag="REMEMBER  /  05", title="Ø14, then Ø8", tsize=88, sub="Large first, then small", ssize=50,
      svg=fig("STEPPED HOLE") + chip(40, 66, 214, "1 · Ø14", 0.1, GRN, GRN) + chip(282, 66, 214, "2 · Ø8", 0.2, GRN, GRN)
          + chip(524, 66, 214, "ANGLE ≤", 0.3, OR, OR) + '''
<text class="w a" data-t="0.6" x="40" y="230" style="font-size:30px">"Step hole-க்கு முதலில் பெரிய</text>
<text class="w a" data-t="0.6" x="40" y="276" style="font-size:30px"> drill, பிறகு சிறிய drill;</text>
<text class="w a" data-t="0.6" x="40" y="322" style="font-size:30px"> point angle-ஐயும் பாருங்கள்."</text>
<text class="m a" data-t="1.0" x="40" y="450" style="font-size:24px">SANDVIK p.E29 · SOLID CARBIDE · SCHEMATIC</text>''',
      cta=True, cta_t=1.6, cta_icon="send", cta_text="நண்பருக்கு அனுப்புங்கள்."),
])

REELS = [R96, R97, R98]
