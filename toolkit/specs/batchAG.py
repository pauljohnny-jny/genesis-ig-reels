from gen import *

SEND = "நண்பருக்கு அனுப்புங்கள்."


def box(x, y, w, h, stroke=LINE, sw=2, fill="#123A57", rx=12):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"/>'


def chip(x, y, w, lab, t, col="#fff", stroke=LINE):
    return (f'<g class="a" data-t="{t:.2f}">{box(x, y, w, 64, stroke, 3 if stroke != LINE else 2)}'
            f'<text x="{x + w/2:.0f}" y="{y + 43}" text-anchor="middle" style="font:700 24px Inter" fill="{col}">{esc(lab)}</text></g>')


# =====================================================================================================
# REEL 79: Digimatic Holtest (three-point bore micrometer) – if the measuring head is replaced, the accuracy
# specification is no longer guaranteed; for absolute measurement enter the preset value = setting ring calibration value.
# Target 28.2 s. CTA: SEND. Hook format: (4) verbatim interview question. Options considered:
#   "Head replaced – still in spec?" (interview question; chosen: the old measuring head already sliding off the body and
#       a new head sliding on at frame 1, "SPEC?" blinking; answered in scene 2 at 4.2 s: NO – the accuracy specification
#       is no longer guaranteed; echoed in scene 5)
#   "New head, same accuracy? 3-2-1" (countdown quiz – rejected: Reel 78 the slot before is the countdown)
#   "Swapped head = same spec ✗" (wrong vs right – rejected: Reel 80 the next slot is wrong vs right)
#   The source gives no reason and no error value, so none is claimed; only the documented statement is taught.
# Source (verified 15 Dec 2026; PDF downloaded through the Composio workbench, 3490721 bytes, SHA-256
#   f1c5acf6fd2aa33f76423fc23b812ae7469df8f3427524ed7354fcf9034e0ced, text extracted):
#   Mitutoyo E12024 "Check Points for Measuring Instruments" (mitutoyo.com/Images/E12024_Check_Points_for_Measuring_
#     Instruments.pdf), printed p.4 (PDF p.8) Digimatic Holtest (Three-point Bore Micrometers), Before Use:
#     1 "Remove dust or dirt from the contact surfaces."
#     3 "Perform the initial setting using the calibrated master gauge (if used)."
#     5 "Note that if the measuring head is replaced, the accuracy specification is no longer guaranteed."
#     7 "Enter the preset value (setting ring calibration value) if making absolute measurements."
#   Printed p.5 (PDF p.9) Holtest (Two-point/Three-point) repeats Before Use 5. Ø20.003 mm is an example ring value
#   only, labelled EXAMPLE. Different angle from Reel 70 (ratchet 5–6 times, same page). Schematic.
def holtest(x, y, head_dx=0, new=False):
    """Schematic Holtest, horizontal: thimble/ratchet on the left, sleeve, display body, measuring head with anvils on
    the right. The head is drawn at x + 330 + head_dx."""
    hx = x + 330 + head_dx
    col = "#C9D6E0" if not new else "#9FE0AE"
    return f'''<rect x="{x}" y="{y - 30}" width="70" height="60" rx="8" fill="#5F7E96" stroke="{LINE}" stroke-width="2"/>
<rect x="{x + 70}" y="{y - 22}" width="110" height="44" fill="#8FA6B8" stroke="{LINE}" stroke-width="2"/>
<rect x="{x + 180}" y="{y - 46}" width="150" height="92" rx="10" fill="#123A57" stroke="{LINE}" stroke-width="2"/>
<rect x="{x + 196}" y="{y - 30}" width="118" height="40" rx="4" fill="#0A2236" stroke="#2E5878" stroke-width="2"/>'''


def head(x, y, col="#C9D6E0", lab="HEAD"):
    return f'''<rect x="{x}" y="{y - 26}" width="120" height="52" rx="8" fill="{col}" stroke="{LINE}" stroke-width="2"/>
<path d="M{x + 120} {y - 18}l26 -18M{x + 120} {y + 18}l26 18M{x + 120} {y}h32" stroke="{OR}" stroke-width="8" stroke-linecap="round"/>
<text x="{x + 60}" y="{y + 8}" text-anchor="middle" style="font:700 20px Inter" fill="#0F2D44">{lab}</text>'''


