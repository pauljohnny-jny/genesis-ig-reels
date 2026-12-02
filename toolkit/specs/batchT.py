from gen import *

SEND = "நண்பருக்கு அனுப்புங்கள்."


def box(x, y, w, h, stroke=LINE, sw=2, fill="#123A57", rx=12):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"/>'


def chip(x, y, w, lab, t, col="#fff", stroke=LINE):
    return (f'<g class="a" data-t="{t:.2f}">{box(x, y, w, 64, stroke, 3 if stroke != LINE else 2)}'
            f'<text x="{x + w/2:.0f}" y="{y + 43}" text-anchor="middle" style="font:700 26px Inter" fill="{col}">{esc(lab)}</text></g>')


# =====================================================================================================
# REEL 54: Thread milling vs tapping – when each fits. Target ~28 s. CTA: SAVE.
# Hook format: (4) verbatim interview question. Options considered:
#   "Tap or thread mill?" (interview question; chosen: a tap feeding into one hole and a thread mill orbiting in another from
#       frame 1, answered in scene 2 with Sandvik's "first choice when" list and echoed in scene 5)
#   "M12 × 1.5, M16 × 1.5: 1 tool?" (countdown quiz) / "Tap உடைந்தால்?" (cold-open demo)
# Source (read 2 Dec 2026): Sandvik Coromant "Threading – Application guide" C-2920-031
#   (cdn.sandvik.coromant.com/files/sitecollectiondocuments/downloads/global/technical%20guides/en-gb/c-2920-031.pdf):
#   p.9 "thread turning, thread milling and thread tapping are common threading techniques"; "The design of component and machine
#     tool are the main factors when deciding which technique to use".
#   p.35 "thread milling ... offers an advantageous alternative to thread tapping. Thread milling should always be the
#     application of choice when: Machining asymmetric/non-rotating components; Machining materials causing chip breaking and chip
#     evacuation problems; Machining tough materials creating high cutting forces; Machining against a shoulder or close to the
#     bottom of a blind hole; Machining thin-walled components; Component set-ups are unstable; You need to minimize tool
#     inventory; You do not want to risk tap breakage on expensive parts – as thread mills can always be removed from the component
#     totally. Thread milling requires a machine tool capable of simultaneous movement in the X, Y and Z-axis direction."
#   p.36 "One thread mill tool covers different diameters"; "Easier to remove a broken tool from the component"; figure: "Separate
#     tap needed for each hole" / "One thread mill for all holes".
#   p.37 "a thread mill can achieve full-bottom threading in a blind hole with no extra drill depth required".
#   p.70 CoroMill Plura: "produce different threads of the same pitch with one tool".
#   The M12 × 1.5 / M16 × 1.5 pair is an illustrative same-pitch example (check the thread mill's catalogue range). Schematic.
def hole(cx, cy, r=70):
    return (f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="#0A2236" stroke="{LINE}" stroke-width="3"/>'
            f'<circle cx="{cx}" cy="{cy}" r="{r - 10}" fill="none" stroke="#7FA6C4" stroke-width="2" stroke-dasharray="6 6"/>')


H54 = dict(hook="Tap or thread mill?", hsize=80, hook2="Interview: எப்போது எது?", h2size=46, s=0, e=4.2, svg=f'''
<text class="fig" x="24" y="44">TOP VIEW · SCHEMATIC</text><text class="fig" x="754" y="44" text-anchor="end" style="fill:{OR}">SANDVIK GUIDE</text>
<text x="200" y="120" text-anchor="middle" style="font:800 32px Inter" fill="#fff">TAP</text>
<text x="578" y="120" text-anchor="middle" style="font:800 32px Inter" fill="{OR}">THREAD MILL</text>
{hole(200, 300)}{hole(578, 300)}
<g class="pulse" data-t="0"><circle cx="200" cy="300" r="52" fill="{STEEL}" stroke="#fff" stroke-width="3"/>
<path d="M200 252V348M152 300H248" stroke="#fff" stroke-width="2"/></g>
<g class="spin" data-cx="578" data-cy="300" data-r="2"><circle cx="578" cy="270" r="28" fill="{OR}" stroke="#fff" stroke-width="3"/></g>
<circle class="draw" data-t="0" data-d="1.5" pathLength="1" cx="578" cy="300" r="30" fill="none" stroke="{OR}" stroke-width="3"/>
<text x="200" y="430" text-anchor="middle" style="font:600 22px Plex" fill="#BFD6E8">TOOL = THREAD SIZE</text>
<text x="578" y="430" text-anchor="middle" style="font:600 22px Plex" fill="#BFD6E8">ORBIT: X + Y + Z</text>
{chip(40, 520, 330, "M12 × 1.5 → ?", 0.0)}{chip(408, 520, 330, "M16 × 1.5 → ?", 0.0)}
<text class="m a" data-t="2.0" x="389" y="680" text-anchor="middle" style="font-size:22px">ANSWER IN THIS REEL · SCHEMATIC</text>''')

