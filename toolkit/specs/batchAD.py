from gen import *


def box(x, y, w, h, stroke=LINE, sw=2, fill="#123A57", rx=12):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"/>'


def chip(x, y, w, lab, t, col="#fff", stroke=LINE):
    return (f'<g class="a" data-t="{t:.2f}">{box(x, y, w, 64, stroke, 3 if stroke != LINE else 2)}'
            f'<text x="{x + w/2:.0f}" y="{y + 43}" text-anchor="middle" style="font:700 24px Inter" fill="{col}">{esc(lab)}</text></g>')


# =====================================================================================================
# REEL 73: Bore gauge – to insert the bore gauge into the hole to be measured, or a setting ring, tilt the handle so that
# the guides enter first, followed by the anvil.
# Target 28.2 s. CTA: SAVE. Hook format: (1) cold-open demo. Options considered:
#   "Anvil first into the bore?" (cold-open demo; chosen: the gauge head already moving down into the bore anvil-first
#       at frame 1, red "ANVIL FIRST ✗", then the handle tilted the other way with "GUIDES FIRST ✓" inside the hook;
#       answered in scene 2 at 4.2 s; echoed in scene 5)
#   "Which end goes in first? 3-2-1" (countdown quiz – rejected: Reel 74 the next slot is the countdown)
#   "How do you insert a bore gauge?" (interview question – rejected: Reel 72 the slot before is the interview question;
#       kept as scene 4)
# Source (verified 12 Dec 2026; PDF downloaded through the Composio workbench and text-extracted):
#   Mitutoyo E12024 "Check Points for Measuring Instruments" (mitutoyo.com/Images/E12024_Check_Points_for_Measuring_
#     Instruments.pdf), printed p.6 (PDF p.10) Bore Gages:
#     During Use 1 "To insert the bore gage into the hole to be measured, or a setting ring, tilt the handle so that the
#       guides enter first followed by the anvil as shown. (Fig. 3)"
#     Before Use 1 "Clean the contact point and anvil with a dry cloth." 2 "Securely tighten the clamp screw to lock the
#       gage in position. If the gage still moves, clean the gage stem and clamp screw." 3 "Set the zero point before
#       starting measurement."
#   No reason is given in the source, so none is claimed. Schematic; tilt angle exaggerated. Different angle from Reel 48
#   (zero in the setting ring, read at the turning point). The setting-with-a-vertical-micrometer point (Before Use 3)
#   stays in the queue as its own topic.
BX0, BX1 = 250, 530   # bore walls (inner faces)


def bore(top=300, bot=700):
    return f'''<rect x="{BX0 - 120}" y="{top}" width="120" height="{bot - top}" fill="#2E5878" stroke="{LINE}" stroke-width="3"/>
<rect x="{BX1}" y="{top}" width="120" height="{bot - top}" fill="#2E5878" stroke="{LINE}" stroke-width="3"/>
<text x="{BX0 - 60}" y="{top - 14}" text-anchor="middle" style="font:700 20px Inter" fill="{LAB}">BORE / RING</text>'''


def gauge(cx, cy, ang):
    """Schematic bore gauge head (side view): guide + contact point on the left end, anvil on the right end, handle up.
    ang: tilt in degrees (negative = left end down)."""
    return f'''<g transform="rotate({ang} {cx} {cy})">
<path d="M{cx} {cy - 8}v-150" stroke="{STEEL}" stroke-width="22"/>
<rect x="{cx - 105}" y="{cy - 16}" width="210" height="32" rx="8" fill="#C9D6E0" stroke="{LINE}" stroke-width="2"/>
<path d="M{cx - 105} {cy - 22}l-14 10v24l14 10" fill="{GRN}" stroke="{LINE}" stroke-width="2"/>
<rect x="{cx + 105}" y="{cy - 9}" width="14" height="18" fill="{OR}" stroke="{LINE}" stroke-width="2"/>
</g>'''


