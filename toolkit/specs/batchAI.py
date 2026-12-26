from gen import *


def box(x, y, w, h, stroke=LINE, sw=2, fill="#123A57", rx=12):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"/>'


def chip(x, y, w, lab, t, col="#fff", stroke=LINE):
    return (f'<g class="a" data-t="{t:.2f}">{box(x, y, w, 64, stroke, 3 if stroke != LINE else 2)}'
            f'<text x="{x + w/2:.0f}" y="{y + 43}" text-anchor="middle" style="font:700 24px Inter" fill="{col}">{esc(lab)}</text></g>')


# =====================================================================================================
# REEL 83: Height gauge after use – when the gauge will not be used for some time, leave the scriber UNCLAMPED and
# JUST ABOVE, but NOT TOUCHING, the surface plate (source reason: avoid personal injury by accidental contact with the
# scriber tip); never let the scriber protrude over the edge of the surface plate; carry with both hands (one on the
# slider, one on the base).
# Target 28.2 s. CTA: SEND. Hook format: (4) verbatim interview question. Options considered:
#   "Height gauge done: scriber where?" (interview question; chosen: slider already lowering the scriber towards the
#       plate at frame 1, three parking options flash up; answered in scene 2 at 4.2 s – unclamped, just above, not
#       touching; echoed in scene 5)
#   "Scriber resting on the plate ✗" (wrong vs right – rejected: Reel 84, the next slot, uses wrong vs right)
#   "Clamp it or leave it? 3-2-1" (countdown quiz – rejected: Reel 82 used it on 18 Dec)
#   Only the source's own reason (personal injury from the scriber tip) is given; no gap value is claimed.
# Source (verified 17 Dec 2026; PDF fetched through the Composio workbench, 3490721 bytes, SHA-256
#   f1c5acf6fd2aa33f76423fc23b812ae7469df8f3427524ed7354fcf9034e0ced, same file as 14–16 Dec, text extracted):
#   Mitutoyo E12024 "Check Points for Measuring Instruments", Height Gages: Digimatic (printed p.14), ABSOLUTE Digimatic
#   (p.15), Vernier (p.16), Dial (p.17):
#     After Use 2 "When the height gage will not be used for some time leave the scriber unclamped and just above, but
#       not touching, the surface plate. This is to avoid risk of personal injury by accidental contact with the scriber tip."
#     After Use 3 "Be especially careful not to let the scriber protrude over the edge of the surface plate at any time."
#     Before Use * "When carrying the instrument hold it with both hands with one on the slider, and the other on the base."
#     Before Use 1 "Set the scriber as close to the (main) column as possible."
#   Different angle from Reel 67 (height gauge during use: lower the slider slowly). Schematic.
def height_gauge(x, y, drop=None):
    """Schematic height gauge on a surface plate: base, column, slider with scriber pointing right.
    y = top surface of the plate. drop=(t, d, dy) animates the slider/scriber down by dy."""
    mv = f' class="move" data-t="{drop[0]}" data-d="{drop[1]}" data-dy="{drop[2]}"' if drop else ""
    return f'''<rect x="{x - 60}" y="{y}" width="640" height="34" rx="4" fill="#4A5A66" stroke="{LINE}" stroke-width="2"/>
<text x="{x + 260}" y="{y + 25}" text-anchor="middle" style="font:700 18px Inter" fill="#D8E4EE">SURFACE PLATE</text>
<rect x="{x}" y="{y - 40}" width="150" height="40" rx="6" fill="#5F7E96" stroke="{LINE}" stroke-width="2"/>
<rect x="{x + 55}" y="{y - 330}" width="40" height="290" fill="#8FA6B8" stroke="{LINE}" stroke-width="2"/>
<g{mv}><rect x="{x + 35}" y="{y - 230}" width="80" height="60" rx="8" fill="#C9D6E0" stroke="{LINE}" stroke-width="2"/>
<rect x="{x + 115}" y="{y - 212}" width="150" height="16" fill="#E6F0F7" stroke="{LINE}" stroke-width="2"/>
<path d="M{x + 265} {y - 212}l26 8l-26 8z" fill="{OR}" stroke="{LINE}" stroke-width="2"/></g>'''


