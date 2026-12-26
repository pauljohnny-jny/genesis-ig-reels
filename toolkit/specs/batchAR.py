from gen import *


def box(x, y, w, h, stroke=LINE, sw=2, fill="#123A57", rx=12):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"/>'


def chip(x, y, w, lab, t, col="#fff", stroke=LINE):
    return (f'<g class="a" data-t="{t:.2f}">{box(x, y, w, 64, stroke, 3 if stroke != LINE else 2)}'
            f'<text x="{x + w/2:.0f}" y="{y + 43}" text-anchor="middle" style="font:700 24px Inter" fill="{col}">{esc(lab)}</text></g>')


# =====================================================================================================
# REEL 101: Linear ramping into a pocket: ramp length L = ap / tan(angle). 5 mm deep at 2 deg = 143 mm.
# Target 28.2 s. CTA: SAVE. Hook format: (1) cold-open demo. Options considered:
#   "5 mm deep needs 143 mm" (cold-open; chosen: two numbers, the cutter ramps from frame 1, 60 mm of travel fails at 0.9 s)
#   "2° ramp, 60 mm pocket ✗" (wrong vs right - rejected: Reel 100 is wrong vs right)
#   "How do you enter a pocket?" (interview question - kept as scene 4)
# No earlier reel covers ramping (Reel 93 is face mill entry from the side, Reel 95 the circular milling centre feed).
# Sources (text layers read 26 Dec 2026, pages not viewed as images):
#   KORLOY catalogue 2022, page E 266, "Ramping and helical cutting" (tigertools.hu/Book/Korloy/KORLOY-2022, page 700):
#     "Lmin = ap/tan(α) (mm)"; "When ramping and helical milling, table feed, vf (mm/min) should be lower than 70% of the
#     recommended cutting conditions"; "When helical milling, Max. pitch ... should be lower than max. depth of cut, ap";
#     "When ramping, the depth of cut should be lower than max. depth of cut, ap."
#   Kyocera milling catalogue chapter M (asia.kyocera.com .../2021/05/M_compressed.pdf, SHA-256
#     578e289759746affb6faa6a6ce4a987fd858771c1f1f050afb60229240ee1bc9) p.M156, MFH-10: max ramping angle Ø25 5 deg, Ø50 2.5 deg,
#     Ø63 2 deg; "Ramping angle should be RMPX (Maximum ramping angle) or under"; "Feed rate should be 70% or under"; cutting length
#     L = ap / tan RMPX. p.M85 (MEV-06): "For two-way ramping, the ramping angle should be half of RMPX."
# Math: tan 2 deg = 0.03492; 5 / 0.03492 = 143.2 mm; 60 x 0.03492 = 2.1 mm; tan 5 deg = 0.08749; 5 / 0.08749 = 57.2 mm.
# 2 deg, 5 mm and 60 mm are example values. Length is the travel of the cutter centre. Depth in the drawing is exaggerated.
def ramp():
    """Section: cutter centre travels 530 px (143 mm); depth 100 px (5 mm, exaggerated). r = 36 px."""
    return (f'<rect x="40" y="290" width="698" height="170" fill="#4D7DA3" fill-opacity="0.6" stroke="{LINE}" stroke-width="3"/>'
            f'<clipPath id="rc"><rect class="grow" data-t="0" data-d="2.4" data-w="530" x="74" y="280" width="0" height="130"/></clipPath>'
            f'<g clip-path="url(#rc)"><path d="M74 286V290L604 390H640V286Z" fill="{PANEL}"/><path d="M74 290L604 390" stroke="{LINE}" stroke-width="3"/></g>'
            f'<g class="move" data-t="0" data-d="2.4" data-dx="530" data-dy="100"><rect x="74" y="130" width="72" height="160" fill="#E6F0F7" stroke="{LINE}" stroke-width="2"/>'
            + "".join(f'<path d="M74 {276 - k*44}L146 {246 - k*44}" stroke="#5F7E96" stroke-width="6"/>' for k in range(3)) + '</g>')