R54 = dict(id="54", slug="Thread_Milling_vs_Tapping", scenes=[
 H54,
 dict(s=4.2, e=11.2, tag="ANSWER  /  02", title="Thread mill first when", tsize=66, sub="Sandvik பட்டியல்", ssize=50,
      svg=fig("SANDVIK C-2920-031 · p.35", "FIRST CHOICE", orange=True) + '<path d="M30 190H748M30 330H748" stroke="#2E5878" stroke-width="2"/>'
          + checkrow(115, 1, "TOUGH OR LONG-CHIP MATERIAL", "அதிக force / chip பிரச்சினை", 0.2)
          + checkrow(255, 2, "NEAR BLIND-HOLE BOTTOM", "Shoulder அல்லது hole அடி அருகில்", 0.7)
          + checkrow(395, 3, "COSTLY PART · THIN WALL", "Tap உடையும் risk வேண்டாம்", 1.2),
      body="இந்த நிலைகளில் Sandvik-படி thread milling first choice; மற்ற இடங்களில் tapping-ம் பொதுவான முறை.", body_t=1.8),
 dict(s=11.2, e=17.0, tag="CHECK  /  03", title="Same pitch, 1 tool", tsize=74, sub="Tap: size-க்கு ஒன்று.", ssize=46,
      svg=fig("EXAMPLE · SAME PITCH 1.5 mm", "SANDVIK p.36", orange=True) + f'''
<g class="a" data-t="0.2">{box(40, 70, 338, 230, LINE, 2)}<text x="209" y="118" text-anchor="middle" style="font:800 30px Inter" fill="#fff">TAPS</text>
<text x="209" y="172" text-anchor="middle" style="font:600 24px Plex" fill="#BFD6E8">M12 × 1.5 → TAP 1</text>
<text x="209" y="214" text-anchor="middle" style="font:600 24px Plex" fill="#BFD6E8">M16 × 1.5 → TAP 2</text>
<text x="209" y="270" text-anchor="middle" style="font:800 30px Inter" fill="#fff">= 2 TOOLS</text></g>
<g class="a" data-t="0.7">{box(400, 70, 338, 230, OR, 3)}<text x="569" y="118" text-anchor="middle" style="font:800 30px Inter" fill="{OR}">THREAD MILL</text>
<text x="569" y="172" text-anchor="middle" style="font:600 24px Plex" fill="#BFD6E8">M12 × 1.5 ✓</text>
<text x="569" y="214" text-anchor="middle" style="font:600 24px Plex" fill="#BFD6E8">M16 × 1.5 ✓</text>
<text x="569" y="270" text-anchor="middle" style="font:800 30px Inter" fill="{GRN}">= 1 TOOL</text></g>
<g class="a" data-t="1.2">{box(40, 330, 698, 96, OR, 3)}<text x="389" y="372" text-anchor="middle" style="font:800 26px Inter" fill="{OR}">MACHINE MUST MOVE X, Y, Z TOGETHER</text>
<text x="389" y="408" text-anchor="middle" style="font:600 22px Plex" fill="#fff">HELICAL PATH · CNC MACHINING CENTRE</text></g>
<text class="m a" data-t="1.5" x="389" y="480" text-anchor="middle" style="font-size:20px">EXAMPLE SIZES · CHECK THE TOOL'S CATALOGUE RANGE</text>''',
      body="ஒரே pitch உள்ள பல Ø-களுக்கு ஒரு thread mill; tap-க்கு ஒவ்வொரு size-க்கும் தனி tool.", body_t=1.7),
 dict(s=17.0, e=22.8, tag="WHY  /  04", title="Thread mill extras", tsize=74, sub="Sandvik p.35–37", ssize=50,
      svg=fig("SANDVIK C-2920-031") + '<path d="M30 190H748M30 330H748" stroke="#2E5878" stroke-width="2"/>'
          + checkrow(115, 1, "BROKEN TOOL COMES OUT", "Part-ல் இருந்து எளிதாக எடுக்கலாம்", 0.2)
          + checkrow(255, 2, "FULL THREAD TO THE BOTTOM", "கூடுதல் drill depth தேவையில்லை", 0.7)
          + checkrow(395, 3, "SIZE BY RADIUS OFFSET", "Tolerance-ஐ offset-ல் சரிசெய்யலாம்", 1.2),
      body="Program-ல் radius correction இருந்தால் thread size-ஐ offset மூலம் சரிசெய்யலாம் (Sandvik).", body_t=1.7),
 dict(s=22.8, e=28.2, tag="REMEMBER  /  05", title="Interview answer", tsize=72, sub="நிலையைப் பார்த்துத் தேர்வு", ssize=48,
      svg=fig("HOW TO ANSWER") + chip(40, 66, 214, "TOUGH / CHIPS", 0.1, OR, OR) + chip(282, 66, 214, "BLIND BOTTOM", 0.2, OR, OR)
          + chip(524, 66, 214, "COSTLY PART", 0.3, OR, OR) + '''
<text class="w a" data-t="0.6" x="40" y="230" style="font-size:30px">"இந்த நிலைகளில் thread mill;</text>
<text class="w a" data-t="0.6" x="40" y="276" style="font-size:30px"> machine X, Y, Z சேர்ந்து நகர வேண்டும்."</text>
<text class="m a" data-t="1.0" x="40" y="450" style="font-size:22px">SANDVIK THREADING GUIDE · SCHEMATIC</text>''',
      cta=True, cta_t=1.6),
])