H73 = dict(hook="Anvil first into the bore?", hsize=62, hook2="தவறு – guide முதலில் உள்ளே", h2size=40, s=0, e=4.2, flash_t=1.0, svg=f'''
<text class="fig" x="24" y="44">BORE GAUGE</text><text class="fig" x="754" y="44" text-anchor="end" style="fill:{OR}">SCHEMATIC · TILT EXAGGERATED</text>
{bore(340, 610)}
<g class="until" data-end="2.0"><g class="move" data-t="0" data-d="1.6" data-dy="150">{gauge(390, 250, 22)}</g></g>
<g class="a" data-t="2.0"><g class="move" data-t="2.0" data-d="1.6" data-dy="150">{gauge(390, 250, -22)}</g></g>
<g style="font:700 22px Inter"><text x="40" y="110" fill="{GRN}">GUIDE + CONTACT</text><text x="738" y="110" text-anchor="end" fill="{OR}">ANVIL</text></g>
<g class="a shake" data-t="1.0"><text x="40" y="680" style="font:800 40px Inter" fill="{RED}">ANVIL FIRST</text></g>{cross(340, 666, 1.2)}
<g class="a" data-t="2.4"><text x="40" y="736" style="font:800 40px Inter" fill="{GRN}">GUIDES FIRST, THEN ANVIL</text></g>{tick(620, 722, 2.6)}''')

R73 = dict(id="73", slug="Bore_Gauge_Insert_Guides_First", scenes=[
 H73,
 dict(s=4.2, e=11.2, tag="ANSWER  /  02", title="Guides first, then anvil", tsize=60, sub="Tilt the handle", ssize=50,
      svg=fig("BORE GAGES · DURING USE 1", "MITUTOYO E12024 p.6", orange=True) + code(40, 70, [
          [("1. TILT THE ", "#E6F0F7"), ("HANDLE", OR)],
          [("2. ", "#E6F0F7"), ("GUIDES", GRN), (" ENTER FIRST", "#E6F0F7")],
          [("3. THEN THE ", "#E6F0F7"), ("ANVIL", OR)]], t0=0.2, dt=0.5, size=28, lh=64, w=698)
          + '<text class="m a" data-t="1.8" x="389" y="330" text-anchor="middle" style="font-size:20px">SAME RULE: THE BORE YOU MEASURE AND THE SETTING RING</text>'
          + '<text class="m a" data-t="2.2" x="389" y="390" text-anchor="middle" style="font-size:20px">MITUTOYO BORE GAGE · FOLLOW YOUR MODEL\'S MANUAL</text>',
      body="Handle-ஐச் சாய்த்து, guide முதலில் உள்ளே; பிறகு anvil.", body_t=2.4),
 dict(s=11.2, e=17.0, tag="CHECK  /  03", title="Before you insert it", tsize=72, sub="Mitutoyo E12024 p.6", ssize=48,
      svg=fig("BORE GAGES · BEFORE USE", "CHECKS", orange=True) + f'''
{checkrow(100, 1, "Contact point + anvil clean", "Dry cloth-ஆல் துடையுங்கள்", 0.2)}
{checkrow(230, 2, "Clamp screw tight", "Gauge நகரக்கூடாது", 0.7)}
{checkrow(360, 3, "Zero set first", "அளக்கும் முன் zero", 1.2)}''',
      body="Clean, clamp, zero – அதன் பிறகே bore-க்குள்.", body_t=2.0),
 dict(s=17.0, e=22.8, tag="INTERVIEW  /  04", title="How does it go in?", tsize=72, sub="Say the order", ssize=50,
      svg=fig("INTERVIEW ANSWER", "MITUTOYO E12024 p.6", orange=True) + code(40, 70, [
          [("Q: ", OR), ("HOW DO YOU INSERT A BORE GAUGE?", "#E6F0F7")],
          [("A: ", GRN), ("TILT THE HANDLE", "#E6F0F7")],
          [("   ", GRN), ("GUIDES FIRST, THEN THE ANVIL", "#E6F0F7")],
          [("   ", GRN), ("BORE OR SETTING RING", "#E6F0F7")]], t0=0.2, dt=0.5, size=27, lh=60, w=698),
      body="Interview-ல்: \"Handle சாய்த்து, guide முதலில், பிறகு anvil.\"", body_t=2.4),
 dict(s=22.8, e=28.2, tag="REMEMBER  /  05", title="Not anvil first", tsize=76, sub="Guides first, then anvil", ssize=48,
      svg=fig("BORE GAUGE INSERTION") + chip(40, 66, 214, "TILT HANDLE", 0.1, OR, OR) + chip(282, 66, 214, "GUIDES FIRST", 0.2, GRN, GRN)
          + chip(524, 66, 214, "THEN ANVIL", 0.3, GRN, GRN) + '''
<text class="w a" data-t="0.6" x="40" y="230" style="font-size:30px">"Bore அல்லது setting ring-க்குள்</text>
<text class="w a" data-t="0.6" x="40" y="276" style="font-size:30px"> handle-ஐச் சாய்த்து, guide முதலில்,</text>
<text class="w a" data-t="0.6" x="40" y="322" style="font-size:30px"> பிறகு anvil."</text>
<text class="m a" data-t="1.0" x="40" y="450" style="font-size:22px">MITUTOYO E12024 p.6 · SCHEMATIC</text>''',
      cta=True, cta_t=1.6),
])


