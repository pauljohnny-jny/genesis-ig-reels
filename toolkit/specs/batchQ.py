from gen import *


def box(x, y, w, h, stroke=LINE, sw=2, fill="#123A57", rx=12):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"/>'


def chip(x, y, w, lab, t, col="#fff", stroke=LINE):
    return (f'<g class="a" data-t="{t:.2f}">{box(x, y, w, 64, stroke, 3 if stroke != LINE else 2)}'
            f'<text x="{x + w/2:.0f}" y="{y + 43}" text-anchor="middle" style="font:700 26px Inter" fill="{col}">{esc(lab)}</text></g>')


def dial(cx, cy, r, needle_attrs, label_zero=True):
    """Schematic dial face (0.01 mm graduations, 100 per turn), needle drawn pointing up (zero) and rotated by needle_attrs."""
    ticks = "".join(
        f'<path d="M{cx} {cy - r + 6}V{cy - r + (22 if k % 10 == 0 else 13)}" stroke="#BFD6E8" stroke-width="{3 if k % 10 == 0 else 1.5}" transform="rotate({k*3.6:.1f} {cx} {cy})"/>'
        for k in range(100))
    import math
    nums = "".join(
        f'<text x="{cx + (r - 46) * math.sin(math.radians(a)):.0f}" y="{cy - (r - 46) * math.cos(math.radians(a)) + 7:.0f}" text-anchor="middle" style="font:600 20px Plex" fill="#fff">{n}</text>'
        for a, n in ((0, "0"), (72, "20"), (144, "40"), (-72, "20"), (-144, "40"))) if label_zero else ""
    return (f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="#0A2236" stroke="{LINE}" stroke-width="4"/>{ticks}{nums}'
            f'<g {needle_attrs}><path d="M{cx} {cy + 18}V{cy - r + 26}" stroke="{OR}" stroke-width="5" stroke-linecap="round"/></g>'
            f'<circle cx="{cx}" cy="{cy}" r="10" fill="{OR}"/>')


# =====================================================================================================
# REEL 48: Bore gauge – zero in the setting ring, read at the turning point. Target ~28 s. CTA: SAVE.
# Hook format: (1) cold-open demo. Options considered:
#   "Ø60 ring, Ø59.93?" (cold-open: the gauge rocks in the bore and the needle stops at its widest clockwise swing, −0.07, from
#       frame 1; chosen: specific numbers from the Mitutoyo manual example, answered in scene 3 and echoed in scene 5)
#   "Tilt-ல் படித்தால்?" (wrong vs right) / "Bore gauge zero எப்படி?" (interview question)
# Sources (read 30 Nov 2026):
#   Mitutoyo bore gage User's Manual (manual.mitutoyo.co.jp/download/pdf?id=171069&type=web), "3. Reference Point Setting":
#     "Be sure to set the reference point before measurement ... Even during continuous measurement, set the reference point as
#     often as possible." "1) ... Insert the bore gage into the reference gage (set ring or cylindrical master gage). Oscillate the
#     bore gage. The reference point is where the contact point is pushed deepest." Tips: "Turn the bezel when the indicator is a
#     dial gage." "insert the contact point/guide side first. After that, insert the anvil side while pressing the guide".
#     "4. Measurement Method": "Dirt on the workpiece may lead to an error." "Oscillate the bore gage and read the indicated value.
#     If the indicator is a dial gage, read the value when the needle swings widest clockwise." "Calculate the measured value by
#     adding the read value (difference) to the dimension of the reference gage." Figure example: 60.00 reference, 0.07 mm
#     difference, 59.93.
#   Mitutoyo Quick Guide to Measurement (E11003) p.17: "Insert the bore gage into the ring gage, vertically or horizontally swing
#     the bore gage, and set the point where the indicator reads the maximum value as the reference point."
#   Mitutoyo E12024 "Check Points for Measuring Instruments" p.6 Bore Gages: set the zero point before measurement; tilt the handle
#     so that the guides enter first, followed by the anvil.
#   Rocking tilt in the drawings is EXAGGERATED FOR VISIBILITY.
# REV 2 (30 Nov 2026, after ChatGPT CHANGES REQUIRED on rev e1d67672): Mitutoyo manual 99MAJ005A1 p.2 section 4 figure shows the
#   smaller-bore pointer 7 divisions (0.07 mm) CLOCKWISE of the ring zero, with bore difference −0.07 (60.00 → 59.93). The hook
#   sweep now peaks at +25.2° (7 × 3.6°) and the measurement dial points clockwise of zero; labels separate pointer direction
#   ('7 DIV. CLOCKWISE OF 0') from the signed diameter difference ('Ø DIFF −0.07', part − ring).
NEEDLE_HOOK = 'class="rock" data-mode="peak" data-off="-20" data-amp="45.2" data-per="1.2" data-stop="2.4" data-cx="590" data-cy="330"'

