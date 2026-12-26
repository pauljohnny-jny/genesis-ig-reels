from gen import *

SEND = "நண்பருக்கு அனுப்புங்கள்."


def box(x, y, w, h, stroke=LINE, sw=2, fill="#123A57", rx=12):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"/>'


def chip(x, y, w, lab, t, col="#fff", stroke=LINE):
    return (f'<g class="a" data-t="{t:.2f}">{box(x, y, w, 64, stroke, 3 if stroke != LINE else 2)}'
            f'<text x="{x + w/2:.0f}" y="{y + 43}" text-anchor="middle" style="font:700 24px Inter" fill="{col}">{esc(lab)}</text></g>')


# =====================================================================================================
# REEL 71: Digital (Digimatic) indicator – setting the origin: the accuracy specification in the range of 0.2 mm from the
# end of the stroke is not guaranteed, so when setting the zero point or presetting a value, lift the spindle at least
# 0.2 mm from the end of the stroke.
# Target 28.2 s. CTA: SAVE. Hook format: (3) wrong vs right. Options considered:
#   "Zeroed at the stroke end?" (wrong vs right; chosen: the spindle already sliding down to its stroke end at frame 1,
#       red "ZERO HERE ✗" then green "LIFT ≥ 0.2 mm ✓" inside the hook, answered in scene 2 at 4.2 s; echoed in scene 5)
#   "0, 0.1 or 0.2 mm? 3-2-1" (countdown quiz – rejected: Reel 70 the slot before is the countdown)
#   "Where do you zero a digital indicator?" (interview question – rejected: Reel 72 the next slot is the interview
#       question; kept as scene 4)
# Source (verified 11 Dec 2026; PDF downloaded through the Composio workbench and text-extracted):
#   Mitutoyo "Quick Guide to Measurement" E11003 (mitutoyo.com/webfoo/wp-content/uploads/E11003-Quick-Guide.pdf),
#     printed p.30 (PDF p.32), "Setting the origin of a digital indicator": "The accuracy specification in the range of
#     0.2 mm from the end of the stroke is not guaranteed for Digimatic indicators. When setting the zero point or
#     presetting a specific value, be sure to lift the spindle at least 0.2 mm from the end of the stroke."
#     Same page, Care of the spindle: "Before making a measurement or calibration, confirm that the spindle moves smoothly
#     by moving it upward and downward and check the stability of the zero point."
#   Scope: Mitutoyo Digimatic indicators; other makers/models: follow their manual. 0.10 / 0.30 mm are example lifts.
#   The 0.2 mm zone is drawn enlarged (exaggerated for visibility). Not next to Reel 69 (same page, stem clamp).
SX = 300   # spindle x


def digi(y=150):
    """Front view, schematic: digital indicator body with display, stem down to the spindle."""
    return f'''<rect x="{SX - 130}" y="{y}" width="260" height="200" rx="22" fill="#E6F0F7" stroke="{LINE}" stroke-width="4"/>
<rect x="{SX - 100}" y="{y + 40}" width="200" height="70" rx="6" fill="#0A2236"/>
<rect x="{SX - 100}" y="{y + 130}" width="56" height="40" rx="8" fill="#6C93B4"/><text x="{SX - 72}" y="{y + 158}" text-anchor="middle" style="font:700 16px Inter" fill="#0F2D44">ZERO</text>
<rect x="{SX - 14}" y="{y + 200}" width="28" height="90" fill="#C9D6E0" stroke="{LINE}" stroke-width="2"/>'''


