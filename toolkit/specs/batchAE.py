from gen import *

SEND = "நண்பருக்கு அனுப்புங்கள்."


def box(x, y, w, h, stroke=LINE, sw=2, fill="#123A57", rx=12):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"/>'


def chip(x, y, w, lab, t, col="#fff", stroke=LINE):
    return (f'<g class="a" data-t="{t:.2f}">{box(x, y, w, 64, stroke, 3 if stroke != LINE else 2)}'
            f'<text x="{x + w/2:.0f}" y="{y + 43}" text-anchor="middle" style="font:700 24px Inter" fill="{col}">{esc(lab)}</text></g>')


# =====================================================================================================
# REEL 75: Bore gauge initial setting with an outside micrometer – position the micrometer in the vertical orientation,
# with the spindle of the micrometer and the anvil of the gauge as shown (Mitutoyo Fig. 1).
# Target 28.2 s. CTA: SEND. Hook format: (3) wrong vs right. Options considered:
#   "Mic lying flat to zero?" (wrong vs right; chosen: the micrometer + gauge already closing in the flat position at
#       frame 1, red "MIC LYING FLAT", then the upright Fig. 1 layout with "MIC VERTICAL" inside the hook; answered in
#       scene 2 at 4.2 s; echoed in scene 5; 50.00 mm setting size shown)
#   "Mic flat or vertical? 3-2-1" (countdown quiz – rejected: Reel 74 two slots before is the countdown)
#   "How do you set a bore gauge with a mic?" (interview question – rejected: Reel 76 the next slot is the interview
#       question; kept as scene 4)
# Source (verified 13 Dec 2026; PDF downloaded through the Composio workbench, text-extracted, Fig. 1 rendered and viewed):
#   Mitutoyo E12024 "Check Points for Measuring Instruments" (mitutoyo.com/Images/E12024_Check_Points_for_Measuring_
#     Instruments.pdf), printed p.6 (PDF p.10) Bore Gages, Before Use:
#     3 "Set the zero point before starting measurement. To perform initial setting with an outside micrometer, position
#       the micrometer in the vertical orientation with the spindle of the micrometer and anvil of the gage as shown.
#       (Fig. 1)"  Fig. 1: micrometer frame upright, micrometer anvil on top, spindle from below; gauge held horizontal,
#       its contact point against the micrometer anvil, its anvil (exchange rod) on the micrometer spindle.
#     4 "Mitutoyo provides a useful tool, the bore gage checker (Order No.515-590), for zero-point adjustment. (Fig. 2)"
#   printed p.7 (PDF p.11) Bore Gages (Small Holes), Before Use 4: same vertical-micrometer instruction; During Use 2
#     "Perform initial setting with a ring gage or master part before starting measurement."
#   The source gives no reason for the orientation, so none is claimed; "flat" is shown only as not the maker's layout.
#   50.00 mm is an example setting size. Schematic. Different angle from Reel 48 (zero in the ring, turning point) and
#   Reel 73 (insertion order).
def mic_set(cx, top, gap=180, ang=0, gauge_dy=0):
    """Outside micrometer upright (anvil on top, spindle from below, frame on the left) with a bore gauge head held
    horizontal between: gauge contact point at the micrometer anvil, gauge anvil rod on the micrometer spindle.
    ang rotates the whole set about the gauge centre (90 = micrometer lying flat)."""
    cy = top + gap / 2
    return f'''<g transform="rotate({ang} {cx} {cy})">
<path d="M{cx - 20} {top - 40}H{cx - 150}V{top + gap + 70}H{cx - 30}" fill="none" stroke="#8FA6B8" stroke-width="34" stroke-linejoin="round"/>
<rect x="{cx - 16}" y="{top - 46}" width="32" height="46" fill="#C9D6E0" stroke="{LINE}" stroke-width="2"/>
<rect x="{cx - 16}" y="{top + gap}" width="32" height="62" fill="#C9D6E0" stroke="{LINE}" stroke-width="2"/>
<rect x="{cx - 30}" y="{top + gap + 62}" width="60" height="120" rx="6" fill="#5F7E96" stroke="{LINE}" stroke-width="2"/>
<path d="M{cx - 30} {top + gap + 120}h60M{cx - 30} {top + gap + 140}h60M{cx - 30} {top + gap + 160}h60" stroke="#2E5878" stroke-width="3"/>
<g transform="translate(0 {gauge_dy})">
<circle cx="{cx}" cy="{top + 13}" r="13" fill="{GRN}" stroke="{LINE}" stroke-width="2"/>
<rect x="{cx - 34}" y="{top + 26}" width="270" height="40" rx="8" fill="#C9D6E0" stroke="{LINE}" stroke-width="2"/>
<rect x="{cx - 10}" y="{top + 66}" width="20" height="{gap - 66}" fill="{OR}" stroke="{LINE}" stroke-width="2"/>
</g></g>'''