H101 = dict(hook="5 mm deep needs 143 mm", hsize=62, hook2="2° ramp-ல் cutter போகும் தூரம்", h2size=42, s=0, e=4.2, svg=f"""
<text class="fig" x="24" y="44">LINEAR RAMP · SECTION</text><text class="fig" x="754" y="44" text-anchor="end" style="fill:{OR}">END MILL</text>
{ramp()}
<g class="a" data-t="0.9"><path d="M332 200V446" stroke="{RED}" stroke-width="4" stroke-dasharray="10 7"/>
<text x="320" y="112" text-anchor="middle" style="font:800 26px Inter" fill="{RED}">60 mm TRAVEL:</text>
<text x="320" y="146" text-anchor="middle" style="font:800 26px Inter" fill="{RED}">ONLY 2.1 mm DEEP ✗</text></g>
<path d="M74 290H600" stroke="#fff" stroke-width="2" stroke-dasharray="8 6"/>
<text class="a" data-t="0.7" x="268" y="319" style="font:800 26px Inter" fill="#fff">2°</text>
<g class="a" data-t="1.8"><path d="M112 492H638" stroke="#fff" stroke-width="3" marker-start="url(#aw)" marker-end="url(#aw)"/>
<rect x="296" y="474" width="158" height="38" fill="{PANEL}"/><text x="375" y="503" text-anchor="middle" style="font:800 30px Inter" fill="#fff">143 mm</text>
<path d="M707 294V386" stroke="#fff" stroke-width="3" marker-start="url(#aw)" marker-end="url(#aw)"/>
<text x="695" y="432" text-anchor="middle" style="font:800 28px Inter" fill="#fff">5 mm</text></g>
<text x="389" y="554" text-anchor="middle" style="font:700 20px Inter" fill="{OR}">DEPTH AND ANGLE: EXAGGERATED FOR VISIBILITY</text>
<g class="a" data-t="2.0">{box(40, 580, 698, 92, GRN, 3, "#12361F", 16)}
<text x="389" y="638" text-anchor="middle" style="font:800 34px Inter" fill="{GRN}">L = 5 / tan 2° = 143 mm ✓</text>
<text x="389" y="716" text-anchor="middle" style="font:700 22px Inter" fill="{LAB}">KORLOY 2022 p.E266 · KYOCERA p.M156</text></g>""")

