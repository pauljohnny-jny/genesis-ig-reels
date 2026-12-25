from gen import *


def box(x, y, w, h, stroke=LINE, sw=2, fill="#123A57", rx=12):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"/>'


def chip(x, y, w, lab, t, col="#fff", stroke=LINE):
    return (f'<g class="a" data-t="{t:.2f}">{box(x, y, w, 64, stroke, 3 if stroke != LINE else 2)}'
            f'<text x="{x + w/2:.0f}" y="{y + 43}" text-anchor="middle" style="font:700 24px Inter" fill="{col}">{esc(lab)}</text></g>')


# =====================================================================================================
# REEL 99: Turning - feed and theoretical profile depth, Rmax = fn^2 x 125 / r_eps.
# Target 28.2 s. CTA: SAVE. Hook format: (4) interview question. Options considered:
#   "Feed 0.2 → 0.1: finish?" (interview question; chosen: two numbers, both profiles are cut from frame 1, answer at 2.0 s)
#   "Half feed, 4× smoother" (cold-open - rejected: Rmax is not Ra, and real finish is not 4x better)
#   "Ra poor? Drop the feed" (wrong vs right - Reel 100 is wrong vs right)
# Reel 22 is what Ra 1.6 means, Reel 26 roughing vs finishing; this one is only the feed / nose radius formula.
# Source (text layer read 25 Dec 2026, pages not viewed as images): Sandvik Coromant Application guide, Heat resistant super
#   alloys, C-2920:034 (PDF SHA-256 1b9aaf1727b530690cf142b9c8d71e3e8628f8290d83cf7df00f66c7a4b8ed0d)
#   printed p.118 Turning formulas: profile depth (um) Rmax = fn^2 x 125 / r_eps; machining time Tc = lm / (fn x n).
#   printed p.19: "The surface finish generated has a direct relationship to both the nose radius size and the feed rate. To
#     achieve a certain surface finish, a small nose radius requires a lower feed rate than a large nose radius"; table: max feed
#     for Rmax 8.0 (Ra 1.6) with nose radius 0.8 mm = 0.22 mm/r.
# Math, r_eps 0.8: 0.20^2 x 125 / 0.8 = 6.25 um; 0.10^2 x 125 / 0.8 = 1.5625 -> 1.56 um; ratio 4.
#   r_eps 0.4 at 0.20: 12.5 um, i.e. double the 0.8 value.
# The formula is geometric (round nose, no wiper); vibration, wear and built-up edge are not in it.
def profile(y, w, n, h, clip):
    """Turned surface in section: material below n parabolic feed marks (width w, depth h), peaks at y. Same nose shape for both feeds."""
    d = f"M60 {y}" + "".join(f"Q{60 + w*(k + 0.5):.1f} {y + 2*h} {60 + w*(k + 1):.1f} {y}" for k in range(n))
    return (f'<rect x="60" y="{y - 26}" width="658" height="{26 + 122}" fill="#4D7DA3" fill-opacity="0.32"/>'
            f'<clipPath id="{clip}"><rect class="grow" data-t="0" data-d="2.0" data-w="658" x="60" y="{y - 40}" width="0" height="180"/></clipPath>'
            f'<g clip-path="url(#{clip})"><rect x="58" y="{y - 30}" width="662" height="156" fill="{PANEL}"/>'
            f'<path d="{d}V{y + 122}H60Z" fill="#4D7DA3" stroke="{LINE}" stroke-width="3"/></g>')


def nose(x, tip, dx):
    """Insert nose, the same parabola as the feed marks (60 px deep at 65.8 px half width)."""
    return (f'<g class="move" data-t="0" data-d="2.0" data-dx="{dx}" data-dy="0"><path d="M{x - 72} {tip - 96}V{tip - 72}Q{x} {tip + 72} {x + 72} {tip - 72}V{tip - 96}Z" '
            f'fill="{OR}" fill-opacity="0.9" stroke="#fff" stroke-width="2"/></g>')