H75 = dict(hook="Mic lying flat to zero?", hsize=62, hook2="தவறு – micrometer vertical-ஆக", h2size=40, s=0, e=4.2, flash_t=1.0, svg=f'''
<text class="fig" x="24" y="44">BORE GAUGE ZERO · MIC SET 50.00 mm</text><text class="fig" x="754" y="44" text-anchor="end" style="fill:{OR}">SCHEMATIC</text>
<g class="until" data-end="2.25"><g class="move" data-t="0" data-d="1.4" data-dx="-30">{mic_set(370, 240, ang=90)}</g></g>
<g class="a" data-t="2.0"><g class="move" data-t="2.0" data-d="1.2" data-dy="20">{mic_set(370, 190)}</g></g>
<g class="a" data-t="2.0" style="font:700 20px Inter"><text x="420" y="196" fill="{GRN}">GAUGE CONTACT POINT</text><text x="410" y="330" fill="{OR}">GAUGE ANVIL</text>
<text x="420" y="500" fill="{LAB}">MIC SPINDLE</text></g>
<g class="a shake" data-t="1.0"><text x="40" y="680" style="font:800 40px Inter" fill="{RED}">MIC LYING FLAT</text></g>{cross(400, 666, 1.2)}
<g class="a" data-t="2.4"><text x="40" y="736" style="font:800 40px Inter" fill="{GRN}">MIC VERTICAL (FIG. 1)</text></g>{tick(520, 722, 2.6)}''')

R75 = dict(id="75", slug="Bore_Gauge_Zero_Mic_Vertical", scenes=[
 H75,
 dict(s=4.2, e=11.2, tag="ANSWER  /  02", title="Micrometer vertical", tsize=64, sub="As Mitutoyo Fig. 1", ssize=50,
      svg=fig("BORE GAGES · BEFORE USE 3", "MITUTOYO E12024 p.6", orange=True) + code(40, 70, [
          [("1. SET THE MIC, e.g. ", "#E6F0F7"), ("50.00 mm", OR)],
          [("2. MIC ", "#E6F0F7"), ("VERTICAL", GRN), (" (ANVIL UP)", "#E6F0F7")],
          [("3. MIC SPINDLE ↔ ", "#E6F0F7"), ("GAUGE ANVIL", OR)],
          [("4. SET ", "#E6F0F7"), ("ZERO", GRN), (" BEFORE MEASURING", "#E6F0F7")]], t0=0.2, dt=0.5, size=27, lh=62, w=698)
          + '<text class="m a" data-t="2.2" x="389" y="390" text-anchor="middle" style="font-size:20px">50.00 = EXAMPLE SIZE · FOLLOW YOUR MODEL\'S MANUAL</text>',
      body="Micrometer-ஐ vertical-ஆக வைத்து, gauge anvil-ஐ mic spindle மேல்.", body_t=2.4),
 dict(s=11.2, e=17.0, tag="CHECK  /  03", title="Other ways to set it", tsize=68, sub="Mitutoyo E12024 pp.6–7", ssize=46,
      svg=fig("INITIAL SETTING", "OPTIONS", orange=True) + f'''
{checkrow(100, 1, "Setting ring / master part", "Ring gauge-ல் initial setting", 0.2)}
{checkrow(230, 2, "Bore gage checker 515-590", "Zero adjustment-க்கான tool", 0.7)}
{checkrow(360, 3, "Small-hole gauge: mic vertical", "p.7-லும் அதே விதி", 1.2)}''',
      body="எந்த முறையிலும் – அளக்கும் முன் zero.", body_t=2.0),
 dict(s=17.0, e=22.8, tag="INTERVIEW  /  04", title="Setting with a mic?", tsize=72, sub="Say the layout", ssize=50,
      svg=fig("INTERVIEW ANSWER", "MITUTOYO E12024 p.6", orange=True) + code(40, 70, [
          [("Q: ", OR), ("HOW DO YOU SET IT WITH A MIC?", "#E6F0F7")],
          [("A: ", GRN), ("MICROMETER VERTICAL", "#E6F0F7")],
          [("   ", GRN), ("MIC SPINDLE ON THE GAUGE ANVIL", "#E6F0F7")],
          [("   ", GRN), ("THEN SET THE ZERO", "#E6F0F7")]], t0=0.2, dt=0.5, size=27, lh=60, w=698),
      body="Interview-ல்: \"Mic vertical, spindle gauge anvil பக்கம், பிறகு zero.\"", body_t=2.4),
 dict(s=22.8, e=28.2, tag="REMEMBER  /  05", title="Not lying flat", tsize=78, sub="Mic vertical, then zero", ssize=48,
      svg=fig("BORE GAUGE ZERO WITH A MIC") + chip(40, 66, 214, "MIC VERTICAL", 0.1, GRN, GRN) + chip(282, 66, 214, "SPINDLE↔ANVIL", 0.2, OR, OR)
          + chip(524, 66, 214, "THEN ZERO", 0.3, GRN, GRN) + '''
<text class="w a" data-t="0.6" x="40" y="230" style="font-size:30px">"Micrometer-ஐ vertical-ஆக வைத்து,</text>
<text class="w a" data-t="0.6" x="40" y="276" style="font-size:30px"> spindle gauge anvil பக்கம்;</text>
<text class="w a" data-t="0.6" x="40" y="322" style="font-size:30px"> அதன் பிறகு zero."</text>
<text class="m a" data-t="1.0" x="40" y="450" style="font-size:22px">MITUTOYO E12024 p.6 FIG. 1 · SCHEMATIC</text>''',
      cta=True, cta_t=1.6, cta_icon="send", cta_text=SEND),
])