# =====================================================================================================
# REEL 74: Outside micrometer (0.01 mm graduation) – the width of the graduation lines represents approximately 2 µm, to
# aid in reading to the nearest 1 µm.
# Target 28.2 s. CTA: SAVE. Hook format: (2) countdown quiz. Options considered:
#   "Line width: 2 or 10 µm?" (countdown quiz; chosen: thimble lines already scrolling past the index line at frame 1,
#       3-2-1 ring with the two options, answered in scene 2 at 4.2 s; echoed in scene 5)
#   "6.25 or 6.252?" (wrong vs right – rejected: Reel 73's cold open and Reel 71 nearby; also too close to Reel 64)
#   "Can a 0.01 mm mic show 1 µm?" (interview question – rejected: Reel 72 used it two slots before; kept as scene 4)
# Source (verified 12 Dec 2026; PDF downloaded through the Composio workbench and text-extracted):
#   Mitutoyo E12024 "Check Points for Measuring Instruments", printed p.3 (PDF p.7) Outside Micrometers, During Use:
#     1 "Read the graduations seen directly from above to avoid parallax error. (Fig. 2)"
#     2 "The width of the graduation lines represent approximately 2μm to aid in reading to the nearest 1μm. (Fig. 3)"
#     Fig. 3: index line on sleeve vs thimble graduation, "Approx. +1μm" and "Approx. +2μm".
#   1 thimble division = 0.01 mm = 10 µm (Reel 15). The 1 µm reading is an estimate; it is not a statement of the
#   instrument's accuracy (follow the micrometer's specification). Lines drawn magnified, exaggerated for visibility.
#   Example 6.25 → ≈ 6.252 is arithmetic on the Fig. 3 case. Parallax itself was Reel 64; only referenced here.
TY = 250   # index line y in the hook


def thimble(y0, n=9, gap=60, x0=330, w=360, lw=12):
    """Magnified thimble: horizontal graduation lines `gap` apart (= 10 µm), each `lw` thick (≈ 2 µm at this scale)."""
    lines = "".join(f'<rect x="{x0}" y="{y0 + i*gap - lw/2:.0f}" width="{w}" height="{lw}" fill="#0F2D44"/>' for i in range(n))
    return f'<rect x="{x0}" y="{y0 - 30}" width="{w}" height="{n*gap}" fill="#E6F0F7"/>{lines}'