H99 = dict(hook="Feed 0.2 → 0.1: finish?", hsize=64, hook2="Interview கேள்வி: பதில் என்ன?", h2size=42, s=0, e=4.2, svg=f'''
<text class="fig" x="24" y="44">TURNED SURFACE · SECTION</text><text class="fig" x="754" y="44" text-anchor="end" style="fill:{OR}">NOSE RADIUS 0.8</text>
{profile(160, 131.6, 5, 60, "c1")}
{nose(126, 220, 526)}
<text x="80" y="268" style="font:800 26px Inter" fill="#fff">FEED 0.20 mm/rev</text>
{profile(400, 65.8, 10, 15, "c2")}
{nose(93, 415, 592)}
<text x="80" y="498" style="font:800 26px Inter" fill="#fff">FEED 0.10 mm/rev</text>
<g class="a" data-t="1.6"><text x="698" y="268" text-anchor="end" style="font:800 26px Inter" fill="{OR}">Rmax 6.25 µm</text>
<text x="698" y="498" text-anchor="end" style="font:800 26px Inter" fill="{GRN}">Rmax 1.56 µm</text></g>
<text x="389" y="556" text-anchor="middle" style="font:700 20px Inter" fill="{OR}">PEAK HEIGHT: EXAGGERATED FOR VISIBILITY</text>
<g class="a" data-t="2.0">{box(40, 580, 698, 92, GRN, 3, "#12361F", 16)}
<text x="389" y="638" text-anchor="middle" style="font:800 32px Inter" fill="{GRN}">PEAK HEIGHT: ONE QUARTER (THEORY)</text>
<text x="389" y="716" text-anchor="middle" style="font:700 22px Inter" fill="{LAB}">SANDVIK COROMANT C-2920:034 p.118</text></g>''')

R99 = dict(id="99", slug="Turning_Feed_Nose_Radius_Profile_Depth", scenes=[
 H99,
 dict(s=4.2, e=11.2, tag="WHY  /  02", title="Feed is squared", tsize=84, sub="Rmax = fn² × 125 / rε", ssize=50,
      svg=fig("TURNING · PROFILE DEPTH", "SANDVIK p.118", orange=True) + code(40, 70, [
          [("NOSE RADIUS rε = ", OR), ("0.8 mm", "#E6F0F7")],
          [("0.20² × 125 / 0.8 = ", "#E6F0F7"), ("6.25 µm", OR)],
          [("0.10² × 125 / 0.8 = ", "#E6F0F7"), ("1.56 µm", GRN)],
          [("6.25 / 1.56 = ", "#E6F0F7"), ("4 TIMES", GRN)]], t0=0.1, dt=0.5, size=32, lh=66, w=698)
          + '''<text class="m a" data-t="2.2" x="40" y="412" style="font-size:24px">fn = FEED, mm/rev · rε = NOSE RADIUS, mm</text>
<text class="m a" data-t="2.2" x="40" y="450" style="font-size:24px">Rmax = PROFILE DEPTH, µm (NOT Ra)</text>''',
      body="Feed பாதியானால், theoretical profile depth கால் பங்காகும்.", body_t=1.4),
 dict(s=11.2, e=17.0, tag="CHECK  /  03", title="Not only feed", tsize=84, sub="Before you change it", ssize=50,
      svg=fig("TURNING FINISH", "CHECKS", orange=True) + f'''
{checkrow(100, 1, "Nose radius 0.4 → 0.8", "அதே feed: profile depth பாதி", 0.1)}
{checkrow(230, 2, "Half feed = double time", "Tc = lm ÷ (fn × n)", 0.5)}
{checkrow(360, 3, "Real finish can be worse", "Vibration, tool wear, built-up edge", 0.9)}''',
      body="Formula geometry மட்டும்; part-ஐ அளந்து உறுதி செய்யுங்கள்.", body_t=1.4),
 dict(s=17.0, e=22.8, tag="INTERVIEW  /  04", title="Feed vs finish?", tsize=84, sub="Say it in one line", ssize=50,
      svg=fig("INTERVIEW ANSWER", "SANDVIK p.118", orange=True) + code(40, 70, [
          [("Q: ", OR), ("HOW DOES FEED CHANGE", "#E6F0F7")],
          [("   ", OR), ("THE TURNED FINISH?", "#E6F0F7")],
          [("A: ", GRN), ("PROFILE DEPTH GOES WITH", "#E6F0F7")],
          [("   ", GRN), ("FEED², DIVIDED BY rε", "#E6F0F7")]], t0=0.1, dt=0.4, size=30, lh=60, w=698)
          + '<text class="m a" data-t="1.8" x="389" y="400" text-anchor="middle" style="font-size:26px">ROUND NOSE, NO WIPER INSERT</text>',
      body="Interview-ல்: \"Feed பாதி, profile depth கால் பங்கு.\"", body_t=1.8),
 dict(s=22.8, e=28.2, tag="REMEMBER  /  05", title="Half feed → ¼ Rmax", tsize=72, sub="Turning, same nose radius", ssize=48,
      svg=fig("PROFILE DEPTH") + chip(40, 66, 214, "0.2 → 0.1", 0.1, OR, OR) + chip(282, 66, 214, "6.25 → 1.56", 0.2)
          + chip(524, 66, 214, "¼ ✓", 0.3, GRN, GRN) + '''
<text class="w a" data-t="0.4" x="40" y="230" style="font-size:30px">"Finishing-ல் feed, nose radius</text>
<text class="w a" data-t="0.4" x="40" y="276" style="font-size:30px"> இரண்டையும் பாருங்கள்; machining</text>
<text class="w a" data-t="0.4" x="40" y="322" style="font-size:30px"> time-ஐயும் கணக்கிடுங்கள்."</text>
<text class="m a" data-t="0.8" x="40" y="450" style="font-size:24px">SANDVIK C-2920:034 p.118 · THEORETICAL VALUE</text>''',
      cta=True, cta_t=1.4, cta_text="Interview-க்காக save செய்யுங்கள்."),
])