H83 = dict(hook="Height gauge done: scriber where?", hsize=46, hook2="Interview கேள்வி – பதில்?", h2size=40, s=0, e=4.2, svg=f'''
<text class="fig" x="24" y="44">HEIGHT GAUGE · AFTER USE</text><text class="fig" x="754" y="44" text-anchor="end" style="fill:{OR}">SCHEMATIC</text>
<g transform="translate(60 0)">{height_gauge(80, 470, drop=(0, 1.6, 150))}</g>
<g style="font:700 26px Inter" fill="#fff">
<g class="a" data-t="0.6">{box(40, 560, 220, 130)}<text x="150" y="612" text-anchor="middle">A</text><text x="150" y="652" text-anchor="middle" style="font:600 22px Inter" fill="#9FC3DD">ON THE PLATE</text></g>
<g class="a" data-t="0.9">{box(279, 560, 220, 130)}<text x="389" y="612" text-anchor="middle">B</text><text x="389" y="652" text-anchor="middle" style="font:600 22px Inter" fill="#9FC3DD">CLAMPED, HIGH</text></g>
<g class="a" data-t="1.2">{box(518, 560, 220, 130)}<text x="628" y="612" text-anchor="middle">C</text><text x="628" y="652" text-anchor="middle" style="font:600 22px Inter" fill="#9FC3DD">JUST ABOVE</text></g></g>
<g class="a blink" data-t="1.6"><text x="700" y="120" text-anchor="middle" style="font:800 80px Inter" fill="{OR}">?</text></g>''')

R83 = dict(id="83", slug="Height_Gauge_Scriber_Parking", scenes=[
 H83,
 dict(s=4.2, e=11.2, tag="ANSWER  /  02", title="C: just above", tsize=78, sub="Unclamped, not touching", ssize=50,
      svg=fig("AFTER USE 2", "MITUTOYO E12024 pp.14–17", orange=True) + code(40, 70, [
          [("NOT USED FOR SOME TIME →", "#E6F0F7")],
          [("SCRIBER ", "#E6F0F7"), ("UNCLAMPED", GRN)],
          [("JUST ABOVE THE PLATE", GRN)],
          [("BUT ", "#E6F0F7"), ("NOT TOUCHING", OR), (" IT", "#E6F0F7")]], t0=0.2, dt=0.5, size=27, lh=62, w=698)
          + '<text class="m a" data-t="2.2" x="389" y="390" text-anchor="middle" style="font-size:22px">REASON (SOURCE): AVOID INJURY FROM THE SCRIBER TIP</text>',
      body="Scriber-ஐ clamp செய்யாமல், plate-க்குச் சற்று மேலே.", body_t=2.4),
 dict(s=11.2, e=17.0, tag="CHECK  /  03", title="Also check", tsize=84, sub="Mitutoyo E12024 p.14", ssize=48,
      svg=fig("AFTER USE 3 · BEFORE USE", "CHECKS", orange=True) + f'''
{checkrow(100, 1, "Tip never past plate edge", "Plate ஓரத்துக்கு வெளியே நீட்டக்கூடாது", 0.2)}
{checkrow(230, 2, "Carry with both hands", "ஒரு கை slider, ஒரு கை base", 0.7)}
{checkrow(360, 3, "Scriber close to column", "Before Use 1: column அருகே", 1.2)}''',
      body="Scriber tip plate ஓரத்தைத் தாண்டக்கூடாது.", body_t=2.0),
 dict(s=17.0, e=22.8, tag="INTERVIEW  /  04", title="Scriber where?", tsize=84, sub="Say it in one line", ssize=50,
      svg=fig("INTERVIEW ANSWER", "MITUTOYO E12024 p.14", orange=True) + code(40, 70, [
          [("Q: ", OR), ("HEIGHT GAUGE NOT IN USE –", "#E6F0F7")],
          [("   ", OR), ("WHERE IS THE SCRIBER?", "#E6F0F7")],
          [("A: ", GRN), ("UNCLAMPED, JUST ABOVE THE", "#E6F0F7")],
          [("   ", GRN), ("PLATE, NOT TOUCHING IT", "#E6F0F7")]], t0=0.2, dt=0.5, size=27, lh=60, w=698),
      body="Interview-ல்: \"Unclamped, just above, not touching.\"", body_t=2.4),
 dict(s=22.8, e=28.2, tag="REMEMBER  /  05", title="Just above: C", tsize=80, sub="Not on the plate", ssize=50,
      svg=fig("HEIGHT GAUGE") + chip(40, 66, 214, "UNCLAMPED", 0.1, GRN, GRN) + chip(282, 66, 214, "JUST ABOVE", 0.2, GRN, GRN)
          + chip(524, 66, 214, "NOT TOUCHING", 0.3, OR, OR) + '''
<text class="w a" data-t="0.6" x="40" y="230" style="font-size:30px">"வேலை முடிந்ததும் scriber-ஐ</text>
<text class="w a" data-t="0.6" x="40" y="276" style="font-size:30px"> clamp செய்யாமல், plate-ஐத்</text>
<text class="w a" data-t="0.6" x="40" y="322" style="font-size:30px"> தொடாமல் சற்று மேலே வையுங்கள்."</text>
<text class="m a" data-t="1.0" x="40" y="450" style="font-size:24px">MITUTOYO E12024 pp.14–17 · SCHEMATIC</text>''',
      cta=True, cta_t=1.6, cta_icon="send", cta_text="நண்பருக்கு அனுப்புங்கள்."),
])