H48 = dict(hook="Ø60 ring, Ø59.93?", hsize=88, hook2="Swing செய்து படியுங்கள்", h2size=50, s=0, e=4.2, svg=f'''
<text class="fig" x="24" y="44">BORE GAUGE IN PART · SCHEMATIC</text><text class="fig" x="754" y="44" text-anchor="end" style="fill:{OR}">MITUTOYO EXAMPLE</text>
<rect x="40" y="170" width="60" height="420" fill="{STEEL}" stroke="{LINE}" stroke-width="2.5"/>
<rect x="340" y="170" width="60" height="420" fill="{STEEL}" stroke="{LINE}" stroke-width="2.5"/>
<text x="220" y="630" text-anchor="middle" style="font:600 24px Plex" fill="#BFD6E8">BORE</text>
<g class="rock" data-amp="7" data-per="1.2" data-stop="2.4" data-cx="220" data-cy="470">
<path d="M220 470V110" stroke="#9DB9D0" stroke-width="16" stroke-linecap="round"/>
<rect x="100" y="452" width="240" height="36" rx="10" fill="#6C93B4" stroke="{LINE}" stroke-width="2.5"/>
<circle cx="104" cy="470" r="10" fill="#fff"/><circle cx="336" cy="470" r="10" fill="{OR}"/></g>
<text x="220" y="95" text-anchor="middle" style="font:600 20px Plex" fill="#7FA6C4">ROCK</text>
{dial(590, 330, 150, NEEDLE_HOOK)}
<text x="590" y="530" text-anchor="middle" style="font:600 22px Plex" fill="#BFD6E8">ZERO SET IN Ø60.00 RING</text>
<g class="a" data-t="2.5"><rect x="420" y="552" width="340" height="104" rx="14" fill="{PANEL}" stroke="{OR}" stroke-width="4"/>
<text x="590" y="588" text-anchor="middle" style="font:600 20px Plex" fill="#BFD6E8">7 DIV. CLOCKWISE OF 0</text>
<text x="590" y="634" text-anchor="middle" style="font:800 32px Inter" fill="{OR}">Ø DIFF −0.07</text></g>
<text class="a" data-t="2.7" x="389" y="706" text-anchor="middle" style="font:700 28px Inter" fill="#fff">WIDEST CLOCKWISE SWING</text>
<text x="24" y="742" style="font:400 18px Plex" fill="#7FA6C4">TILT EXAGGERATED FOR VISIBILITY</text>''')