# =====================================================================================================
# REEL 100: Forming tap needs a larger pre-drilled hole than a cutting tap: M8 x 1.25 -> 7.4, not 6.8 mm.
# Target 28.2 s. CTA: SEND. Hook format: (3) wrong vs right. Options considered:
#   "M8 form tap: Ø6.8 ✗" (wrong vs right; chosen: wrong value first, tap stalls at 0.8 s, right size beside it)
#   "M8 form tap: 6.8 or 7.4?" (countdown quiz - rejected: Reel 98 is the quiz)
#   "Same M8, two drill sizes. Why?" (interview question - Reel 99 is the interview question; kept as scene 4)
# Reel 31 is the cut-tap size D - P; this one is only the forming tap.
# Sources (text layers read 25 Dec 2026, pages not viewed as images):
#   Sandvik Coromant Rotating tools 2015, chapter L Tapping (PDF SHA-256 fb214477383784608d6c856d4b623ab1ad7c902911e19e9a0decb503dadb05ee)
#     p.L251 "Hole size recommendations - Forming taps": M8 x 1.25 PHD 7.40; M6 x 1 5.55; M10 x 1.5 9.30.
#     p.L247 cutting taps: M8 x 1.25 PHD 6.80 (PHDX 6.912). p.L245: "Remember that the drill sizes for forming taps are different."
#   OSG Europe "Forming taps - guide to tap drill sizes" (SHA-256 d3b6f940d7e442c676be5de698b2e9695551d809198051ea7224aa5666e2a084):
#     M8 x 1.25, 6HX: min 7.37, max 7.45.
#   Guhring "Fluteless taps - technic" pp.306-307 (SHA-256 7cb89b85a2f650f2e04ffd518573eb85991e31acc70eeeae37a1611c29e9c270):
#     "forming of internal threads without chip removal"; "In comparison to conventional tapping, a larger diameter tapping size
#     hole should be selected ... the load on the tool is reduced whilst increasing the tool life"; hole size is "heavily
#     dependent on the formability of the material"; lubrication "ensures that the necessary torque ... is not too high".
# Rule of thumb D - P/2: 8 - 0.625 = 7.375, table 7.40 (formula seen in a search extract of Sandvik's threading formulas page).
def tap(cx, tip, ro, body=230, col="#E6F0F7"):
    """Forming tap side view: no flutes, thread ridges, tapered forming lead. ro = half of the thread outside diameter in px."""
    ridges = "".join(f'<path d="M{cx - ro} {tip - 52 - k*24}L{cx + ro} {tip - 64 - k*24}" stroke="#5F7E96" stroke-width="5"/>' for k in range(6))
    return (f'<path d="M{cx - 40} {tip - body}H{cx + 40}V{tip - 200}H{cx + ro}V{tip - 44}L{cx + ro - 26} {tip}H{cx - ro + 26}L{cx - ro} {tip - 44}V{tip - 200}H{cx - 40}Z" '
            f'fill="{col}" stroke="{LINE}" stroke-width="2"/>{ridges}')