H74 = dict(hook="Line width: 2 or 10 µm?", hsize=62, hook2="3 வினாடியில் பதில்? (micrometer)", h2size=42, s=0, e=4.2, svg=f'''
<text class="fig" x="24" y="44">0.01 mm MICROMETER · MAGNIFIED</text><text class="fig" x="754" y="44" text-anchor="end" style="fill:{OR}">EXAGGERATED</text>
<circle class="until" data-end="3.0" cx="110" cy="150" r="62" fill="none" stroke="#2E5878" stroke-width="12"/>
<circle class="draw" data-t="0" data-d="3.0" data-lin="1" data-hide="1" pathLength="1" cx="110" cy="150" r="62" fill="none" stroke="{OR}" stroke-width="12" transform="rotate(-90 110 150)"/>
<text class="count" data-t="0" data-n="3" x="110" y="174" text-anchor="middle" style="font:800 64px Inter" fill="#fff">3</text>
<text class="a" data-t="3.1" x="110" y="162" text-anchor="middle" style="font:800 30px Inter" fill="{OR}">TIME</text>
<svg x="0" y="90" width="778" height="440" viewBox="0 90 778 440">
<g class="move" data-t="0" data-d="3.0" data-dy="-60">{thimble(TY - 120, n=8)}</g></svg>
<rect x="250" y="{TY + 150}" width="80" height="6" fill="{OR}"/><text x="240" y="{TY + 160}" text-anchor="end" style="font:700 22px Inter" fill="{OR}">INDEX LINE</text>
<text x="510" y="572" text-anchor="middle" style="font:700 22px Inter" fill="{LAB}">THIMBLE LINES (MAGNIFIED)</text>
<g style="font:700 34px Inter" fill="#fff">
<rect x="40" y="600" width="330" height="110" rx="18" fill="#123A57" stroke="{LINE}" stroke-width="3"/><text x="205" y="650" text-anchor="middle">A  ≈ 2 µm</text>
<text x="205" y="690" text-anchor="middle" style="font:600 24px Inter" fill="#9FC3DD">LINE WIDTH</text>
<rect x="408" y="600" width="330" height="110" rx="18" fill="#123A57" stroke="{LINE}" stroke-width="3"/><text x="573" y="650" text-anchor="middle">B  10 µm</text>
<text x="573" y="690" text-anchor="middle" style="font:600 24px Inter" fill="#9FC3DD">LINE WIDTH</text></g>''')