H71 = dict(hook="Zeroed at the stroke end?", hsize=64, hook2="தவறு – ≥ 0.2 mm உயர்த்தி zero", h2size=38, s=0, e=4.2, flash_t=1.0, svg=f'''
<text class="fig" x="24" y="44">DIGITAL INDICATOR</text><text class="fig" x="754" y="44" text-anchor="end" style="fill:{OR}">EXAGGERATED FOR VISIBILITY</text>
<rect x="{SX - 60}" y="470" width="120" height="44" fill="none" stroke="{RED}" stroke-width="3" stroke-dasharray="8 6"/>
<text x="{SX + 76}" y="490" style="font:700 22px Inter" fill="{RED}">LAST 0.2 mm</text>
<text x="{SX + 76}" y="516" style="font:600 20px Inter" fill="{LAB}">OF THE STROKE</text>
<g class="move" data-t="0" data-d="1.0" data-dy="60"><g class="move" data-t="2.0" data-d="0.8" data-dy="-70">
<rect x="{SX - 8}" y="300" width="16" height="160" fill="#9FB6C8" stroke="{LINE}" stroke-width="2"/><circle cx="{SX}" cy="462" r="11" fill="{OR}"/></g></g>
{digi(80)}
<text class="until" data-end="2.0" x="{SX}" y="190" text-anchor="middle" style="font:700 40px Plex" fill="{RED}">0.000</text>
<text class="a" data-t="2.0" x="{SX}" y="190" text-anchor="middle" style="font:700 40px Plex" fill="{GRN}">0.000</text>
<g class="a shake" data-t="1.0"><text x="40" y="640" style="font:800 40px Inter" fill="{RED}">ZERO AT STROKE END</text></g>{cross(712, 626, 1.2)}
<g class="a" data-t="2.4"><text x="40" y="712" style="font:800 40px Inter" fill="{GRN}">LIFT ≥ 0.2 mm → ZERO</text></g>{tick(712, 698, 2.6)}''')