H79 = dict(hook="Head replaced – still in spec?", hsize=56, hook2="Holtest interview கேள்வி", h2size=40, s=0, e=4.2, svg=f'''
<text class="fig" x="24" y="44">DIGIMATIC HOLTEST · 3-POINT</text><text class="fig" x="754" y="44" text-anchor="end" style="fill:{OR}">SCHEMATIC</text>
{holtest(40, 260)}
<g class="move" data-t="0" data-d="0.8" data-dx="230" data-dy="-150">{head(370, 260, "#C9D6E0", "OLD")}</g>
<g class="move" data-t="0.5" data-d="1.0" data-dx="-260" data-dy="-160">{head(630, 420, "#9FE0AE", "NEW")}</g>
<text x="389" y="560" text-anchor="middle" style="font:700 24px Inter" fill="{LAB}">MEASURING HEAD REPLACED</text>
<g class="a shake" data-t="1.4"><text x="389" y="650" text-anchor="middle" style="font:800 52px Inter" fill="{OR}">ACCURACY SPEC?</text></g>
<g class="a blink" data-t="1.8"><text x="700" y="720" text-anchor="middle" style="font:800 80px Inter" fill="{OR}">?</text></g>''')

R79 = dict(id="79", slug="Holtest_Head_Replaced_Spec", scenes=[
 H79,
 dict(s=4.2, e=11.2, tag="ANSWER  /  02", title="Not guaranteed", tsize=72, sub="Accuracy spec – after a new head", ssize=44,
      svg=fig("HOLTEST · BEFORE USE 5", "MITUTOYO E12024 p.4", orange=True) + code(40, 70, [
          [("MEASURING HEAD ", "#E6F0F7"), ("REPLACED", OR)],
          [("→ ACCURACY SPECIFICATION", "#E6F0F7")],
          [("  ", "#E6F0F7"), ("NO LONGER GUARANTEED", RED)],
          [("SAME NOTE: 2-POINT / 3-POINT p.5", "#E6F0F7")]], t0=0.2, dt=0.5, size=27, lh=62, w=698)
          + '<text class="m a" data-t="2.2" x="389" y="390" text-anchor="middle" style="font-size:20px">NO ERROR VALUE GIVEN · FOLLOW YOUR MODEL\'S MANUAL</text>',
      body="Head மாற்றினால், accuracy spec உறுதி இல்லை.", body_t=2.4),
 dict(s=11.2, e=17.0, tag="CHECK  /  03", title="Absolute? Preset it", tsize=66, sub="Mitutoyo E12024 p.4", ssize=48,
      svg=fig("BEFORE USE 1, 3, 7", "CHECKS", orange=True) + f'''
{checkrow(100, 1, "Clean the contact surfaces", "Dust, dirt-ஐத் துடையுங்கள்", 0.2)}
{checkrow(230, 2, "Initial setting: master", "Calibrated master gauge-ஆல்", 0.7)}
{checkrow(360, 3, "Preset = ring cal. value", "Absolute அளவுக்கு preset", 1.2)}
<text class="m a" data-t="1.6" x="389" y="470" text-anchor="middle" style="font-size:20px">EXAMPLE: RING CERTIFICATE Ø20.003 mm → PRESET 20.003</text>''',
      body="Setting ring-ன் calibration value-ஐ preset செய்யுங்கள்.", body_t=2.0),
 dict(s=17.0, e=22.8, tag="INTERVIEW  /  04", title="Head swapped?", tsize=80, sub="Say what the maker says", ssize=46,
      svg=fig("INTERVIEW ANSWER", "MITUTOYO E12024 p.4", orange=True) + code(40, 70, [
          [("Q: ", OR), ("HOLTEST HEAD REPLACED –", "#E6F0F7")],
          [("   ", OR), ("STILL IN SPEC?", "#E6F0F7")],
          [("A: ", GRN), ("SPEC NO LONGER GUARANTEED", "#E6F0F7")],
          [("   ", GRN), ("ABSOLUTE: PRESET = RING VALUE", "#E6F0F7")]], t0=0.2, dt=0.5, size=26, lh=60, w=698),
      body="Interview-ல்: \"Spec இனி guarantee இல்லை.\"", body_t=2.4),
 dict(s=22.8, e=28.2, tag="REMEMBER  /  05", title="New head ≠ same spec", tsize=70, sub="Mitutoyo: not guaranteed", ssize=46,
      svg=fig("DIGIMATIC HOLTEST") + chip(40, 66, 214, "HEAD REPLACED", 0.1, OR, OR) + chip(282, 66, 214, "SPEC ✗", 0.2, RED, RED)
          + chip(524, 66, 214, "PRESET = RING", 0.3, GRN, GRN) + '''
<text class="w a" data-t="0.6" x="40" y="230" style="font-size:30px">"Measuring head மாற்றினால்</text>
<text class="w a" data-t="0.6" x="40" y="276" style="font-size:30px"> accuracy specification</text>
<text class="w a" data-t="0.6" x="40" y="322" style="font-size:30px"> இனி guarantee இல்லை."</text>
<text class="m a" data-t="1.0" x="40" y="450" style="font-size:22px">MITUTOYO E12024 p.4 · SCHEMATIC</text>''',
      cta=True, cta_t=1.6, cta_icon="send", cta_text=SEND),
])