# =====================================================================================================
# REEL 55: 25–50 mm micrometer: the reference check reads 25.00 on the setting standard, not 0.00. Target ~28 s. CTA: SAVE.
# Hook format: (3) wrong vs right. Options considered:
#   "25–50 mic: 0.00?" (wrong vs right: the wrong value 0.00 is struck out at frame 1, then 25.00 on the 25 mm standard; chosen:
#       specific number, answered in scene 2 and echoed in scene 5)
#   "25–50 mic zero: 3-2-1" (countdown quiz) / "25–50 mic-ஐ எப்படி zero செய்வீர்கள்?" (interview question)
# Sources (read 2 Dec 2026):
#   Mitutoyo catalogue "Micrometers" B section (mitutoyo.com/webfoo/wp-content/uploads/B_section.pdf) p.6: outside micrometers
#     supplied "With a standard bar except for 0-25mm/0-1" model".
#   Mitutoyo "Check Points for Measuring Instruments" E12024 (mitutoyo.com/Images/E12024_Check_Points_for_Measuring_Instruments.pdf)
#     p.7 (outside micrometer): "Slowly bring the measuring faces into contact and rotate the ratchet stop (1.5 to 2 turns) to apply
#     constant pressure 3 to 5 times for a zero-point check*" "* Only for 0-25mm range micrometers." "If the zero point is off,
#     reset by rotating the sleeve with the wrench". "regularly check (and if necessary adjust) the zero point to allow for thermal
#     expansion".
#   Mitutoyo user's manual 99MAA031M (outside micrometer, 0.01 mm; figure shows a 25 mm standard for the > 25–50 mm range):
#     "Thermally stabilize the instrument sufficiently at room temperature"; "Wipe oil and dust off the both measuring faces and
#     master gage"; "Perform reference point setting and measurement in the same posture"; "Use a constant force device like a
#     ratchet stop"; "Use a master gage like a setting standard which is periodically calibrated."
#   Reading example (0.01 mm graduation): sleeve 32 mm + thimble 0.37 mm = 32.37 mm (illustrative). Drawing schematic.
def mic(dx=0):
    """Outside micrometer, schematic side view: C-frame, anvil (left), spindle + sleeve + thimble (right, offset dx)."""
    return (f'<path d="M110 360V250Q110 160 200 160H540Q630 160 630 250V330" fill="none" stroke="#6C93B4" stroke-width="36"/>'
            f'<rect x="92" y="330" width="60" height="70" fill="#9DB9D0" stroke="{LINE}" stroke-width="2.5"/>'
            f'<g class="move" data-t="0" data-d="1.0" data-dx="{dx}"><rect x="450" y="345" width="110" height="40" fill="#9DB9D0" stroke="{LINE}" stroke-width="2.5"/></g>'
            f'<rect x="530" y="330" width="120" height="70" fill="#6C93B4" stroke="{LINE}" stroke-width="2.5"/>'
            f'<rect x="650" y="322" width="100" height="86" rx="8" fill="{STEEL}" stroke="{LINE}" stroke-width="2.5"/>')