def hole(x, y, w, h, d):
    """Section of a block with a through hole of diameter d px, open at the top."""
    a = x + (w - d)/2
    return (f'<rect x="{x}" y="{y}" width="{a - x:.1f}" height="{h}" fill="#4D7DA3" stroke="{LINE}" stroke-width="3"/>'
            f'<rect x="{a + d:.1f}" y="{y}" width="{x + w - a - d:.1f}" height="{h}" fill="#4D7DA3" stroke="{LINE}" stroke-width="3"/>')


# 22 px/mm: Ø8 thread = 176, Ø7.4 = 163, Ø6.8 = 150.
H100 = dict(hook="M8 form tap: Ø6.8 ✗", hsize=70, hook2="சரியான hole: Ø7.4 mm", h2size=50, s=0, e=4.2, flash_t=0.8, svg=f'''
<text class="fig" x="24" y="44">FORMING TAP · M8 × 1.25</text><text class="fig" x="754" y="44" text-anchor="end" style="fill:{OR}">SCHEMATIC</text>
{hole(40, 330, 320, 170, 150)}{hole(418, 330, 320, 170, 163)}
<g class="shake" data-t="0.8"><g class="move" data-t="0" data-d="0.8" data-dx="0" data-dy="48">{tap(200, 318, 88)}</g></g>
<g class="move" data-t="0" data-d="2.4" data-dx="0" data-dy="150">{tap(578, 318, 88)}</g>
<text x="50" y="486" style="font:800 22px Inter" fill="#fff">Ø6.8</text><text x="427" y="486" style="font:800 22px Inter" fill="#fff">Ø7.4</text>
<g class="a" data-t="0.8"><text x="200" y="542" text-anchor="middle" style="font:800 28px Inter" fill="{RED}">TORQUE TOO HIGH ✗</text></g>
<g class="a" data-t="1.4"><text x="578" y="542" text-anchor="middle" style="font:800 28px Inter" fill="{GRN}">MATERIAL FLOWS ✓</text></g>
<g class="a" data-t="1.8">{box(40, 570, 698, 96, GRN, 3, "#12361F", 16)}
<text x="389" y="630" text-anchor="middle" style="font:800 34px Inter" fill="{GRN}">FORM TAP M8 × 1.25: Ø7.4 ✓</text>
<text x="389" y="714" text-anchor="middle" style="font:700 22px Inter" fill="{LAB}">SANDVIK ROTATING TOOLS 2015 p.L251 · Ø6.8 = CUT TAP</text></g>''')