# =====================================================================================================
# REEL 84: Dial test indicator – use the stylus with the standard length for the model; otherwise a large measuring
# error may be caused.
# Target 28.2 s. CTA: SAVE. Hook format: (3) wrong vs right. Options considered:
#   "Longer stylus, same reading? ✗" (wrong vs right; chosen: a long stylus swaps in at frame 1, red
#       "ANY STYLUS = SAME READING ✗" with flash at 1.0 s; answered in scene 2 at 4.2 s – standard length for the model;
#       echoed in scene 5)
#   "Which stylus do you fit?" (interview question – rejected: Reel 83, the slot before, uses it; kept as scene 4)
#   "Stylus length: 3-2-1" (countdown quiz – rejected: Reel 82 used it on 18 Dec)
#   The source gives no error value and no reason, so none is claimed. Cosine effect (< 10°) is Reel 42; only
#   referenced here.
# Source (verified 17 Dec 2026; same PDF, text extracted):
#   Mitutoyo E12024 printed p.20 (PDF p.24) Dial Test Indicators (Lever-operated Dial Indicators):
#     Before Use 1 "Clean the contact point with a dry cloth."
#     Before Use 2 "Move the stylus throughout its range to check that the movement is smooth without stickiness or jamming."
#     Before Use 3 "Be sure to use the stylus with standard length according to models, otherwise a large measuring
#       error may be caused. (Fig. 1)"
#     During Use 1 "Use a holding fixture that will not deflect significantly during normal use. (Fig. 2)"
#     During Use 2 "Do not disassemble or modify the indicator. Failure to observe this may cause inaccuracy or malfunction."
#     During Use 3 angle < 10° → the scale-factor change can be ignored (cosine table; Reel 42).
#   Not next to Reel 42 (20 Nov). Schematic; stylus lengths exaggerated.
def dti(x, y, length=130, swap=None):
    """Schematic dial test indicator: body with dial, stylus to the left. length = stylus length in px."""
    st = (f'<rect x="{x - 20 - length}" y="{y - 5}" width="{length}" height="10" rx="4" fill="#E6F0F7" stroke="{LINE}" stroke-width="1.5"/>'
          f'<circle cx="{x - 20 - length}" cy="{y}" r="10" fill="{GRN}" stroke="{LINE}" stroke-width="2"/>')
    return f'''<rect x="{x - 24}" y="{y - 14}" width="34" height="28" rx="6" fill="#8FA6B8" stroke="{LINE}" stroke-width="2"/>
{st}<rect x="{x}" y="{y - 60}" width="210" height="120" rx="20" fill="#5F7E96" stroke="{LINE}" stroke-width="2"/>
<circle cx="{x + 140}" cy="{y}" r="50" fill="#E6F0F7" stroke="{LINE}" stroke-width="3"/>
<path d="M{x + 140} {y}l-28 -34" stroke="{RED}" stroke-width="4" stroke-linecap="round"/>
<rect x="{x + 210}" y="{y - 10}" width="60" height="20" fill="#8FA6B8" stroke="{LINE}" stroke-width="2"/>'''


H84 = dict(hook="Longer stylus, same reading? ✗", hsize=54, hook2="Stylus மாற்றினால் reading?", h2size=40, s=0, e=4.2, flash_t=1.0, svg=f'''
<text class="fig" x="24" y="44">DIAL TEST INDICATOR</text><text class="fig" x="754" y="44" text-anchor="end" style="fill:{OR}">EXAGGERATED</text>
<g class="move" data-t="0" data-d="1.0" data-dx="-60">{dti(470, 200, length=250)}<path d="M{470 - 20 - 130} 250h130" stroke="{GRN}" stroke-width="3" stroke-dasharray="8 6"/><text x="{470 - 20 - 65}" y="280" text-anchor="middle" style="font:700 18px Inter" fill="{GRN}">STANDARD</text><path d="M{470 - 20 - 250} 162h250" stroke="{RED}" stroke-width="3"/><text x="{470 - 20 - 125}" y="150" text-anchor="middle" style="font:700 18px Inter" fill="{RED}">FITTED</text></g>
<g class="a" data-t="0.4"><rect x="160" y="310" width="460" height="40" rx="8" fill="#123A57" stroke="{OR}" stroke-width="2"/>
<text x="390" y="338" text-anchor="middle" style="font:700 22px Inter" fill="{OR}">NON-STANDARD LONG STYLUS FITTED</text></g>
<g class="a shake" data-t="1.0"><rect x="40" y="420" width="698" height="96" rx="16" fill="#3A1A1A" stroke="{RED}" stroke-width="3"/>
<text x="389" y="484" text-anchor="middle" style="font:800 40px Inter" fill="{RED}">ANY STYLUS = SAME READING ✗</text></g>
<text class="a" data-t="1.4" x="389" y="600" text-anchor="middle" style="font:700 26px Inter" fill="{LAB}">STANDARD LENGTH FOR THE MODEL ✓</text>
<g class="a blink" data-t="1.6"><text x="700" y="710" text-anchor="middle" style="font:800 80px Inter" fill="{OR}">?</text></g>''')