R101 = dict(id="101", slug="Ramp_Length_2_Degrees", scenes=[
 H101,
 dict(s=4.2, e=11.2, tag="FORMULA  /  02", title="L = ap / tan α", tsize=88, sub="Ramp length, cutter centre", ssize=48,
      svg=fig("LINEAR RAMPING", "KORLOY · KYOCERA", orange=True) + code(40, 70, [
          [("2°: 5 / 0.0349 = ", "#E6F0F7"), ("143 mm", GRN)],
          [("5°: 5 / 0.0875 = ", "#E6F0F7"), ("57 mm", GRN)],
          [("60 mm AT 2°: ", "#E6F0F7"), ("60 × 0.0349", "#E6F0F7")],
          [("            = ", "#E6F0F7"), ("2.1 mm DEEP", OR)]], t0=0.1, dt=0.5, size=32, lh=66, w=698)
          + """<text class="m a" data-t="1.8" x="40" y="412" style="font-size:24px">ap = DEPTH, mm · α = RAMP ANGLE</text>
<text class="m a" data-t="1.8" x="40" y="450" style="font-size:24px">L = TRAVEL OF THE CUTTER CENTRE, mm</text>""",
      body="Angle சிறியதானால், அதே ஆழத்துக்கு ramp நீளம் அதிகம்.", body_t=1.4),
 dict(s=11.2, e=17.0, tag="CHECK  /  03", title="Before you ramp", tsize=82, sub="Three quick checks", ssize=50,
      svg=fig("RAMPING", "CHECKS", orange=True) + f"""
{checkrow(100, 1, "Max ramp angle of the tool", "Kyocera MFH-10: Ø25 5° · Ø50 2.5°", 0.1)}
{checkrow(230, 2, "Reduce the feed", "KORLOY, Kyocera: 70% அல்லது குறைவு", 0.5)}
{checkrow(360, 3, "Short pocket? Helical ramp", "Pitch, tool-ன் max ap-ஐ விடக் குறைவு", 0.9)}""",
      body="Tool maker table-ல் உள்ள angle-ஐ மீற வேண்டாம்.", body_t=1.4),
 dict(s=17.0, e=22.8, tag="INTERVIEW  /  04", title="No start hole?", tsize=84, sub="Say it in one line", ssize=50,
      svg=fig("INTERVIEW ANSWER", "RAMPING", orange=True) + code(40, 70, [
          [("Q: ", OR), ("HOW DO YOU ENTER A POCKET", "#E6F0F7")],
          [("   ", OR), ("WITHOUT A START HOLE?", "#E6F0F7")],
          [("A: ", GRN), ("RAMP IN AT OR BELOW THE", "#E6F0F7")],
          [("   ", GRN), ("MAKER'S ANGLE, LESS FEED", "#E6F0F7")]], t0=0.1, dt=0.4, size=30, lh=60, w=698)
          + '<text class="m a" data-t="1.8" x="389" y="400" text-anchor="middle" style="font-size:26px">LENGTH CHECK: L = ap / tan α</text>',
      body="Interview-ல்: \"Ramp angle, நீளம், feed மூன்றும் பார்ப்பேன்.\"", body_t=1.8),
 dict(s=22.8, e=28.2, tag="REMEMBER  /  05", title="2°, 5 mm → 143 mm", tsize=74, sub="L = ap / tan α", ssize=50,
      svg=fig("LINEAR RAMP") + chip(40, 66, 214, "2°", 0.1) + chip(282, 66, 214, "5 mm DEEP", 0.2, OR, OR)
          + chip(524, 66, 214, "143 mm ✓", 0.3, GRN, GRN) + """
<text class="w a" data-t="0.4" x="40" y="230" style="font-size:30px">"Program எழுதும் முன், ramp</text>
<text class="w a" data-t="0.4" x="40" y="276" style="font-size:30px"> நீளம் pocket-க்குள் அடங்குமா</text>
<text class="w a" data-t="0.4" x="40" y="322" style="font-size:30px"> என்று கணக்கிடுங்கள்."</text>
<text class="m a" data-t="0.8" x="40" y="450" style="font-size:24px">EXAMPLE VALUES · CHECK YOUR TOOL'S TABLE</text>""",
      cta=True, cta_t=1.4, cta_text="Interview-க்காக save செய்யுங்கள்."),
])


# =====================================================================================================
# REEL 102: Drill point allowance: O12 drill, 118 deg point, 25 mm of full diameter -> Z-28.6, not Z-25.
# Target 28.2 s. CTA: SEND. Hook format: (2) countdown quiz. Options considered:
#   "25 deep: Z-25 or Z-28.6?" (countdown quiz; chosen: two Z values, both drills go down from frame 1, answer at 2.6 s)
#   "Z-25: hole is 3.6 short" (cold-open - rejected: Reel 101 is the cold open)
#   "Why Z-28.6 for 25 deep?" (interview question - gives the answer away; kept as scene 4)
# Reel 46 is the drill depth for a blind tapped hole (thread + chamfer + 1 pitch) and only mentions that the point is extra;
# Reel 49 is the spot drill angle. This one is only the point length.
# Source (page text read 26 Dec 2026): Haas Automation UK, "Working out Drill Depth"
#   (haas.co.uk/resources/better-techniques/control-tips/working-out-drill-depth/): "you always have to program the drill to go
#   deeper than the 25mm specified because of the drill point"; "118° then multiply the diameter of the drill by 0.3; 135° ... by
#   0.207; 140° ... by 0.182"; example O12, 135 deg, 25 mm full diameter: 12 x 0.207 = 2.484, 27.484 mm deep.
# Math: factor = 0.5 / tan(point angle / 2): 0.3004, 0.2071, 0.1820. O12: 3.6, 2.48, 2.18 -> Z-28.6, Z-27.48, Z-27.18.
# Z0 = top face, tool length measured at the drill tip.
def drill118(cx, tip, r=42, h=214, col="#E6F0F7"):
    p = r*0.6
    fl = "".join(f'<path d="M{cx - r} {tip - p - 12 - k*48:.1f}L{cx + r} {tip - p - 46 - k*48:.1f}" stroke="#5F7E96" stroke-width="7"/>' for k in range(3))
    return f'<path d="M{cx - r} {tip - h}H{cx + r}V{tip - p:.1f}L{cx} {tip}L{cx - r} {tip - p:.1f}Z" fill="{col}" stroke="{LINE}" stroke-width="2"/>{fl}'


