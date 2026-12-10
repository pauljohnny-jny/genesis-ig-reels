from gen import *

SEND = "நண்பருக்கு அனுப்புங்கள்."


def box(x, y, w, h, stroke=LINE, sw=2, fill="#123A57", rx=12):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"/>'


def chip(x, y, w, lab, t, col="#fff", stroke=LINE):
    return (f'<g class="a" data-t="{t:.2f}">{box(x, y, w, 64, stroke, 3 if stroke != LINE else 2)}'
            f'<text x="{x + w/2:.0f}" y="{y + 43}" text-anchor="middle" style="font:700 24px Inter" fill="{col}">{esc(lab)}</text></g>')


# =====================================================================================================
# REEL 69: Dial indicator stem mounting – do not over-tighten the stem clamp (excessive clamping torque may affect
# spindle movement); Mitutoyo limit 150 N·cm with a single M5 screw, clamp 8 mm or more from the lower edge of the stem,
# spindle perpendicular to the measuring face, check smooth movement and a stable zero before measuring.
# Target 28.2 s. CTA: SAVE. Hook format: (1) cold-open demo. Options considered:
#   "Stem clamped too tight?" (cold-open demo; chosen: the clamp screw already turning at frame 1, the spindle then
#       sticking (red), answered inside the hook with the 150 N·cm limit and in scene 2 at 4.2 s; echoed in scene 5)
#   "Tighter clamp = steadier reading?" (wrong vs right – rejected: Reel 68 two slots before is wrong vs right)
#   "Max clamping torque: 50, 150 or 500 N·cm? 3-2-1" (countdown quiz – rejected: Reel 70 the next slot is the countdown)
# Source (verified 10 Dec 2026; PDF downloaded through the Composio workbench and text-extracted):
#   Mitutoyo "Quick Guide to Measurement" E11003 (mitutoyo.com/webfoo/wp-content/uploads/E11003-Quick-Guide.pdf),
#     printed p.30 (PDF p.32), Dial Indicator and Digital Indicator Mounting – Stem mounting, Precautions:
#       "Mounting hole tolerance: ø8G7 (+0.005 to 0.02)" "Clamping screw: M4 to M6" "Clamping position: 8 mm or more
#        from the lower edge of the stem" "Maximum clamping torque: 150 N·cm when clamping with a single M5 screw"
#       "Note that excessive clamping torque may adversely affect spindle movement."
#     Lug mounting note: "Fix the spindle so that it is perpendicular to the measuring face. A large inclination may
#       cause measurement error."
#     Care of the spindle: "Do not lubricate the spindle. Doing so might cause dust to accumulate, resulting in a
#       malfunction." "If the spindle movement is poor, wipe the upper and lower spindle surfaces with a dry or
#       alcohol-soaked cloth." "Before making a measurement or calibration, confirm that the spindle moves smoothly by
#       moving it upward and downward and check the stability of the zero point."
#     printed p.31 (PDF p.33), Measuring Orientation: "If measurement is performed in the lateral orientation, or
#       upside-down orientation, the measuring force is less than in the vertical orientation. In this case be sure to
#       check the operation and repeatability of the indicator."
#   Values are Mitutoyo's for its ø8 mm stem indicators; other makers/models: follow their manual. 150 N·cm = 1.5 N·m.
#   No error value for over-tightening is claimed ("may adversely affect"). Drawings schematic.
def indicator(x=330, y=250, t_stick=None):
    """Front view, schematic: dial (circle) with stem going down through a holder block with a clamp screw, spindle + point."""
    return f'''<circle cx="{x}" cy="{y}" r="120" fill="#E6F0F7" stroke="{LINE}" stroke-width="4"/>
<circle cx="{x}" cy="{y}" r="100" fill="none" stroke="#9FB6C8" stroke-width="2"/>
<path d="M{x} {y - 92}v16M{x + 92} {y}h-16M{x} {y + 92}v-16M{x - 92} {y}h16" stroke="#11324F" stroke-width="4"/>
<rect x="{x - 14}" y="{y + 120}" width="28" height="150" fill="#C9D6E0" stroke="{LINE}" stroke-width="2"/>
<rect x="{x - 110}" y="{y + 160}" width="220" height="70" rx="6" fill="#6C93B4" stroke="{LINE}" stroke-width="2"/>
<text x="{x - 100}" y="{y + 204}" style="font:700 20px Plex" fill="#0F2D44">HOLDER</text>'''