# =====================================================================================================
# REEL 76: Outside micrometer dropped or struck hard – if the instrument is damaged due to being dropped or struck hard,
# or for any other reason, do not use it and contact the maker for repair; keep the spindle protected from impact.
# Target 28.2 s. CTA: SAVE. Hook format: (4) verbatim interview question. Options considered:
#   "Mic dropped. Use it?" (verbatim interview question; chosen: the micrometer already falling at frame 1, hits the
#       floor at 1.0 s with a red flash, "?" until the answer in scene 2 at 4.2 s; echoed in scene 5)
#   "Dropped mic: use ✗ / repair ✓" (wrong vs right – rejected: Reel 75 the slot before is wrong vs right)
#   "Dropped mic: 3-2-1, use it?" (countdown quiz – rejected: Reel 74 used it two slots before)
#   No specific number in the source for this rule, so the hook carries the instruction itself.
# Source (verified 13 Dec 2026; PDF downloaded through the Composio workbench and text-extracted):
#   Mitutoyo E12024 "Check Points for Measuring Instruments", printed p.3 (PDF p.7) Outside Micrometers:
#     During Use 3 "Make sure that the spindle is always protected from impact. (Photo 2)"
#     Note "If the instrument is damaged due to being dropped or struck hard, or for any other reason, do not use it
#       and contact us for repair."
#     After Use 1 "Check for damage to the micrometer and, if found, arrange for repair or replacement. Clean the
#       instrument."
#   The same note appears on the Holtest, bore gauge and caliper pages (pp.4, 6, 7, 8). The source gives no test for
#   judging drop damage; the caption states that as an assumption (shop QC / calibration procedure). Schematic.
#   Not next to another micrometer reel: Reel 74 (14 Dec 19:30) and Reel 75 (bore gauge) sit between.
def mic_side(x, y):
    """Schematic outside micrometer, side view, measuring axis horizontal (anvil left, thimble right)."""
    return f'''<path d="M{x + 40} {y}V{y + 90}Q{x + 40} {y + 150} {x + 120} {y + 150}H{x + 200}Q{x + 280} {y + 150} {x + 280} {y + 90}V{y + 20}"
 fill="none" stroke="#8FA6B8" stroke-width="30"/>
<rect x="{x + 24}" y="{y - 14}" width="60" height="28" fill="#C9D6E0" stroke="{LINE}" stroke-width="2"/>
<rect x="{x + 110}" y="{y - 12}" width="150" height="24" fill="#C9D6E0" stroke="{LINE}" stroke-width="2"/>
<rect x="{x + 260}" y="{y - 26}" width="110" height="52" rx="6" fill="#5F7E96" stroke="{LINE}" stroke-width="2"/>
<rect x="{x + 370}" y="{y - 16}" width="50" height="32" rx="4" fill="#5F7E96" stroke="{LINE}" stroke-width="2"/>'''


H76 = dict(hook="Mic dropped. Use it?", hsize=62, hook2="Interview கேள்வி – Mitutoyo பதில்", h2size=40, s=0, e=4.2, flash_t=1.0, svg=f'''
<text class="fig" x="24" y="44">OUTSIDE MICROMETER</text><text class="fig" x="754" y="44" text-anchor="end" style="fill:{OR}">SCHEMATIC</text>
<rect x="30" y="560" width="718" height="16" fill="#2E5878"/><text x="40" y="606" style="font:700 22px Inter" fill="{LAB}">FLOOR</text>
<g class="move" data-t="0" data-d="1.0" data-dy="225"><g class="shake" data-t="1.0">{mic_side(170, 160)}</g></g>
<g class="a shake" data-t="1.0"><text x="40" y="680" style="font:800 40px Inter" fill="{RED}">DROPPED / STRUCK HARD</text></g>
<g class="a blink" data-t="1.6"><text x="660" y="700" text-anchor="middle" style="font:800 96px Inter" fill="{OR}">?</text></g>''')