R71 = dict(id="71", slug="Digital_Indicator_Zero_0p2mm_Lift", scenes=[
 H71,
 dict(s=4.2, e=11.2, tag="ANSWER  /  02", title="Lift ≥ 0.2 mm, then zero", tsize=62, sub="Mitutoyo Digimatic indicator", ssize=46,
      svg=fig("SETTING THE ORIGIN", "MITUTOYO E11003 p.30", orange=True) + code(40, 70, [
          [("LAST 0.2 mm OF STROKE ", "#E6F0F7"), ("NOT GUARANTEED", RED)],
          [("ZERO SETTING          ", "#E6F0F7"), ("LIFT ≥ 0.2 mm", GRN)],
          [("PRESET A VALUE        ", "#E6F0F7"), ("LIFT ≥ 0.2 mm", GRN)]], t0=0.2, dt=0.5, size=27, lh=64, w=698)
          + '<text class="m a" data-t="1.8" x="389" y="330" text-anchor="middle" style="font-size:20px">ACCURACY SPEC IS NOT GUARANTEED WITHIN</text>'
          + '<text class="m a" data-t="1.8" x="389" y="364" text-anchor="middle" style="font-size:20px">0.2 mm OF THE STROKE END (DIGIMATIC INDICATORS)</text>'
          + '<text class="m a" data-t="2.2" x="389" y="420" text-anchor="middle" style="font-size:20px">OTHER MODELS: FOLLOW THEIR MANUAL</text>',
      body="Stroke முடிவின் 0.2 mm-க்குள் accuracy உறுதி இல்லை (Mitutoyo).", body_t=2.4),
 dict(s=11.2, e=17.0, tag="CHECK  /  03", title="Before you press ZERO", tsize=70, sub="Example lifts", ssize=48,
      svg=fig("SPINDLE LIFTED FROM THE STROKE END", "EXAMPLE", orange=True) + code(40, 70, [
          [("LIFTED 0.10 mm → ZERO ", "#E6F0F7"), ("✗ INSIDE 0.2", RED)],
          [("LIFTED 0.30 mm → ZERO ", "#E6F0F7"), ("✓ OK", GRN)],
          [("PRESET, 0.30 mm LIFT  ", "#E6F0F7"), ("✓ OK", GRN)]], t0=0.2, dt=0.5, size=27, lh=64, w=698)
          + '<text class="m a" data-t="1.8" x="389" y="330" text-anchor="middle" style="font-size:20px">ALSO BEFORE MEASURING (p.30): MOVE THE SPINDLE</text>'
          + '<text class="m a" data-t="1.8" x="389" y="364" text-anchor="middle" style="font-size:20px">UP AND DOWN · SMOOTH? · ZERO STABLE?</text>',
      body="0.10 mm உயர்த்தல் போதாது; ≥ 0.2 mm உயர்த்திய பிறகே ZERO.", body_t=2.2),
 dict(s=17.0, e=22.8, tag="INTERVIEW  /  04", title="Why not at the end?", tsize=74, sub="Say the reason", ssize=50,
      svg=fig("INTERVIEW ANSWER", "MITUTOYO E11003 p.30", orange=True) + code(40, 70, [
          [("Q: ", OR), ("WHERE DO YOU ZERO IT?", "#E6F0F7")],
          [("A: ", GRN), ("≥ 0.2 mm FROM THE STROKE END", "#E6F0F7")],
          [("WHY: ", GRN), ("ACCURACY NOT GUARANTEED", "#E6F0F7")],
          [("      ", GRN), ("IN THE LAST 0.2 mm", "#E6F0F7")]], t0=0.2, dt=0.5, size=27, lh=60, w=698),
      body="Interview-ல்: \"Stroke end-ல் அல்ல; ≥ 0.2 mm உயர்த்தி zero.\"", body_t=2.4),
 dict(s=22.8, e=28.2, tag="REMEMBER  /  05", title="Not at the stroke end", tsize=68, sub="Lift, then zero or preset", ssize=48,
      svg=fig("DIGITAL INDICATOR ZERO") + chip(40, 66, 214, "STROKE END ✗", 0.1, RED, RED) + chip(282, 66, 214, "LIFT ≥ 0.2 mm", 0.2, OR, OR)
          + chip(524, 66, 214, "THEN ZERO", 0.3, GRN, GRN) + '''
<text class="w a" data-t="0.6" x="40" y="230" style="font-size:30px">"Stroke முடிவில் zero வேண்டாம்;</text>
<text class="w a" data-t="0.6" x="40" y="276" style="font-size:30px"> spindle-ஐ குறைந்தது 0.2 mm</text>
<text class="w a" data-t="0.6" x="40" y="322" style="font-size:30px"> உயர்த்தி zero / preset."</text>
<text class="m a" data-t="1.0" x="40" y="450" style="font-size:22px">MITUTOYO E11003 p.30 · SCHEMATIC</text>''',
      cta=True, cta_t=1.6),
])


# =====================================================================================================
# REEL 72: Large outside micrometer – when resetting the zero point of a large micrometer, perform the adjustment in the
# actual measurement orientation to minimise measurement uncertainty due to frame deflection.
# Target 28.2 s. CTA: SEND. Hook format: (4) verbatim interview question. Options considered:
#   "Big mic: zero which way?" (interview question; chosen: the long frame already sagging (exaggerated) at
#       frame 1, answered in scene 2 at 4.2 s; echoed in scene 5)
#   "Zeroed flat, measured upright?" (wrong vs right – rejected: Reel 71 the slot before is wrong vs right)
#   "Flat, upright or either? 3-2-1" (countdown quiz – rejected: Reel 70 used the countdown two slots before)
# Source (verified 11 Dec 2026; PDF downloaded through the Composio workbench and text-extracted):
#   Mitutoyo E12024 "Check Points for Measuring Instruments" (mitutoyo.com/Images/E12024_Check_Points_for_Measuring_
#     Instruments.pdf), printed p.3 (PDF p.7) Outside Micrometers:
#     Before Use 4 "When resetting the zero point of a large micrometer, perform the adjustment in the actual measurement
#       orientation to minimize measurement uncertainty due to frame deflection."
#     Before Use 3 footnote: the 1.5–2 turn face-to-face zero check is "Only for 0-25mm range micrometers." (Reel 65)
#     During Use 4 "If using the instrument for an extended period of time, regularly check (and if necessary adjust)
#       the zero point to allow for thermal expansion."
#   "Large" is not defined by a size in the source; 275–300 mm is used only as an example. No deflection value is
#   claimed. Frame sag drawn exaggerated for visibility.