STD = f'<rect x="152" y="352" width="268" height="26" rx="4" fill="#C9A26B" stroke="{LINE}" stroke-width="2"/>'

H55 = dict(hook="25–50 mic: 0.00?", hsize=84, hook2="தவறு! Standard-ல் 25.00", h2size=52, s=0, e=4.2, flash_t=1.0, svg=f'''
<text class="fig" x="24" y="44">OUTSIDE MICROMETER · SCHEMATIC</text><text class="fig" x="754" y="44" text-anchor="end" style="fill:{OR}">MITUTOYO</text>
{mic(-30)}
{STD}
<text x="286" y="440" text-anchor="middle" style="font:700 24px Inter" fill="#C9A26B">25 mm SETTING STANDARD</text>
<g>{box(60, 500, 300, 120, RED, 3)}<text x="210" y="580" text-anchor="middle" style="font:800 60px Inter" fill="{RED}">0.00</text>
<path d="M90 520L330 600" stroke="{RED}" stroke-width="6"/></g>
<g class="a" data-t="1.2">{box(418, 500, 300, 120, GRN, 3)}<text x="568" y="580" text-anchor="middle" style="font:800 60px Inter" fill="{GRN}">25.00</text></g>
<text class="a" data-t="1.5" x="389" y="690" text-anchor="middle" style="font:800 34px Inter" fill="{GRN}">READ THE STANDARD'S SIZE</text>''')