R48 = dict(id="48", slug="Bore_Gauge_Zero_and_Read", scenes=[
 H48,
 dict(s=4.2, e=11.2, tag="ZERO  /  02", title="Zero in the ring", tsize=80, sub="Deepest point = 0.", ssize=50,
      svg=fig("Ø60.00 SETTING RING · SCHEMATIC", "MITUTOYO MANUAL", orange=True) + f'''
<circle cx="200" cy="280" r="160" fill="none" stroke="{STEEL}" stroke-width="44"/>
<text x="200" y="100" text-anchor="middle" style="font:600 20px Plex" fill="#BFD6E8">SET RING Ø60.00</text>
<g class="rock" data-amp="8" data-per="1.4" data-stop="2.8" data-cx="200" data-cy="280">
<rect x="62" y="266" width="276" height="28" rx="8" fill="#6C93B4" stroke="{LINE}" stroke-width="2"/>
<circle cx="64" cy="280" r="9" fill="#fff"/><circle cx="336" cy="280" r="9" fill="{OR}"/></g>
<text x="200" y="490" text-anchor="middle" style="font:400 18px Plex" fill="#7FA6C4">TILT EXAGGERATED</text>
<g class="a" data-t="0.3"><circle cx="440" cy="120" r="32" fill="{OR}"/><text x="440" y="132" text-anchor="middle" style="font:700 34px Inter" fill="{PANEL}">1</text>
<text x="490" y="114" style="font:700 30px Inter" fill="#fff">GUIDE SIDE IN</text><text x="490" y="154" class="ta" style="font-size:26px">Guide முதலில்</text></g>
<g class="a" data-t="0.8"><circle cx="440" cy="250" r="32" fill="{OR}"/><text x="440" y="262" text-anchor="middle" style="font:700 34px Inter" fill="{PANEL}">2</text>
<text x="490" y="244" style="font:700 30px Inter" fill="#fff">OSCILLATE</text><text x="490" y="284" class="ta" style="font-size:26px">ஆட்டுங்கள்</text></g>
<g class="a" data-t="1.3"><circle cx="440" cy="380" r="32" fill="{OR}"/><text x="440" y="392" text-anchor="middle" style="font:700 34px Inter" fill="{PANEL}">3</text>
<text x="490" y="374" style="font:700 30px Inter" fill="#fff">DEEPEST = 0</text><text x="490" y="414" class="ta" style="font-size:26px">Bezel → 0</text></g>''',
      body="Set ring-ல் swing செய்து, contact மிக ஆழமாக அழுந்தும் இடத்தை reference (0) ஆக்குங்கள்.", body_t=1.8),
 dict(s=11.2, e=17.0, tag="MEASURE  /  03", title="60.00 + (−0.07)", tsize=80, sub="= Ø59.93 mm", ssize=50,
      svg=fig("READ IN THE PART", "MITUTOYO MANUAL EXAMPLE", orange=True)
          + dial(170, 260, 140, 'transform="rotate(25.2 170 260)"') + f'''
<text x="170" y="440" text-anchor="middle" style="font:600 20px Plex" fill="#BFD6E8">WIDEST CLOCKWISE:</text>
<text x="170" y="468" text-anchor="middle" style="font:600 20px Plex" fill="#BFD6E8">7 DIV. PAST 0</text>
<g class="a" data-t="0.3">{box(350, 80, 390, 84)}<text x="372" y="133" style="font:600 26px Plex" fill="#BFD6E8">RING</text>
<text x="718" y="135" text-anchor="end" style="font:800 36px Inter" fill="#fff">60.00</text></g>
<g class="a" data-t="0.7">{box(350, 184, 390, 84)}<text x="372" y="237" style="font:600 26px Plex" fill="#BFD6E8">Ø DIFF</text>
<text x="718" y="239" text-anchor="end" style="font:800 36px Inter" fill="{OR}">−0.07</text></g>
<g class="a" data-t="1.1">{box(350, 288, 390, 96, GRN, 4)}<text x="372" y="347" style="font:600 26px Plex" fill="#BFD6E8">BORE</text>
<text x="718" y="351" text-anchor="end" style="font:800 42px Inter" fill="{GRN}">Ø59.93</text></g>
<text class="m a" data-t="1.4" x="545" y="430" text-anchor="middle" style="font-size:20px">BORE = RING + Ø DIFFERENCE</text>
<text class="m a" data-t="1.4" x="545" y="462" text-anchor="middle" style="font-size:20px">(PART − RING) · mm</text>''',
      body="Part-லும் swing செய்து, needle மிக அதிகமாக clockwise போகும் இடத்தில் படியுங்கள்.", body_t=1.7),
 dict(s=17.0, e=22.8, tag="CHECK  /  04", title="Three checks", tsize=80, sub="Mitutoyo manual-படி.", ssize=50,
      svg=fig("BEFORE EVERY READING") + '<path d="M30 190H748M30 330H748" stroke="#2E5878" stroke-width="2"/>'
          + checkrow(115, 1, "CLEAN RING + PART", "Dirt இருந்தால் அளவு பிழை", 0.2)
          + checkrow(255, 2, "GUIDE SIDE FIRST", "பிறகு anvil பக்கம், guide-ஐ அழுத்தி", 0.7)
          + checkrow(395, 3, "RE-ZERO OFTEN", "தொடர் அளவீட்டிலும் ring-ல் மீண்டும்", 1.2),
      body="Tilt-ல் படித்தால் உண்மையான Ø கிடைக்காது.", body_t=1.7),
 dict(s=22.8, e=28.2, tag="REMEMBER  /  05", title="Interview answer", tsize=72, sub="Ring-ல் zero, part-ல் swing.", ssize=46,
      svg=fig("HOW TO ANSWER") + chip(40, 66, 330, "ZERO: DEEPEST", 0.1, OR, OR) + chip(408, 66, 330, "READ: WIDEST CW", 0.3, GRN, GRN) + '''
<text class="w a" data-t="0.6" x="40" y="230" style="font-size:30px">"Ring-ல் deepest point-ல் zero;</text>
<text class="w a" data-t="0.6" x="40" y="276" style="font-size:30px"> part-ல் turning point-ல் படிப்பேன்."</text>
<text class="mo a" data-t="1.0" x="40" y="370" style="font-size:30px">60.00 + (−0.07) = Ø59.93 mm</text>
<text class="m a" data-t="1.2" x="40" y="450" style="font-size:22px">MITUTOYO BORE GAGE MANUAL · SCHEMATIC</text>''',
      cta=True, cta_t=1.6),
])