H69 = dict(hook="Stem clamped too tight?", hsize=66, hook2="Spindle சிக்கலாம் (Mitutoyo)", h2size=44, s=0, e=4.2, flash_t=1.4, svg=f'''
<text class="fig" x="24" y="44">DIAL INDICATOR · STEM CLAMP</text><text class="fig" x="754" y="44" text-anchor="end" style="fill:{OR}">SCHEMATIC</text>
{indicator(300, 210)}
<path d="M300 210L300 128" stroke="{RED}" stroke-width="6"/><circle cx="300" cy="210" r="10" fill="#11324F"/>
<g class="move" data-t="0" data-d="1.2" data-dx="-26"><rect x="430" y="388" width="70" height="34" rx="4" fill="#9FB6C8" stroke="{LINE}" stroke-width="2"/>
<rect x="500" y="380" width="40" height="50" rx="6" fill="{OR}"/></g>
<path class="a" data-t="0" d="M560 360a40 40 0 1 1 0 90" fill="none" stroke="{RED}" stroke-width="6" marker-end="url(#ar)"/>
<text class="a" data-t="0.3" x="610" y="490" style="font:700 26px Inter" fill="{RED}">TIGHTER</text>
<rect x="286" y="480" width="28" height="60" fill="#E6F0F7" stroke="{LINE}" stroke-width="2"/><circle cx="300" cy="548" r="10" fill="{OR}"/>
<g class="a" data-t="1.2"><path d="M250 560v-70" stroke="{RED}" stroke-width="5" marker-end="url(#ar)"/>
<text x="40" y="520" style="font:700 24px Inter" fill="{RED}">STICKS?</text></g>
<g class="a shake" data-t="1.4"><text x="40" y="640" style="font:800 40px Inter" fill="{RED}">OVER-TIGHT → MAY STICK</text></g>{cross(712, 626, 1.6)}
<g class="a" data-t="2.4"><text x="40" y="712" style="font:800 40px Inter" fill="{GRN}">M5 ≤ 150 N·cm</text></g>{tick(712, 698, 2.6)}
<text class="a" data-t="2.8" x="400" y="712" style="font:600 22px Inter" fill="#9FC3DD">MITUTOYO E11003 p.30</text>''')