R55 = dict(id="55", slug="Micrometer_25_50_Setting_Standard", scenes=[
 H55,
 dict(s=4.2, e=11.2, tag="ANSWER  /  02", title="Check on the standard", tsize=70, sub="Faces மூடி zero: 0–25 மட்டும்.", ssize=46,
      svg=fig("25–50 mm · 0.01 mm GRADUATION", "E12024", orange=True) + f'''
<g transform="translate(0 -80)">{mic(-30)}{STD}</g>
<g class="a" data-t="0.8">{box(40, 345, 214, 84, LINE, 2)}<text x="147" y="382" text-anchor="middle" style="font:700 24px Inter" fill="#fff">1 CLEAN</text>
<text x="147" y="415" text-anchor="middle" style="font:600 20px Plex" fill="#BFD6E8">FACES + STANDARD</text></g>
<g class="a" data-t="1.0">{box(282, 345, 214, 84, OR, 3)}<text x="389" y="382" text-anchor="middle" style="font:700 24px Inter" fill="{OR}">2 RATCHET</text>
<text x="389" y="415" text-anchor="middle" style="font:600 20px Plex" fill="#BFD6E8">CONSTANT FORCE</text></g>
<g class="a" data-t="1.2">{box(524, 345, 214, 84, GRN, 3)}<text x="631" y="382" text-anchor="middle" style="font:700 24px Inter" fill="{GRN}">3 READ 25.00</text>
<text x="631" y="415" text-anchor="middle" style="font:600 20px Plex" fill="#BFD6E8">= STANDARD SIZE</text></g>
<text class="m a" data-t="1.4" x="389" y="480" text-anchor="middle" style="font-size:20px">MITUTOYO E12024 p.7 · 99MAA031M</text>''',
      body="25–50 mm mic-ல் anvil-ம் spindle-ம் தொடாது; 25 mm setting standard வைத்து 25.00 படிக்க வேண்டும்.", body_t=1.7),
 dict(s=11.2, e=17.0, tag="CHECK  /  03", title="Then read the part", tsize=74, sub="Sleeve + thimble", ssize=50,
      svg=fig("WORKED READING · mm", "EXAMPLE VALUES", orange=True) + f'''
<g class="a" data-t="0.1">{box(40, 66, 698, 110, LINE, 2)}<text x="66" y="112" style="font:700 26px Inter" fill="#fff">STANDARD READS 25.01?</text>
<text x="66" y="154" style="font:600 22px Plex" fill="#BFD6E8">REFERENCE OFF → ADJUST FIRST (MAKER'S MANUAL)</text></g>{cross(690, 120, 0.4)}
<g class="a" data-t="0.8">{box(40, 200, 698, 150, GRN, 3)}<text x="66" y="246" style="font:700 26px Inter" fill="#fff">STANDARD = 25.00 → MEASURE PART</text>
<text x="66" y="292" class="mo" style="font-size:28px;fill:{OR}">SLEEVE 32 + THIMBLE 0.37</text>
<text x="66" y="332" class="mo" style="font-size:28px;fill:#fff">= 32.37 mm</text></g>{tick(690, 290, 1.1)}
<text class="m a" data-t="1.4" x="389" y="420" text-anchor="middle" style="font-size:20px">0.01 mm THIMBLE DIVISION · EXAMPLE READING</text>''',
      body="Standard சரியாகப் படித்த பிறகே part அளவுங்கள்: 32 + 0.37 = 32.37 mm.", body_t=1.7),
 dict(s=17.0, e=22.8, tag="SETUP  /  04", title="Three check rules", tsize=76, sub="Mitutoyo manual", ssize=50,
      svg=fig("BEFORE THE REFERENCE CHECK") + '<path d="M30 190H748M30 330H748" stroke="#2E5878" stroke-width="2"/>'
          + checkrow(115, 1, "SAME POSTURE AS MEASURING", "அளக்கும் நிலையிலேயே check", 0.2)
          + checkrow(255, 2, "CALIBRATED STANDARD", "Periodic calibration உள்ளது", 0.7)
          + checkrow(395, 3, "ROOM TEMPERATURE", "Mic, standard இரண்டும் நிலைபெறட்டும்", 1.2),
      body="நீண்ட நேரம் அளந்தால் thermal expansion-க்காக reference-ஐ மீண்டும் சரிபாருங்கள்.", body_t=1.7),
 dict(s=22.8, e=28.2, tag="REMEMBER  /  05", title="Interview answer", tsize=72, sub="0.00 அல்ல · 25.00", ssize=50,
      svg=fig("HOW TO ANSWER") + chip(40, 66, 214, "25 mm STD", 0.1, "#fff") + chip(282, 66, 214, "RATCHET", 0.2, OR, OR)
          + chip(524, 66, 214, "READ 25.00", 0.3, GRN, GRN) + '''
<text class="w a" data-t="0.6" x="40" y="230" style="font-size:30px">"25–50 mic-ஐ 25 mm setting</text>
<text class="w a" data-t="0.6" x="40" y="276" style="font-size:30px"> standard-ல் 25.00 என check செய்வேன்."</text>
<text class="m a" data-t="1.0" x="40" y="450" style="font-size:22px">MITUTOYO E12024 · 99MAA031M · SCHEMATIC</text>''',
      cta=True, cta_t=1.6),
])

REELS = [R54, R55]