R76 = dict(id="76", slug="Micrometer_Dropped_Do_Not_Use", scenes=[
 H76,
 dict(s=4.2, e=11.2, tag="ANSWER  /  02", title="Damaged? Don't use it", tsize=62, sub="Send it for repair", ssize=50,
      svg=fig("OUTSIDE MICROMETERS · NOTE", "MITUTOYO E12024 p.3", orange=True) + code(40, 70, [
          [("DAMAGED BY A ", "#E6F0F7"), ("DROP", RED), (" OR ", "#E6F0F7"), ("HARD HIT", RED)],
          [("→ ", "#E6F0F7"), ("DO NOT USE IT", RED)],
          [("→ CONTACT THE MAKER FOR ", "#E6F0F7"), ("REPAIR", GRN)]], t0=0.2, dt=0.5, size=27, lh=64, w=698)
          + '<text class="m a" data-t="1.8" x="389" y="330" text-anchor="middle" style="font-size:20px">SAME NOTE ON THE HOLTEST, BORE GAUGE AND CALIPER PAGES</text>'
          + '<text class="m a" data-t="2.2" x="389" y="390" text-anchor="middle" style="font-size:20px">MITUTOYO E12024 · FOLLOW YOUR MODEL\'S MANUAL</text>',
      body="விழுந்து அல்லது அடிபட்டு damage ஆனால் – பயன்படுத்த வேண்டாம்.", body_t=2.4),
 dict(s=11.2, e=17.0, tag="CHECK  /  03", title="Protect, then check", tsize=70, sub="Mitutoyo E12024 p.3", ssize=48,
      svg=fig("DURING USE 3 · AFTER USE 1", "CHECKS", orange=True) + f'''
{checkrow(100, 1, "Spindle protected from impact", "Spindle-ல் அடி படக்கூடாது", 0.2)}
{checkrow(230, 2, "After use: check for damage", "வேலை முடிந்ததும் பாருங்கள்", 0.7)}
{checkrow(360, 3, "Found? Repair or replace", "Damage இருந்தால் repair", 1.2)}''',
      body="Spindle-ஐப் பாதுகாக்கவும்; damage இருந்தால் repair.", body_t=2.0),
 dict(s=17.0, e=22.8, tag="INTERVIEW  /  04", title="Mic fell. Use it?", tsize=76, sub="Say: check, don't guess", ssize=48,
      svg=fig("INTERVIEW ANSWER", "MITUTOYO E12024 p.3", orange=True) + code(40, 70, [
          [("Q: ", OR), ("THE MIC FELL. WILL YOU USE IT?", "#E6F0F7")],
          [("A: ", GRN), ("CHECK IT FOR DAMAGE FIRST", "#E6F0F7")],
          [("   ", GRN), ("DAMAGED → DON'T USE, REPAIR", "#E6F0F7")],
          [("   ", GRN), ("KEEP THE SPINDLE FROM IMPACT", "#E6F0F7")]], t0=0.2, dt=0.5, size=26, lh=60, w=698),
      body="Interview-ல்: \"Damage ஆனால் பயன்படுத்த மாட்டேன்; repair-க்கு.\"", body_t=2.4),
 dict(s=22.8, e=28.2, tag="REMEMBER  /  05", title="Dropped? Check it", tsize=78, sub="Damaged = do not use", ssize=48,
      svg=fig("OUTSIDE MICROMETER") + chip(40, 66, 214, "GUARD SPINDLE", 0.1, GRN, GRN) + chip(282, 66, 214, "DAMAGED? STOP", 0.2, RED, RED)
          + chip(524, 66, 214, "REPAIR IT", 0.3, GRN, GRN) + '''
<text class="w a" data-t="0.6" x="40" y="230" style="font-size:30px">"Micrometer விழுந்து damage ஆனால்</text>
<text class="w a" data-t="0.6" x="40" y="276" style="font-size:30px"> பயன்படுத்த வேண்டாம்;</text>
<text class="w a" data-t="0.6" x="40" y="322" style="font-size:30px"> repair-க்கு அனுப்புங்கள்."</text>
<text class="m a" data-t="1.0" x="40" y="450" style="font-size:22px">MITUTOYO E12024 p.3 · SCHEMATIC</text>''',
      cta=True, cta_t=1.6),
])

REELS = [R75, R76]