# =====================================================================================================
# REEL 49: Spot drill angle vs drill point angle. Target ~28 s. CTA: SAVE.
# Hook format: (2) countdown quiz. Options considered:
#   "118° drill: spot = ?" (quiz 90° / 118° / 120°, 3-2-1 from frame 1; chosen: specific angles, answered in scene 2 and echoed
#       in scene 5)
#   "90° spot, 118° drill?" (cold-open: corners hit first) / "Spot angle எவ்வளவு?" (interview question)
# Source (read 30 Nov 2026): ISCAR Drilling Handbook p.188 (iscar.com/Catalogs/Publication/english_1/Drilling_Handbook/...
#   /page188.html): "Proper Spot Angle – spot hole angle > drill point angle"; "Acceptable Spot Angles – spot hole angle = drill
#   point angle"; "Improper Spot Angles – spot hole angle < drill point angle"; "the spot drill should have a slightly larger point
#   angle than the drill used"; "If the angle of the spot hole is smaller than the drill point angle, then the drill can be damaged
#   due to shock loading when the outer portion of its cutting surface contacts the workpiece before the drill chisel edge";
#   "Using a spot hole angle equal to the drill point angle is acceptable, but far from optimal."
#   120° for a 118° drill is an example of "slightly larger", not an ISCAR number. Cone drawings are schematic.
def cone(cx, top, ang, w, col):
    import math
    h = (w / 2) / math.tan(math.radians(ang / 2))
    return f'<path d="M{cx - w/2:.0f} {top}L{cx} {top + h:.0f}L{cx + w/2:.0f} {top}" fill="none" stroke="{col}" stroke-width="4"/>'