R74 = dict(id="74", slug="Micrometer_Line_Width_2um", scenes=[
 H74,
 dict(s=4.2, e=11.2, tag="ANSWER  /  02", title="A: ≈ 2 µm", tsize=84, sub="10 µm is the division", ssize=50,
      svg=fig("DURING USE 2", "MITUTOYO E12024 p.3", orange=True) + code(40, 70, [
          [("1 THIMBLE DIVISION = ", "#E6F0F7"), ("0.01 mm = 10 µm", OR)],
          [("GRADUATION LINE WIDTH ≈ ", "#E6F0F7"), ("2 µm", GRN)],
          [("→ HELPS READ TO THE NEAREST ", "#E6F0F7"), ("1 µm", GRN)]], t0=0.2, dt=0.5, size=26, lh=64, w=698)
          + '<text class="m a" data-t="1.8" x="389" y="330" text-anchor="middle" style="font-size:20px">THE LINE ITSELF IS A SMALL RULER</text>'
          + '<text class="m a" data-t="2.0" x="389" y="370" text-anchor="middle" style="font-size:20px">READ STRAIGHT FROM ABOVE FIRST (PARALLAX, REEL 64)</text>',
      body="ஒரு division 10 µm; line-ன் அகலம் சுமார் 2 µm.", body_t=2.4),
 dict(s=11.2, e=17.0, tag="CHECK  /  03", title="Estimate with the line", tsize=66, sub="Mitutoyo Fig. 3 · example", ssize=44,
      svg=fig("INDEX LINE vs THIMBLE LINE", "MAGNIFIED", orange=True) + f'''
<rect x="60" y="90" width="300" height="200" fill="#E6F0F7"/><rect x="60" y="184" width="300" height="24" fill="#0F2D44"/>
<rect x="20" y="182" width="140" height="8" fill="{OR}"/>
<rect x="418" y="90" width="300" height="200" fill="#E6F0F7"/><rect x="418" y="184" width="300" height="24" fill="#0F2D44"/>
<rect x="378" y="170" width="140" height="8" fill="{OR}"/>
<text class="a" data-t="0.3" x="210" y="330" text-anchor="middle" style="font:800 32px Inter" fill="{GRN}">≈ +1 µm</text>
<text class="a" data-t="0.3" x="210" y="364" text-anchor="middle" style="font:600 20px Inter" fill="{LAB}">HALF A LINE WIDTH</text>
<text class="a" data-t="0.8" x="568" y="330" text-anchor="middle" style="font:800 32px Inter" fill="{GRN}">≈ +2 µm</text>
<text class="a" data-t="0.8" x="568" y="364" text-anchor="middle" style="font:600 20px Inter" fill="{LAB}">ONE LINE WIDTH</text>
<text class="code a" data-t="1.4" x="389" y="436" text-anchor="middle" style="font-size:26px" xml:space="preserve"><tspan fill="#E6F0F7">6.25 + ≈ 0.002 → </tspan><tspan fill="{GRN}">≈ 6.252 mm</tspan></text>
<text class="m a" data-t="1.8" x="389" y="486" text-anchor="middle" style="font-size:20px">ESTIMATE · NOT THE MICROMETER'S ACCURACY SPEC</text>''',
      body="Index line, thimble line-ஐ விட ஒரு line அகலம் மேலே → சுமார் +2 µm.", body_t=2.2),
 dict(s=17.0, e=22.8, tag="INTERVIEW  /  04", title="1 µm on a 0.01 mic?", tsize=70, sub="Say: estimate", ssize=50,
      svg=fig("INTERVIEW ANSWER", "MITUTOYO E12024 p.3", orange=True) + code(40, 70, [
          [("Q: ", OR), ("0.01 mm MIC: CAN YOU READ 1 µm?", "#E6F0F7")],
          [("A: ", GRN), ("ESTIMATE WITH THE LINE WIDTH", "#E6F0F7")],
          [("   ", GRN), ("LINE ≈ 2 µm (MITUTOYO)", "#E6F0F7")],
          [("   ", GRN), ("ACCURACY: THE MIC'S SPEC", "#E6F0F7")]], t0=0.2, dt=0.5, size=26, lh=60, w=698),
      body="Interview-ல்: \"Line அகலம் சுமார் 2 µm; அதை வைத்து 1 µm estimate.\"", body_t=2.4),
 dict(s=22.8, e=28.2, tag="REMEMBER  /  05", title="Line ≈ 2 µm", tsize=84, sub="Division = 10 µm", ssize=50,
      svg=fig("0.01 mm MICROMETER") + chip(40, 66, 214, "DIVISION 10 µm", 0.1, OR, OR) + chip(282, 66, 214, "LINE ≈ 2 µm", 0.2, GRN, GRN)
          + chip(524, 66, 214, "ESTIMATE 1 µm", 0.3, GRN, GRN) + '''
<text class="w a" data-t="0.6" x="40" y="230" style="font-size:30px">"Thimble line-ன் அகலம் சுமார் 2 µm;</text>
<text class="w a" data-t="0.6" x="40" y="276" style="font-size:30px"> அதை வைத்து 1 µm வரை</text>
<text class="w a" data-t="0.6" x="40" y="322" style="font-size:30px"> estimate செய்யலாம்."</text>
<text class="m a" data-t="1.0" x="40" y="450" style="font-size:22px">MITUTOYO E12024 p.3 · SCHEMATIC</text>''',
      cta=True, cta_t=1.6),
])

REELS = [R73, R74]