# 7 px/mm: O12 = 84, 25 mm = 175, point 3.6 mm = 25.
H102 = dict(hook="25 deep: Z-25 or Z-28.6?", hsize=60, hook2="Ø12 drill, 118° point: A-யா B-யா?", h2size=42, s=0, e=4.4, svg=f"""
<text class="fig" x="24" y="44">FULL Ø12, 25 mm DEEP</text><text class="fig" x="754" y="44" text-anchor="end" style="fill:{OR}">SECTION</text>
<rect x="40" y="230" width="320" height="230" fill="#4D7DA3" fill-opacity="0.6" stroke="{LINE}" stroke-width="3"/>
<rect x="418" y="230" width="320" height="230" fill="#4D7DA3" fill-opacity="0.6" stroke="{LINE}" stroke-width="3"/>
<clipPath id="dc"><rect x="0" y="62" width="778" height="420"/></clipPath>
<g clip-path="url(#dc)"><g class="move" data-t="0" data-d="2.2" data-dx="0" data-dy="175">{drill118(200, 230)}</g>
<g class="move" data-t="0" data-d="2.2" data-dx="0" data-dy="200">{drill118(578, 230)}</g></g>
<path d="M44 405H356M422 405H734" stroke="{OR}" stroke-width="3" stroke-dasharray="10 7"/>
<text x="56" y="394" style="font:800 24px Inter" fill="{OR}">25 mm</text><text x="434" y="394" style="font:800 24px Inter" fill="{OR}">25 mm</text>
<text x="70" y="150" style="font:800 40px Inter" fill="#fff">A</text><text x="684" y="150" style="font:800 40px Inter" fill="#fff">B</text>
<text class="count" data-t="0.2" data-n="3" data-step="0.8" x="389" y="190" text-anchor="middle" style="font:800 130px Inter" fill="{OR}">3</text>
<rect x="40" y="500" width="698" height="78" rx="16" fill="#123A57" stroke="{LINE}" stroke-width="2"/>
<rect x="40" y="596" width="698" height="78" rx="16" fill="#123A57" stroke="{LINE}" stroke-width="2"/>
<text x="70" y="551" style="font:800 32px Inter" fill="#fff">A · Z-25</text>
<text x="70" y="647" style="font:800 32px Inter" fill="#fff">B · Z-28.6</text>
<g class="a" data-t="2.6"><text x="708" y="551" text-anchor="end" style="font:800 28px Inter" fill="{RED}">FULL Ø 3.6 mm SHORT ✗</text>
<rect x="40" y="596" width="698" height="78" rx="16" fill="#12361F" stroke="{GRN}" stroke-width="4"/>
<text x="70" y="647" style="font:800 32px Inter" fill="{GRN}">B · Z-28.6</text><text x="708" y="647" text-anchor="end" style="font:800 28px Inter" fill="{GRN}">FULL Ø 25 mm ✓</text>
<text x="389" y="724" text-anchor="middle" style="font:700 24px Inter" fill="{LAB}">HAAS UK: WORKING OUT DRILL DEPTH</text></g>""")