def bigmic(x0=60, y0=300, w=640, left=True):
    """Side view, schematic: long C-frame outside micrometer, anvil left, spindle/thimble right."""
    arm = f'<path d="M{x0 + 40} {y0}v-150" stroke="{STEEL}" stroke-width="30"/><rect x="{x0 + 46}" y="{y0 - 10}" width="34" height="40" fill="#C9D6E0" stroke="{LINE}" stroke-width="2"/>' if left else ""
    return f'''<path d="M{x0 + 40} {y0 - 150}h{w - 140}v150" fill="none" stroke="{STEEL}" stroke-width="30" stroke-linejoin="round"/>{arm}
<rect x="{x0 + w - 136}" y="{y0 - 14}" width="120" height="48" rx="6" fill="#6C93B4" stroke="{LINE}" stroke-width="2"/>
<rect x="{x0 + w - 16}" y="{y0 - 6}" width="40" height="32" rx="6" fill="{OR}"/>
<text x="{x0 + w/2 - 40:.0f}" y="{y0 - 170}" text-anchor="middle" style="font:700 22px Plex" fill="{LAB}">FRAME</text>'''


H72 = dict(hook="Big mic: zero which way?", hsize=62, hook2="Interview கேள்வி · உதா: 275–300 mm mic", h2size=36, s=0, e=4.2, svg=f'''
<text class="fig" x="24" y="44">LARGE MICROMETER</text><text class="fig" x="754" y="44" text-anchor="end" style="fill:{OR}">EXAGGERATED FOR VISIBILITY</text>
<path d="M80 330v-150" stroke="{STEEL}" stroke-width="30" opacity="0.3"/>
<g class="move" data-t="0" data-d="1.6" data-dy="34"><path d="M80 326v-176" stroke="{STEEL}" stroke-width="30"/>
<rect x="86" y="320" width="34" height="40" fill="#C9D6E0" stroke="{LINE}" stroke-width="2"/></g>
{bigmic(40, 330, 640, left=False)}
<g class="a" data-t="1.2"><path d="M80 400v50" stroke="{RED}" stroke-width="5" marker-end="url(#ar)"/>
<text x="100" y="440" style="font:700 26px Inter" fill="{RED}">FRAME DEFLECTION</text></g>
<g style="font:700 32px Inter" fill="#fff">
<rect x="40" y="560" width="330" height="110" rx="18" fill="#123A57" stroke="{LINE}" stroke-width="3"/><text x="205" y="608" text-anchor="middle">FLAT ON BENCH</text>
<text x="205" y="648" text-anchor="middle" style="font:600 24px Inter" fill="#9FC3DD">EASY</text>
<rect x="408" y="560" width="330" height="110" rx="18" fill="#123A57" stroke="{LINE}" stroke-width="3"/><text x="573" y="608" text-anchor="middle">AS YOU MEASURE</text>
<text x="573" y="648" text-anchor="middle" style="font:600 24px Inter" fill="#9FC3DD">SAME ORIENTATION</text></g>
<text class="a" data-t="2.2" x="389" y="730" text-anchor="middle" style="font:700 30px Inter" fill="{OR}">WHICH ONE?</text>''')