R69 = dict(id="69", slug="Dial_Indicator_Stem_Clamp", scenes=[
 H69,
 dict(s=4.2, e=11.2, tag="ANSWER  /  02", title="Clamp it, don't crush it", tsize=64, sub="Mitutoyo ø8 stem example", ssize=46,
      svg=fig("STEM MOUNTING · PRECAUTIONS", "MITUTOYO E11003 p.30", orange=True) + code(40, 70, [
          [("MOUNTING HOLE  ", "#E6F0F7"), ("ø8 G7", GRN)],
          [("CLAMP SCREW    ", "#E6F0F7"), ("M4 TO M6", GRN)],
          [("CLAMP POSITION ", "#E6F0F7"), ("≥ 8 mm FROM STEM END", GRN)],
          [("SINGLE M5      ", "#E6F0F7"), ("MAX 150 N·cm", OR)]], t0=0.2, dt=0.45, size=27, lh=60, w=698)
          + '<text class="m a" data-t="2.0" x="389" y="380" text-anchor="middle" style="font-size:20px">EXCESSIVE CLAMPING TORQUE MAY AFFECT</text>'
          + '<text class="m a" data-t="2.0" x="389" y="414" text-anchor="middle" style="font-size:20px">SPINDLE MOVEMENT · 150 N·cm = 1.5 N·m</text>'
          + '<text class="m a" data-t="2.3" x="389" y="466" text-anchor="middle" style="font-size:20px">OTHER MODELS: FOLLOW THEIR MANUAL</text>',
      body="Stem-ஐ அளவான torque-ல் clamp செய்யுங்கள்; அதிகமானால் spindle நகர்வு பாதிக்கலாம்.", body_t=2.4),
 dict(s=11.2, e=17.0, tag="CHECK  /  03", title="Before you read", tsize=80, sub="Mitutoyo E11003 p.30", ssize=48,
      svg=fig("SPINDLE CHECKS", "BEFORE MEASURING", orange=True) + f'''
{checkrow(100, 1, "Spindle square to the face", "சாய்ந்தால் measurement error வரலாம்", 0.2)}
{checkrow(205, 2, "Move it up and down", "Spindle சீராக நகர்கிறதா?", 0.6)}
{checkrow(310, 3, "Zero point stable?", "Zero மாறாமல் இருக்கிறதா?", 1.0)}
{checkrow(415, 4, "No oil on the spindle", "Dry / alcohol cloth-ஆல் துடையுங்கள்", 1.4)}''',
      body="Spindle-க்கு oil போட வேண்டாம் – தூசி சேரும் (Mitutoyo).", body_t=2.2),
 dict(s=17.0, e=22.8, tag="INTERVIEW  /  04", title="Mounted sideways?", tsize=78, sub="Measuring force changes", ssize=50,
      svg=fig("MEASURING ORIENTATION", "MITUTOYO E11003 p.31", orange=True) + code(40, 70, [
          [("VERTICAL (POINT DOWN) ", "#E6F0F7"), ("REFERENCE", GRN)],
          [("LATERAL / UPSIDE-DOWN ", "#E6F0F7"), ("LESS FORCE", OR)],
          [("THEN CHECK            ", "#E6F0F7"), ("REPEATABILITY", GRN)]], t0=0.2, dt=0.5, size=27, lh=64, w=698)
          + '<text class="m a" data-t="1.8" x="389" y="330" text-anchor="middle" style="font-size:20px">CHECK OPERATION AND REPEATABILITY</text>'
          + '<text class="m a" data-t="2.0" x="389" y="370" text-anchor="middle" style="font-size:20px">WHEN NOT VERTICAL (MITUTOYO)</text>',
      body="Interview-ல்: \"Sideways வைத்தால் repeatability-ஐச் சரிபார்ப்பேன்.\"", body_t=2.4),
 dict(s=22.8, e=28.2, tag="REMEMBER  /  05", title="Snug, square, smooth", tsize=70, sub="Then take the reading", ssize=50,
      svg=fig("HOW TO MOUNT A DIAL INDICATOR") + chip(40, 66, 214, "M5 ≤ 150 N·cm", 0.1, OR, OR) + chip(282, 66, 214, "SQUARE", 0.2, GRN, GRN)
          + chip(524, 66, 214, "SMOOTH + ZERO", 0.3, GRN, GRN) + '''
<text class="w a" data-t="0.6" x="40" y="230" style="font-size:30px">"Stem-ஐ அதிகமாக இறுக்கினால்</text>
<text class="w a" data-t="0.6" x="40" y="276" style="font-size:30px"> spindle சிக்கலாம்; அளவான torque,</text>
<text class="w a" data-t="0.6" x="40" y="322" style="font-size:30px"> பிறகு spindle, zero check."</text>
<text class="m a" data-t="1.0" x="40" y="450" style="font-size:22px">MITUTOYO E11003 pp.30–31 · SCHEMATIC</text>''',
      cta=True, cta_t=1.6),
])


# =====================================================================================================
# REEL 70: Holtest (two-point / three-point bore micrometer) – measuring force: bring the measuring face into light
# contact with the workpiece and hold there, then operate the ratchet 5 to 6 times (giving 2 to 3 turns).
# Target 28.2 s. CTA: SEND. Hook format: (2) countdown quiz. Options considered:
#   "Ratchet: once or 5–6 times?" (countdown quiz; chosen: the anvils already moving out in the bore at frame 1, 3-2-1
#       ring with the two options, answered in scene 2 at 4.2 s; echoed in scene 5)
#   "Holtest: spin it until it stops?" (wrong vs right – rejected: Reel 68 is the most recent wrong vs right nearby)
#   "How do you apply measuring force with a Holtest?" (interview question – rejected: Reel 67 used it; kept as scene 4)
# Source (verified 10 Dec 2026; PDF downloaded through the Composio workbench and text-extracted):
#   Mitutoyo E12024 "Check Points for Measuring Instruments" (mitutoyo.com/Images/E12024_Check_Points_for_Measuring_
#     Instruments.pdf), p.4 Holtest (Two-point/Three-point Bore Micrometers) [p.3 Digimatic Holtest says the same]:
#     Before Use 1 "Remove dust or dirt from the contact surfaces." 2 "Check to see whether the thimble moves smoothly
#       ... Also check that the anvils move in and out smoothly with no sticking." 3 "Perform the initial setting using
#       the calibrated master gauge (if used)." 4 "If measuring at the tip of the anvil, make sure to align the zero
#       point at the same position of the tip."
#     During Use 1 "To apply measuring force, bring the measuring face into light contact with the workpiece and hold
#       there. Then operate the ratchet 5 to 6 times (giving 2 to 3 turns) to apply constant force." 2 "Make sure that
#       the bearing surfaces of the anvils are always protected from impact." 3 "Only perform measurement within the
#       measuring range." Damaged by a drop or hard knock: do not use it; have it repaired.
#   Different from the outside-micrometer 0–25 mm zero check in Reel 65 (E12024 p.7: 1.5–2 turns, 3–5 times).
#   No error value is claimed. Drawings schematic, anvil travel exaggerated for visibility.
HY = 380