R100 = dict(id="100", slug="Form_Tap_Hole_Size_M8", scenes=[
 H100,
 dict(s=4.2, e=11.2, tag="WHY  /  02", title="No chips: it flows", tsize=80, sub="Form tap ≈ D − P / 2", ssize=52,
      svg=fig("M8 × 1.25 · HOLE SIZE", "SANDVIK pp.L247, L251", orange=True) + code(40, 104, [
          [("8 − 1.25 = 6.75 → ", "#E6F0F7"), ("Ø6.8", OR)]], t0=0.1, size=32, lh=62, w=698, label="CUT TAP: REMOVES CHIPS, D − P")
          + code(40, 262, [
          [("8 − 1.25 / 2 = 7.375 → ", "#E6F0F7"), ("Ø7.4", GRN)]], t0=0.8, size=32, lh=62, w=698, label="FORM TAP: NO CHIPS, D − P / 2")
          + '''<text class="m a" data-t="1.6" x="40" y="412" style="font-size:24px">D = THREAD Ø · P = PITCH, mm</text>
<text class="m a" data-t="1.6" x="40" y="450" style="font-size:24px">RULE OF THUMB; THE MAKER'S TABLE DECIDES</text>''',
      body="Form tap வெட்டாது; material-ஐ அழுத்தி thread உருவாக்கும்.", body_t=1.2),
 dict(s=11.2, e=17.0, tag="CHECK  /  03", title="Before tapping", tsize=84, sub="Three quick checks", ssize=50,
      svg=fig("FORMING TAP", "CHECKS", orange=True) + f'''
{checkrow(100, 1, "Form tap or cut tap?", "Tap code-ஐ maker catalogue-ல் பாருங்கள்", 0.1)}
{checkrow(230, 2, "Hole Ø from the tap table", "M6 × 1: Ø5.55 · M10 × 1.5: Ø9.3", 0.5)}
{checkrow(360, 3, "Formable material + lube", "Lubrication நிற்கக் கூடாது", 0.9)}''',
      body="Hole சிறியதானால் torque அதிகம்; tap உடையலாம்.", body_t=1.4),
 dict(s=17.0, e=22.8, tag="INTERVIEW  /  04", title="Same M8, why 7.4?", tsize=78, sub="Say it in one line", ssize=50,
      svg=fig("INTERVIEW ANSWER", "SANDVIK · GUHRING", orange=True) + code(40, 70, [
          [("Q: ", OR), ("WHY IS THE FORM TAP", "#E6F0F7")],
          [("   ", OR), ("HOLE LARGER?", "#E6F0F7")],
          [("A: ", GRN), ("MATERIAL IS DISPLACED,", "#E6F0F7")],
          [("   ", GRN), ("NOT CUT; IT FILLS THE THREAD", "#E6F0F7")]], t0=0.1, dt=0.4, size=30, lh=60, w=698)
          + '<text class="m a" data-t="1.8" x="389" y="400" text-anchor="middle" style="font-size:26px">CUT TAP Ø6.8 · FORM TAP Ø7.4</text>',
      body="Interview-ல்: \"Form tap-க்கு hole பெரியது, chip இல்லை.\"", body_t=1.8),
 dict(s=22.8, e=28.2, tag="REMEMBER  /  05", title="Form tap M8: Ø7.4", tsize=78, sub="Ø6.8 is for a cut tap", ssize=50,
      svg=fig("M8 × 1.25") + chip(40, 66, 214, "CUT Ø6.8", 0.1, OR, OR) + chip(282, 66, 214, "FORM Ø7.4", 0.2, GRN, GRN)
          + chip(524, 66, 214, "D − P / 2", 0.3) + '''
<text class="w a" data-t="0.4" x="40" y="230" style="font-size:30px">"Drill எடுக்கும் முன், tap</text>
<text class="w a" data-t="0.4" x="40" y="276" style="font-size:30px"> form tap-ஆ, cut tap-ஆ என்று</text>
<text class="w a" data-t="0.4" x="40" y="322" style="font-size:30px"> பாருங்கள்."</text>
<text class="m a" data-t="0.8" x="40" y="450" style="font-size:24px">SANDVIK p.L251 · CHECK YOUR TAP MAKER'S TABLE</text>''',
      cta=True, cta_t=1.4, cta_icon="send", cta_text="நண்பருக்கு அனுப்புங்கள்."),
])

REELS = [R99, R100]