H49 = dict(hook="118° drill: spot = ?", hsize=86, hook2="3…2…1 · ISCAR rule", h2size=50, s=0, e=4.2, svg=f'''
<text class="fig" x="24" y="44">SPOT DRILL · QUICK CHECK</text><text class="fig" x="754" y="44" text-anchor="end" style="fill:{OR}">DRILL POINT 118°</text>
<g class="move" data-t="0" data-d="1.4" data-dx="0" data-dy="20">
<rect x="349" y="70" width="80" height="120" fill="#9DB9D0" stroke="{LINE}" stroke-width="2.5"/>
<path d="M349 190L389 214L429 190Z" fill="#9DB9D0" stroke="{LINE}" stroke-width="2.5"/>
<text x="460" y="150" style="font:700 26px Inter" fill="#fff">118°</text></g>
<circle class="until" data-end="3.0" cx="389" cy="340" r="80" fill="none" stroke="#2E5878" stroke-width="14"/>
<circle class="draw" data-t="0" data-d="3.0" data-lin="1" data-hide="1" pathLength="1" cx="389" cy="340" r="80" fill="none" stroke="{OR}" stroke-width="14" transform="rotate(-90 389 340)"/>
<text class="count" data-t="0" data-n="3" x="389" y="372" text-anchor="middle" style="font:800 88px Inter" fill="#fff">3</text>
<g style="font:700 44px Inter" fill="#fff">
<rect x="40" y="480" width="210" height="120" rx="18" fill="#123A57" stroke="{LINE}" stroke-width="3"/><text x="145" y="556" text-anchor="middle">90°</text>
<rect x="284" y="480" width="210" height="120" rx="18" fill="#123A57" stroke="{LINE}" stroke-width="3"/><text x="389" y="556" text-anchor="middle">118°</text>
<rect x="528" y="480" width="210" height="120" rx="18" fill="#123A57" stroke="{LINE}" stroke-width="3"/><text x="633" y="556" text-anchor="middle">120°</text></g>
<text x="389" y="690" text-anchor="middle" style="font:600 30px Inter" fill="#9FC3DD">ANSWER IN THIS REEL</text>''')


def rule_row(y, ang, verdict, rule, col, t):
    return (f'<g class="a" data-t="{t:.2f}">{box(40, y, 698, 100, col, 3)}'
            f'<text x="70" y="{y + 64}" style="font:800 44px Inter" fill="{col}">{ang}</text>'
            f'<text x="230" y="{y + 46}" style="font:800 30px Inter" fill="#fff">{esc(verdict)}</text>'
            f'<text x="230" y="{y + 82}" style="font:600 22px Plex" fill="#BFD6E8">{esc(rule)}</text></g>')