R102 = dict(id="102", slug="Drill_Point_Depth_Z", scenes=[
 H102,
 dict(s=4.4, e=11.4, tag="ANSWER  /  02", title="B: add the point", tsize=82, sub="Drill Ø × point factor", ssize=50,
      svg=fig("Ø12 · FULL Ø 25 mm DEEP", "HAAS UK", orange=True) + code(40, 70, [
          [("118°: 12 × 0.3   = 3.6  → ", "#E6F0F7"), ("Z-28.6", GRN)],
          [("135°: 12 × 0.207 = 2.48 → ", "#E6F0F7"), ("Z-27.48", GRN)],
          [("140°: 12 × 0.182 = 2.18 → ", "#E6F0F7"), ("Z-27.18", GRN)]], t0=0.1, dt=0.5, size=31, lh=72, w=698)
          + """<text class="m a" data-t="1.6" x="40" y="370" style="font-size:24px">Z = FULL Ø DEPTH + POINT LENGTH, mm</text>
<text class="m a" data-t="1.6" x="40" y="410" style="font-size:24px">Z0 = TOP FACE · TOOL LENGTH AT THE TIP</text>""",
      body="Drill முனை cone வடிவம்; அது full Ø ஆழத்தில் சேராது.", body_t=1.4),
 dict(s=11.4, e=17.0, tag="CHECK  /  03", title="Before you set Z", tsize=82, sub="Three quick checks", ssize=50,
      svg=fig("DRILL DEPTH", "CHECKS", orange=True) + f"""
{checkrow(100, 1, "Point angle of your drill", "118°, 135°, 140°? Catalogue பாருங்கள்", 0.1)}
{checkrow(230, 2, "Drawing: full Ø or to tip?", "ஆழம் எதுவரை என்று உறுதி செய்யுங்கள்", 0.5)}
{checkrow(360, 3, "Material below the hole", "Z-28.6-க்குக் கீழே போதுமா?", 0.9)}""",
      body="அதிக ஆழமும் தவறு; point நீளம் மட்டும் சேருங்கள்.", body_t=1.4),
 dict(s=17.0, e=22.8, tag="INTERVIEW  /  04", title="Why Z-28.6?", tsize=86, sub="Say it in one line", ssize=50,
      svg=fig("INTERVIEW ANSWER", "HAAS UK", orange=True) + code(40, 70, [
          [("Q: ", OR), ("DRAWING SAYS 25 DEEP.", "#E6F0F7")],
          [("   ", OR), ("WHY PROGRAM Z-28.6?", "#E6F0F7")],
          [("A: ", GRN), ("THE 118° POINT ADDS", "#E6F0F7")],
          [("   ", GRN), ("0.3 × Ø = 3.6 mm", "#E6F0F7")]], t0=0.1, dt=0.4, size=32, lh=60, w=698)
          + '<text class="m a" data-t="1.8" x="389" y="400" text-anchor="middle" style="font-size:26px">Ø12 DRILL · 25 mm = FULL Ø DEPTH</text>',
      body="Interview-ல்: \"Point நீளம் சேர்த்து Z கொடுப்பேன்.\"", body_t=1.8),
 dict(s=22.8, e=28.2, tag="REMEMBER  /  05", title="25 deep → Z-28.6", tsize=80, sub="Ø12 drill, 118° point", ssize=50,
      svg=fig("DRILL POINT LENGTH") + chip(40, 66, 214, "118°: 0.3 × Ø", 0.1, GRN, GRN) + chip(282, 66, 214, "135°: 0.207", 0.2)
          + chip(524, 66, 214, "140°: 0.182", 0.3) + """
<text class="w a" data-t="0.4" x="40" y="230" style="font-size:30px">"Drawing-ல் உள்ள ஆழம் full Ø</text>
<text class="w a" data-t="0.4" x="40" y="276" style="font-size:30px"> வரை என்றால், drill point</text>
<text class="w a" data-t="0.4" x="40" y="322" style="font-size:30px"> நீளத்தைச் சேருங்கள்."</text>
<text class="m a" data-t="0.8" x="40" y="450" style="font-size:24px">HAAS UK · Z0 = TOP FACE · METRIC, mm</text>""",
      cta=True, cta_t=1.4, cta_icon="send", cta_text="நண்பருக்கு அனுப்புங்கள்."),
])

REELS = [R101, R102]