R84 = dict(id="84", slug="DTI_Standard_Length_Stylus", scenes=[
 H84,
 dict(s=4.2, e=11.2, tag="ANSWER  /  02", title="Standard length", tsize=74, sub="Per model – else large error", ssize=46,
      svg=fig("DTI · BEFORE USE 3", "MITUTOYO E12024 p.20", orange=True) + code(40, 70, [
          [("USE THE STYLUS WITH ", "#E6F0F7"), ("STANDARD", GRN)],
          [("LENGTH ", GRN), ("FOR THE MODEL", "#E6F0F7")],
          [("OTHER LENGTH → ", "#E6F0F7"), ("LARGE ERROR", RED)],
          [("  (MAY BE CAUSED)", "#E6F0F7")]], t0=0.2, dt=0.5, size=27, lh=62, w=698)
          + '<text class="m a" data-t="2.2" x="389" y="390" text-anchor="middle" style="font-size:22px">NO ERROR VALUE GIVEN · CHECK YOUR MODEL&apos;S MANUAL</text>',
      body="அந்த model-க்கான standard length stylus மட்டும்.", body_t=2.4),
 dict(s=11.2, e=17.0, tag="CHECK  /  03", title="Also check", tsize=84, sub="Mitutoyo E12024 p.20", ssize=48,
      svg=fig("BEFORE / DURING USE", "CHECKS", orange=True) + f'''
{checkrow(100, 1, "Contact point: dry cloth", "Dry cloth-ஆல் துடையுங்கள்", 0.2)}
{checkrow(230, 2, "Stylus moves smoothly", "Range முழுவதும், jamming இல்லை", 0.7)}
{checkrow(360, 3, "Rigid holder, no modifying", "Deflect ஆகாத fixture", 1.2)}''',
      body="Holder வளையக்கூடாது; indicator-ஐ modify செய்யக்கூடாது.", body_t=2.0),
 dict(s=17.0, e=22.8, tag="INTERVIEW  /  04", title="Which stylus?", tsize=84, sub="Say standard length", ssize=50,
      svg=fig("INTERVIEW ANSWER", "MITUTOYO E12024 p.20", orange=True) + code(40, 70, [
          [("Q: ", OR), ("WHICH STYLUS ON A DTI?", "#E6F0F7")],
          [("A: ", GRN), ("STANDARD LENGTH FOR", "#E6F0F7")],
          [("   ", GRN), ("THAT MODEL – ELSE A", "#E6F0F7")],
          [("   ", GRN), ("LARGE ERROR MAY BE CAUSED", "#E6F0F7")]], t0=0.2, dt=0.5, size=27, lh=60, w=698)
          + '<text class="m a" data-t="2.4" x="389" y="390" text-anchor="middle" style="font-size:22px">ANGLE &lt; 10°: COSINE EFFECT – REEL 42</text>',
      body="Interview-ல்: \"Model-ன் standard length stylus.\"", body_t=2.4),
 dict(s=22.8, e=28.2, tag="REMEMBER  /  05", title="Same reading? ✗", tsize=80, sub="Standard stylus ✓", ssize=50,
      svg=fig("DIAL TEST INDICATOR") + chip(40, 66, 214, "STANDARD ✓", 0.1, GRN, GRN) + chip(282, 66, 214, "LONGER ✗", 0.2, RED, RED)
          + chip(524, 66, 214, "SHORTER ✗", 0.3, RED, RED) + '''
<text class="w a" data-t="0.6" x="40" y="230" style="font-size:30px">"DTI-ல் அந்த model-க்கான</text>
<text class="w a" data-t="0.6" x="40" y="276" style="font-size:30px"> standard length stylus மட்டும்;</text>
<text class="w a" data-t="0.6" x="40" y="322" style="font-size:30px"> வேறு நீளம் = பெரிய error."</text>
<text class="m a" data-t="1.0" x="40" y="450" style="font-size:24px">MITUTOYO E12024 p.20 · SCHEMATIC</text>''',
      cta=True, cta_t=1.6),
])

REELS = [R83, R84]