R49 = dict(id="49", slug="Spot_Drill_Angle", scenes=[
 H49,
 dict(s=4.2, e=11.2, tag="ANSWER  /  02", title="120° spot", tsize=80, sub="சற்று பெரிய angle.", ssize=50,
      svg=fig("ISCAR DRILLING HANDBOOK", "118° DRILL", orange=True)
          + rule_row(70, "120°", "PROPER", "SPOT ANGLE > DRILL POINT", GRN, 0.2)
          + rule_row(190, "118°", "ACCEPTABLE", "EQUAL · FAR FROM OPTIMAL", OR, 0.6)
          + rule_row(310, "90°", "IMPROPER", "SPOT ANGLE < DRILL POINT", RED, 1.0)
          + '<text class="m a" data-t="1.3" x="389" y="470" text-anchor="middle" style="font-size:20px">120° = EXAMPLE OF "SLIGHTLY LARGER"</text>',
      body="ISCAR: spot drill angle, drill point angle-ஐ விட சற்று பெரியதாக இருக்க வேண்டும்.", body_t=1.7),
 dict(s=11.2, e=17.0, tag="WHY  /  03", title="Centre first", tsize=80, sub="Chisel edge முதலில்.", ssize=50,
      svg=fig("SIDE VIEW · SCHEMATIC", "ANGLES EXAGGERATED", orange=True) + f'''
<g class="a" data-t="0.2"><text x="200" y="90" text-anchor="middle" style="font:700 26px Inter" fill="{RED}">90° SPOT</text>
{cone(200, 300, 90, 220, "#7FA6C4")}
<g class="move" data-t="0.4" data-d="1.0" data-dx="0" data-dy="40"><rect x="142" y="120" width="116" height="110" fill="#9DB9D0" stroke="{LINE}" stroke-width="2"/>
<path d="M142 230L200 265L258 230Z" fill="#9DB9D0" stroke="{LINE}" stroke-width="2"/></g>
<circle class="a" data-t="1.4" cx="142" cy="270" r="14" fill="none" stroke="{RED}" stroke-width="4"/><circle class="a" data-t="1.4" cx="258" cy="270" r="14" fill="none" stroke="{RED}" stroke-width="4"/>
<text class="a" data-t="1.5" x="200" y="460" text-anchor="middle" style="font:700 24px Inter" fill="{RED}">CORNERS HIT FIRST</text>
<text class="a" data-t="1.5" x="200" y="492" text-anchor="middle" style="font:600 20px Plex" fill="#BFD6E8">SHOCK LOAD</text></g>
<g class="a" data-t="0.2"><text x="578" y="90" text-anchor="middle" style="font:700 26px Inter" fill="{GRN}">120° SPOT</text>
{cone(578, 300, 120, 220, "#7FA6C4")}
<g class="move" data-t="0.4" data-d="1.0" data-dx="0" data-dy="58"><rect x="520" y="120" width="116" height="110" fill="#9DB9D0" stroke="{LINE}" stroke-width="2"/>
<path d="M520 230L578 265L636 230Z" fill="#9DB9D0" stroke="{LINE}" stroke-width="2"/></g>
<circle class="a" data-t="1.4" cx="578" cy="323" r="14" fill="none" stroke="{GRN}" stroke-width="4"/>
<text class="a" data-t="1.5" x="578" y="460" text-anchor="middle" style="font:700 24px Inter" fill="{GRN}">CENTRE TOUCHES FIRST</text>
<text class="a" data-t="1.5" x="578" y="492" text-anchor="middle" style="font:600 20px Plex" fill="#BFD6E8">118° DRILL</text></g>''',
      body="Spot angle சிறியது என்றால் வெளி cutting edge முதலில் தொடும் – drill சேதமடையலாம்.", body_t=1.7),
 dict(s=17.0, e=22.8, tag="CHECK  /  04", title="Before you spot", tsize=80, sub="மூன்று check.", ssize=50,
      svg=fig("SETUP SHEET + TOOL") + '<path d="M30 190H748M30 330H748" stroke="#2E5878" stroke-width="2"/>'
          + checkrow(115, 1, "READ DRILL POINT°", "Drill catalogue / tool data-வில்", 0.2)
          + checkrow(255, 2, "SPOT ° > DRILL °", "சற்று பெரியது = proper", 0.7)
          + checkrow(395, 3, "EQUAL = ACCEPTABLE", "ஆனால் optimal அல்ல (ISCAR)", 1.2),
      body="Spot tool-ன் angle-ஐ ஊகிக்காமல் tool data-வில் பாருங்கள்.", body_t=1.7),
 dict(s=22.8, e=28.2, tag="REMEMBER  /  05", title="Interview answer", tsize=72, sub="118° drill → 120° spot.", ssize=48,
      svg=fig("HOW TO ANSWER") + chip(40, 66, 214, "> PROPER", 0.1, GRN, GRN) + chip(282, 66, 214, "= ACCEPTABLE", 0.2, OR, OR)
          + chip(524, 66, 214, "< IMPROPER", 0.3, RED, RED) + '''
<text class="w a" data-t="0.6" x="40" y="230" style="font-size:30px">"Spot angle, drill point angle-ஐ</text>
<text class="w a" data-t="0.6" x="40" y="276" style="font-size:30px"> விட சற்று பெரியது: 118° → 120°."</text>
<text class="m a" data-t="1.0" x="40" y="450" style="font-size:22px">ISCAR DRILLING HANDBOOK · SCHEMATIC</text>''',
      cta=True, cta_t=1.6),
])

REELS = [R48, R49]