def holtest(y=HY, t=0.0, d=3.0):
    """Section view, schematic: bore walls, Holtest head with anvils moving out to the wall, shaft up to the thimble/ratchet."""
    return f'''<rect x="120" y="{y - 120}" width="60" height="260" fill="#4D7DA3" stroke="{LINE}" stroke-width="2"/>
<rect x="540" y="{y - 120}" width="60" height="260" fill="#4D7DA3" stroke="{LINE}" stroke-width="2"/>
<text x="360" y="{y + 170}" text-anchor="middle" style="font:700 22px Plex" fill="{LAB}">BORE (SECTION)</text>
<rect x="300" y="{y - 40}" width="120" height="80" rx="8" fill="#9FB6C8" stroke="{LINE}" stroke-width="2"/>
<g class="move" data-t="{t}" data-d="{d}" data-dx="-92"><rect x="270" y="{y - 12}" width="40" height="24" fill="#E6F0F7"/></g>
<g class="move" data-t="{t}" data-d="{d}" data-dx="92"><rect x="410" y="{y - 12}" width="40" height="24" fill="#E6F0F7"/></g>
<rect x="346" y="{y - 200}" width="28" height="160" fill="#C9D6E0" stroke="{LINE}" stroke-width="2"/>
<rect x="326" y="{y - 260}" width="68" height="70" rx="6" fill="#6C93B4" stroke="{LINE}" stroke-width="2"/>
<rect x="338" y="{y - 300}" width="44" height="40" rx="6" fill="{OR}"/>'''


H70 = dict(hook="Ratchet: once or 5–6 times?", hsize=60, hook2="3 வினாடியில் பதில்? (Holtest)", h2size=42, s=0, e=4.2, svg=f'''
<text class="fig" x="24" y="44">HOLTEST · BORE MICROMETER</text><text class="fig" x="754" y="44" text-anchor="end" style="fill:{OR}">SCHEMATIC</text>
<circle class="until" data-end="3.0" cx="110" cy="150" r="62" fill="none" stroke="#2E5878" stroke-width="12"/>
<circle class="draw" data-t="0" data-d="3.0" data-lin="1" data-hide="1" pathLength="1" cx="110" cy="150" r="62" fill="none" stroke="{OR}" stroke-width="12" transform="rotate(-90 110 150)"/>
<text class="count" data-t="0" data-n="3" x="110" y="174" text-anchor="middle" style="font:800 64px Inter" fill="#fff">3</text>
<text class="a" data-t="3.1" x="110" y="162" text-anchor="middle" style="font:800 30px Inter" fill="{OR}">TIME</text>
<text x="470" y="96" style="font:700 26px Inter" fill="#fff">RATCHET</text>
<path d="M466 88h-70" stroke="#fff" stroke-width="3" marker-end="url(#aw)"/>
{holtest(HY, 0.0, 3.0)}
<g style="font:700 34px Inter" fill="#fff">
<rect x="40" y="610" width="330" height="110" rx="18" fill="#123A57" stroke="{LINE}" stroke-width="3"/><text x="205" y="660" text-anchor="middle">A  ONCE</text>
<text x="205" y="700" text-anchor="middle" style="font:600 24px Inter" fill="#9FC3DD">ONE CLICK, READ</text>
<rect x="408" y="610" width="330" height="110" rx="18" fill="#123A57" stroke="{LINE}" stroke-width="3"/><text x="573" y="660" text-anchor="middle">B  5–6 TIMES</text>
<text x="573" y="700" text-anchor="middle" style="font:600 24px Inter" fill="#9FC3DD">2–3 TURNS</text></g>''')