# =====================================================================================================
# REEL 80: Caliper outside faces light check – after cleaning, close the measuring faces and hold them to the light:
# outside faces are good if no light is seen; light means contamination or burrs (faces do not close together);
# inside faces are good if a small amount of light is seen.
# Target 28.2 s. CTA: SEND. Hook format: (3) wrong vs right. Options considered:
#   "Light between the jaws: OK?" (wrong vs right; chosen: the slider closing at frame 1, light rays appearing through the
#       closed outside jaws, the wrong verdict "LIGHT SEEN = GOOD ✗" in red at 1.0 s; answered in scene 2 at 4.2 s;
#       echoed in scene 5)
#   "Light or no light? 3-2-1" (countdown quiz – rejected: Reel 78 used it on 16 Dec)
#   "How do you check caliper jaws?" (interview question – rejected: Reel 79 the slot before; kept as scene 4)
#   The source gives no gap value for the light check, so none is shown; the hook shows the mistake itself.
# Source (verified 15 Dec 2026; same PDF, text extracted):
#   Mitutoyo E12024 printed p.8 (PDF p.12) ABSOLUTE Coolant Proof Calipers, Before Use:
#     2 "Move the slider all the way along the main beam to check whether the slider moves smoothly without jamming."
#     4 "After the battery is replaced, clean the measuring faces and bring them into contact. Then press the ORIGIN
#       button to perform the zero point setting."
#     5 "Close the measuring faces after cleaning, and check the following: • Outside measuring faces: They are in good
#       condition if light cannot be seen between them when they are held to the light. • If contamination or burrs
#       exist on the faces they will not close together and light will be seen between them. • Inside measuring faces:
#       They are in good condition if a small amount of light can be seen between them when they are held to the light."
#   The same check appears for ABSOLUTE Digimatic and dial calipers (PDF pp.13–14). Not next to Reel 78 (caliper
#   storage): Reel 79 sits between. Schematic; light gap exaggerated for visibility.
def jaws(x, y, gap=0, light=None, slide=None):
    """Schematic caliper outside jaws pointing down: fixed jaw at x, sliding jaw at x + 60 + gap; optional light rays
    through the gap fading in at `light`."""
    sx = x + 60 + gap
    mv = f' class="move" data-t="{slide[0]}" data-d="{slide[1]}" data-dx="{slide[2]}"' if slide else ""
    if slide:
        sx -= slide[2]
    rays = ""
    if light is not None:
        cx = x + 60 + gap / 2
        rays = (f'<g class="a" data-t="{light}"><rect x="{x + 60}" y="{y + 40}" width="{max(gap, 6)}" height="200" fill="#FFF3B0" opacity="0.9"/>'
                + "".join(f'<path d="M{cx} {y + 140}l{dx} {dy}" stroke="#FFE680" stroke-width="5" stroke-linecap="round"/>'
                          for dx, dy in [(-90, -60), (-110, 0), (-90, 60), (90, -60), (110, 0), (90, 60)]) + '</g>')
    return f'''<rect x="{x - 200}" y="{y - 30}" width="560" height="44" rx="6" fill="#8FA6B8" stroke="{LINE}" stroke-width="2"/>
<path d="M{x} {y + 14}h60v226l-60 -40z" fill="#C9D6E0" stroke="{LINE}" stroke-width="2"/>
{rays}<g{mv}><path d="M{sx} {y + 14}h60v186l-60 40z" fill="#C9D6E0" stroke="{LINE}" stroke-width="2"/>
<rect x="{sx}" y="{y - 46}" width="150" height="76" rx="8" fill="#5F7E96" stroke="{LINE}" stroke-width="2"/></g>'''


H80 = dict(hook="Light between the jaws: OK?", hsize=56, hook2="மூடிய jaws இடையே வெளிச்சம்", h2size=40, s=0, e=4.2, flash_t=1.0, svg=f'''
<text class="fig" x="24" y="44">CALIPER · OUTSIDE FACES CLOSED</text><text class="fig" x="754" y="44" text-anchor="end" style="fill:{OR}">EXAGGERATED</text>
{jaws(300, 170, gap=18, light=0.9, slide=(0, 0.9, -90))}
<text x="389" y="500" text-anchor="middle" style="font:700 22px Inter" fill="{LAB}">HELD TO THE LIGHT</text>
<g class="a shake" data-t="1.0"><rect x="60" y="540" width="658" height="96" rx="16" fill="#3A1A1A" stroke="{RED}" stroke-width="3"/>
<text x="389" y="604" text-anchor="middle" style="font:800 44px Inter" fill="{RED}">LIGHT SEEN = GOOD ✗</text></g>
<g class="a blink" data-t="1.6"><text x="700" y="720" text-anchor="middle" style="font:800 80px Inter" fill="{OR}">?</text></g>''')