R72 = dict(id="72", slug="Large_Micrometer_Zero_Measuring_Orientation", scenes=[
 H72,
 dict(s=4.2, e=11.2, tag="ANSWER  /  02", title="Zero it as you measure", tsize=64, sub="Mitutoyo E12024 p.3", ssize=48,
      svg=fig("OUTSIDE MICROMETERS · BEFORE USE 4", "MITUTOYO", orange=True) + code(40, 70, [
          [("LARGE MICROMETER ZERO → ", "#E6F0F7"), ("ACTUAL", GRN)],
          [("MEASUREMENT ORIENTATION", GRN)],
          [("REASON → ", "#E6F0F7"), ("FRAME DEFLECTION", OR)]], t0=0.2, dt=0.5, size=27, lh=64, w=698)
          + '<text class="m a" data-t="1.8" x="389" y="330" text-anchor="middle" style="font-size:20px">THE FRAME BENDS DIFFERENTLY IN EACH POSITION</text>'
          + '<text class="m a" data-t="2.0" x="389" y="370" text-anchor="middle" style="font-size:20px">SAME POSITION → LESS MEASUREMENT UNCERTAINTY</text>',
      body="அளக்கும் அதே நிலையில் zero அமையுங்கள் – frame deflection மாறும்.", body_t=2.4),
 dict(s=11.2, e=17.0, tag="CHECK  /  03", title="Match the position", tsize=76, sub="Example", ssize=48,
      svg=fig("ZERO POSITION vs MEASURING POSITION", "EXAMPLE", orange=True) + code(40, 70, [
          [("ZERO UPRIGHT,  MEASURE UPRIGHT  ", "#E6F0F7"), ("✓", GRN)],
          [("ZERO FLAT,     MEASURE FLAT     ", "#E6F0F7"), ("✓", GRN)],
          [("ZERO FLAT,     MEASURE UPRIGHT  ", "#E6F0F7"), ("✗", RED)]], t0=0.2, dt=0.5, size=27, lh=64, w=698)
          + '<text class="m a" data-t="1.8" x="389" y="330" text-anchor="middle" style="font-size:20px">0–25 mm FACE-TO-FACE CHECK DOES NOT APPLY (REEL 65)</text>'
          + '<text class="m a" data-t="2.0" x="389" y="370" text-anchor="middle" style="font-size:20px">LARGER RANGES: SETTING STANDARD (REEL 55)</text>',
      body="Zero ஒரு நிலையில், அளவு வேறு நிலையில் – அது தவறு.", body_t=2.2),
 dict(s=17.0, e=22.8, tag="INTERVIEW  /  04", title="Long job? Re-check zero", tsize=64, sub="Thermal expansion", ssize=50,
      svg=fig("DURING USE 4", "MITUTOYO E12024 p.3", orange=True) + f'''
{checkrow(110, 1, "Used for a long time?", "நீண்ட நேரம் பயன்படுத்தினால்", 0.2)}
{checkrow(240, 2, "Re-check the zero regularly", "Zero-வை இடையிடையே சரிபாருங்கள்", 0.7)}
{checkrow(370, 3, "Adjust if necessary", "தேவையெனில் adjust (thermal expansion)", 1.2)}''',
      body="Interview-ல்: \"அளக்கும் நிலையிலேயே zero; நீண்ட வேலையில் மீண்டும் check.\"", body_t=2.2),
 dict(s=22.8, e=28.2, tag="REMEMBER  /  05", title="Zero it as you measure", tsize=64, sub="Same orientation", ssize=50,
      svg=fig("LARGE MICROMETER ZERO") + chip(40, 66, 214, "SAME POSITION", 0.1, GRN, GRN) + chip(282, 66, 214, "FRAME DEFLECTS", 0.2, OR, OR)
          + chip(524, 66, 214, "RE-CHECK ZERO", 0.3, GRN, GRN) + '''
<text class="w a" data-t="0.6" x="40" y="230" style="font-size:30px">"பெரிய micrometer-ஐ அளக்கும்</text>
<text class="w a" data-t="0.6" x="40" y="276" style="font-size:30px"> அதே நிலையில் zero செய்வேன் –</text>
<text class="w a" data-t="0.6" x="40" y="322" style="font-size:30px"> frame deflection காரணம்."</text>
<text class="m a" data-t="1.0" x="40" y="450" style="font-size:22px">MITUTOYO E12024 p.3 · SCHEMATIC</text>''',
      cta=True, cta_t=1.6, cta_icon="send", cta_text=SEND),
])

REELS = [R71, R72]