R70 = dict(id="70", slug="Holtest_Ratchet_5_6_Times", scenes=[
 H70,
 dict(s=4.2, e=11.2, tag="ANSWER  /  02", title="B: 5–6 times", tsize=80, sub="2 to 3 turns, constant force", ssize=46,
      svg=fig("HOLTEST · DURING USE", "MITUTOYO E12024 p.4", orange=True) + code(40, 70, [
          [("1. LIGHT CONTACT, ", "#E6F0F7"), ("HOLD THERE", GRN)],
          [("2. RATCHET ", "#E6F0F7"), ("5–6 TIMES (2–3 TURNS)", OR)],
          [("3. CONSTANT FORCE → ", "#E6F0F7"), ("READ", GRN)]], t0=0.2, dt=0.5, size=27, lh=64, w=698)
          + '<text class="m a" data-t="1.8" x="389" y="330" text-anchor="middle" style="font-size:20px">TWO-POINT / THREE-POINT BORE MICROMETERS</text>'
          + '<text class="m a" data-t="2.0" x="389" y="370" text-anchor="middle" style="font-size:20px">OUTSIDE MIC 0–25 mm ZERO CHECK IS DIFFERENT (REEL 65)</text>'
          + '<text class="m a" data-t="2.2" x="389" y="430" text-anchor="middle" style="font-size:20px">FOLLOW YOUR MODEL\'S MANUAL</text>',
      body="முதலில் லேசாகத் தொட்டுப் பிடியுங்கள்; பிறகு ratchet 5–6 முறை.", body_t=2.4),
 dict(s=11.2, e=17.0, tag="CHECK  /  03", title="Before you measure", tsize=74, sub="Mitutoyo E12024 p.4", ssize=48,
      svg=fig("HOLTEST · BEFORE USE", "CHECKS", orange=True) + f'''
{checkrow(100, 1, "Contact surfaces clean", "Dust, dirt-ஐத் துடையுங்கள்", 0.2)}
{checkrow(205, 2, "Thimble, anvils move smoothly", "சிக்காமல் நகர்கிறதா?", 0.6)}
{checkrow(310, 3, "Set on the calibrated master", "Setting ring / master gauge", 1.0)}
{checkrow(415, 4, "Tip-only? zero at the tip", "அதே tip position-ல் zero", 1.4)}''',
      body="Master-ல் initial setting செய்த பிறகே bore அளவுங்கள்.", body_t=2.2),
 dict(s=17.0, e=22.8, tag="INTERVIEW  /  04", title="Protect the anvils", tsize=78, sub="Range and impact", ssize=50,
      svg=fig("HOLTEST · DURING USE", "MITUTOYO E12024 p.4", orange=True) + f'''
{checkrow(110, 1, "Anvils: no impact", "Anvil bearing surface-ஐப் பாதுகாக்கவும்", 0.2)}
{checkrow(240, 2, "Only within its range", "Measuring range-க்குள் மட்டும்", 0.7)}
{checkrow(370, 3, "Dropped? Do not use", "Repair-க்கு அனுப்புங்கள்", 1.2)}''',
      body="Interview-ல்: \"லேசாகத் தொட்டு, ratchet 5–6 முறை, பிறகு read.\"", body_t=2.2),
 dict(s=22.8, e=28.2, tag="REMEMBER  /  05", title="Touch, hold, 5–6 times", tsize=70, sub="Same force every bore", ssize=50,
      svg=fig("HOW TO MEASURE WITH A HOLTEST") + chip(40, 66, 214, "LIGHT TOUCH", 0.1, GRN, GRN) + chip(282, 66, 214, "RATCHET 5–6×", 0.2, OR, OR)
          + chip(524, 66, 214, "THEN READ", 0.3, GRN, GRN) + '''
<text class="w a" data-t="0.6" x="40" y="230" style="font-size:30px">"ஒரு click போதாது;</text>
<text class="w a" data-t="0.6" x="40" y="276" style="font-size:30px"> லேசாகத் தொட்டுப் பிடித்து,</text>
<text class="w a" data-t="0.6" x="40" y="322" style="font-size:30px"> ratchet 5–6 முறை (2–3 turns)."</text>
<text class="m a" data-t="1.0" x="40" y="450" style="font-size:22px">MITUTOYO E12024 p.4 · SCHEMATIC</text>''',
      cta=True, cta_t=1.6, cta_icon="send", cta_text=SEND),
])

REELS = [R69, R70]