R80 = dict(id="80", slug="Caliper_Faces_Light_Check", scenes=[
 H80,
 dict(s=4.2, e=11.2, tag="ANSWER  /  02", title="Outside: no light", tsize=72, sub="Light = dirt or burrs", ssize=52,
      svg=fig("CALIPERS · BEFORE USE 5", "MITUTOYO E12024 p.8", orange=True) + code(40, 70, [
          [("OUTSIDE FACES: ", "#E6F0F7"), ("NO LIGHT = GOOD", GRN)],
          [("LIGHT SEEN → ", "#E6F0F7"), ("CONTAMINATION / BURRS", RED)],
          [("  (FACES DO NOT CLOSE)", "#E6F0F7")],
          [("INSIDE FACES: ", "#E6F0F7"), ("A LITTLE LIGHT = GOOD", GRN)]], t0=0.2, dt=0.5, size=26, lh=62, w=698)
          + '<text class="m a" data-t="2.2" x="389" y="390" text-anchor="middle" style="font-size:20px">CLEAN FIRST · CLOSE · HOLD TO THE LIGHT</text>',
      body="Outside faces இடையே வெளிச்சம் தெரியக்கூடாது.", body_t=2.4),
 dict(s=11.2, e=17.0, tag="CHECK  /  03", title="Before use", tsize=80, sub="Mitutoyo E12024 p.8", ssize=48,
      svg=fig("BEFORE USE 2, 4, 5", "CHECKS", orange=True) + f'''
{checkrow(100, 1, "Slider: smooth, no jamming", "Beam முழுவதும் நகர்த்திப் பாருங்கள்", 0.2)}
{checkrow(230, 2, "Clean faces, then close", "சுத்தம் செய்து, மூடுங்கள்", 0.7)}
{checkrow(360, 3, "New battery: ORIGIN zero", "Faces தொட்டு ORIGIN அழுத்துங்கள்", 1.2)}''',
      body="சுத்தம் செய்த பிறகே light check.", body_t=2.0),
 dict(s=17.0, e=22.8, tag="INTERVIEW  /  04", title="How do you check?", tsize=74, sub="Say clean, close, light", ssize=46,
      svg=fig("INTERVIEW ANSWER", "MITUTOYO E12024 p.8", orange=True) + code(40, 70, [
          [("Q: ", OR), ("HOW DO YOU CHECK THE JAWS?", "#E6F0F7")],
          [("A: ", GRN), ("CLEAN, CLOSE, HOLD TO LIGHT", "#E6F0F7")],
          [("   ", GRN), ("OUTSIDE: NO LIGHT = GOOD", "#E6F0F7")],
          [("   ", GRN), ("LIGHT = DIRT OR BURRS", "#E6F0F7")]], t0=0.2, dt=0.5, size=26, lh=60, w=698),
      body="Interview-ல்: \"வெளிச்சம் தெரிந்தால் dirt அல்லது burr.\"", body_t=2.4),
 dict(s=22.8, e=28.2, tag="REMEMBER  /  05", title="Light seen ≠ good", tsize=76, sub="Outside faces: no light", ssize=48,
      svg=fig("CALIPER FACES") + chip(40, 66, 214, "CLEAN", 0.1, GRN, GRN) + chip(282, 66, 214, "NO LIGHT ✓", 0.2, GRN, GRN)
          + chip(524, 66, 214, "LIGHT = BURRS", 0.3, OR, OR) + '''
<text class="w a" data-t="0.6" x="40" y="230" style="font-size:30px">"Outside faces-ஐ மூடி light-க்கு</text>
<text class="w a" data-t="0.6" x="40" y="276" style="font-size:30px"> எதிரே பாருங்கள் – வெளிச்சம்</text>
<text class="w a" data-t="0.6" x="40" y="322" style="font-size:30px"> தெரியக்கூடாது."</text>
<text class="m a" data-t="1.0" x="40" y="450" style="font-size:22px">MITUTOYO E12024 p.8 · SCHEMATIC</text>''',
      cta=True, cta_t=1.6, cta_icon="send", cta_text=SEND),
])

REELS = [R79, R80]
