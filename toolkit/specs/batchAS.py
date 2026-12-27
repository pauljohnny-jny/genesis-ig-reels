from gen import *


def box(x, y, w, h, stroke=LINE, sw=2, fill="#123A57", rx=12):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"/>'


def chip(x, y, w, lab, t, col="#fff", stroke=LINE):
    return (f'<g class="a" data-t="{t:.2f}">{box(x, y, w, 64, stroke, 3 if stroke != LINE else 2)}'
            f'<text x="{x + w/2:.0f}" y="{y + 43}" text-anchor="middle" style="font:700 24px Inter" fill="{col}">{esc(lab)}</text></g>')


# =====================================================================================================
# REEL 103: Parting off: reduce the feed by up to 75% from about 2 mm before the centre, stop short of the centre.
# Target 28.2 s. CTA: SAVE. Hook format: (4) interview question. Options considered:
#   "Last 2 mm: why drop feed?" (interview question; chosen: a number, the blade feeds from frame 1, answer at 2.2 s)
#   "Full feed to centre ✗" (wrong vs right - rejected: Reel 104 is wrong vs right)
#   "Insert breaks at the centre" (cold-open - rejected: Reel 101 is the cold open; one cause among several)
# No earlier reel covers parting off or grooving.
# Sources (read 27 Dec 2026 through web search extracts of the makers' own pages; pages not opened or viewed):
#   Sandvik Coromant, "Parting off: How to apply parting off operations" (sandvik.coromant.com/en-gb/knowledge/
#     parting-and-grooving/parting-off): "Reduce feed by up to 75% approx. 2 mm (0.08 inch) before centre."; with a sub
#     spindle "stop feed approx. 1 mm (0.04 inch) before centre", then pull the part off; part can drop by itself at about
#     0.5 mm before centre depending on its weight and length.
#   Sandvik Coromant Turning Handbook C-1020:18: stop feed 0.5 mm (0.02 inch) before centre; centre height +/-0.1 mm.
#   Cross-check, other makers: Walter, reduce by about 50-75% from a diameter of about 4 mm (= 2 mm before centre);
#     Mitsubishi 50%; Kyocera to 1/2-1/3; Tungaloy to 30% from about 5 mm. So the amount is the maker's, not universal.
# Math: 0.12 x (1 - 0.75) = 0.03 mm/rev. Diameter programming: 2 mm before centre = X4.0, 0.5 mm = X1.0.
#   vc = pi x D x n / 1000, so vc -> 0 as D -> 0 (n limited). 0.12 mm/rev is an example value.
# Turning: the workpiece rotates, the tool feeds.

# 16 px/mm: O20 bar = 320 px, axis y = 270, blade 3 mm = 48 px. Tip: 6 mm of approach/cut to 2 mm before centre, then slow to 0.5.
H103 = dict(hook="Last 2 mm: why drop feed?", hsize=60, hook2="Parting off: centre அருகில் feed", h2size=42, s=0, e=4.6, svg=f"""
<text class="fig" x="24" y="44">PARTING OFF · Ø20 BAR</text><text class="fig" x="754" y="44" text-anchor="end" style="fill:{OR}">SIDE VIEW</text>
<rect x="30" y="86" width="92" height="368" rx="8" fill="#274D6B" stroke="{LINE}" stroke-width="3"/>
<rect x="122" y="110" width="560" height="320" fill="#4D7DA3" stroke="{LINE}" stroke-width="3"/>
<g class="move" data-t="0" data-d="2.0" data-dx="0" data-dy="-118"><g class="move" data-t="2.0" data-d="2.2" data-dx="0" data-dy="-24">
<rect x="456" y="420" width="48" height="190" fill="{PANEL}"/><path d="M456 432V420H504V432" fill="none" stroke="{LINE}" stroke-width="3"/></g></g>
<g class="move" data-t="0" data-d="2.0" data-dx="0" data-dy="118"><g class="move" data-t="2.0" data-d="2.2" data-dx="0" data-dy="24">
<rect x="458" y="-70" width="44" height="152" fill="#C9D6E0" stroke="{LINE}" stroke-width="2"/><rect x="455" y="82" width="50" height="38" fill="{OR}"/></g></g>
<path d="M20 270H740" stroke="#fff" stroke-width="2" stroke-dasharray="22 7 5 7"/>
<text x="140" y="256" style="font:700 22px Inter" fill="#fff">CENTRE LINE</text>
<text x="140" y="150" style="font:700 22px Inter" fill="#fff">WORKPIECE ROTATES</text><path d="M140 168C190 200 250 200 300 168" fill="none" stroke="#fff" stroke-width="3" marker-end="url(#aw)"/>
<text x="524" y="84" style="font:700 22px Inter" fill="{OR}">TOOL FEEDS ↓</text>
<g class="a" data-t="1.9"><path d="M518 238H640" stroke="#fff" stroke-width="4"/><path d="M610 238V268" stroke="#fff" stroke-width="4"/>
<text x="524" y="226" style="font:800 28px Inter" fill="#fff">2 mm</text></g>
{box(40, 482, 698, 78, LINE, 2, "#123A57", 16)}
<text x="66" y="533" style="font:800 30px Inter" fill="#fff">FEED</text>
<text class="until" data-end="1.9" x="712" y="533" text-anchor="end" style="font:800 32px Inter" fill="#fff">0.12 mm/rev</text>
<text class="a" data-t="1.85" x="712" y="533" text-anchor="end" style="font:800 32px Inter" fill="{OR}">0.12 → 0.03 mm/rev</text>
<g class="a" data-t="2.2">{box(40, 580, 698, 92, GRN, 3, "#12361F", 16)}
<text x="389" y="638" text-anchor="middle" style="font:800 31px Inter" fill="{GRN}">LESS FORCE, LONGER TOOL LIFE ✓</text>
<text x="389" y="716" text-anchor="middle" style="font:700 22px Inter" fill="{LAB}">SANDVIK COROMANT: UP TO 75% LESS</text></g>""")

R103 = dict(id="103", slug="Parting_Off_Feed_Near_Centre", scenes=[
 H103,
 dict(s=4.6, e=11.4, tag="WHY  /  02", title="vc falls to zero", tsize=84, sub="Centre-ல் cutting speed", ssize=48,
      svg=fig("PARTING OFF", "SANDVIK COROMANT", orange=True) + code(40, 70, [
          [("vc = π × D × n / 1000", "#E6F0F7")],
          [("D → 0:  ", "#E6F0F7"), ("vc → 0", RED)],
          [("FEED 0.12 − 75% = ", "#E6F0F7"), ("0.03 mm/rev", GRN)],
          [("FROM 2 mm BEFORE CENTRE: ", "#E6F0F7"), ("X4.0", GRN)]], t0=0.1, dt=0.5, size=31, lh=66, w=698)
          + """<text class="m a" data-t="1.8" x="40" y="412" style="font-size:24px">D = Ø BEING CUT, mm · n = rev/min</text>
<text class="m a" data-t="1.8" x="40" y="450" style="font-size:24px">X IN DIAMETER · 0.12 = EXAMPLE</text>""",
      body="Feed குறைந்தால் cutting force குறையும், tool life கூடும்.", body_t=1.4),
 dict(s=11.4, e=17.0, tag="CHECK  /  03", title="Before parting off", tsize=80, sub="Three quick checks", ssize=50,
      svg=fig("PARTING OFF", "CHECKS", orange=True) + f"""
{checkrow(100, 1, "Centre height ±0.1 mm", "Insert முனை centre line-ல் இருக்கட்டும்", 0.1)}
{checkrow(230, 2, "Short blade overhang", "தேவையான அளவு மட்டும் வெளியே", 0.5)}
{checkrow(360, 3, "Stop short of the centre", "0.5 mm முன் நிறுத்தினால் part விழலாம்", 0.9)}""",
      body="விழும் part-க்கு part catcher அல்லது sub spindle தேவை.", body_t=1.4),
 dict(s=17.0, e=22.8, tag="INTERVIEW  /  04", title="Why drop the feed?", tsize=78, sub="Say it in one line", ssize=50,
      svg=fig("INTERVIEW ANSWER", "PARTING OFF", orange=True) + code(40, 70, [
          [("Q: ", OR), ("WHY LESS FEED NEAR THE", "#E6F0F7")],
          [("   ", OR), ("CENTRE IN PARTING OFF?", "#E6F0F7")],
          [("A: ", GRN), ("SPEED DROPS TO ZERO THERE,", "#E6F0F7")],
          [("   ", GRN), ("LOW FEED CUTS THE FORCE", "#E6F0F7")]], t0=0.1, dt=0.4, size=32, lh=60, w=698)
          + '<text class="m a" data-t="1.8" x="389" y="400" text-anchor="middle" style="font-size:26px">FROM ABOUT 2 mm BEFORE CENTRE</text>',
      body="Interview-ல்: \"கடைசி 2 mm-ல் feed-ஐக் குறைப்பேன்.\"", body_t=1.8),
 dict(s=22.8, e=28.2, tag="REMEMBER  /  05", title="Last 2 mm: less feed", tsize=74, sub="Parting off, centre அருகில்", ssize=48,
      svg=fig("PARTING OFF") + chip(40, 66, 214, "2 mm BEFORE", 0.1, OR, OR) + chip(282, 66, 214, "UP TO −75%", 0.2, GRN, GRN)
          + chip(524, 66, 214, "0.12 → 0.03", 0.3) + """
<text class="w a" data-t="0.4" x="40" y="230" style="font-size:30px">"Centre-ல் cutting speed zero.</text>
<text class="w a" data-t="0.4" x="40" y="276" style="font-size:30px"> அதனால் feed குறைவு, force</text>
<text class="w a" data-t="0.4" x="40" y="322" style="font-size:30px"> குறைவு, tool life அதிகம்."</text>
<text class="m a" data-t="0.8" x="40" y="450" style="font-size:24px">EXAMPLE FEED · FOLLOW YOUR TOOL MAKER</text>""",
      cta=True, cta_t=1.4, cta_text="Interview-க்காக save செய்யுங்கள்."),
])


# =====================================================================================================
# REEL 104: Ball nose: the cutting diameter at a shallow ap is much smaller than Dc, so n must use Dcap. O10, ap 0.5 -> O4.36.
# Target 28.2 s. CTA: SEND. Hook format: (3) wrong vs right. Options considered:
#   "Ø10 ball, 0.5 deep: Ø10? ✗" (wrong vs right; chosen: the wrong diameter first, the ball cuts from frame 1, answer at 2.0 s)
#   "Ø10 ball cuts at Ø4.36" (cold-open - rejected: gives the answer away and Reel 101 is the cold open)
#   "Why 7300 rpm, not 3183?" (interview question - Reel 103 is the interview question; kept as scene 4)
# Reel 06 is the plain rpm formula; no earlier reel covers ball nose cutters.
# Source (read 27 Dec 2026 through web search extracts of the maker's own page; page not opened or viewed):
#   Sandvik Coromant, "Milling formulas and definitions" (sandvik.coromant.com/en-gb/knowledge/machining-formulas-definitions/
#     milling-formulas-definitions): ball nose Dcap = sqrt(D3^2 - (D3 - 2 x ap)^2); Dcap is "used for calculation of the true
#     cutting speed"; and, for profile milling, "If using a nominal diameter value of the tool when calculating the cutting speed
#     of a ball nose or round insert cutter, the true cutting speed, vc, will be much lower, if the depth of cut, ap, is shallow."
#   Cross-check: a Sandvik CoroMill catalogue gives 2 x sqrt(ap x (D - ap)), the same value; Harvey Performance ball nose guide agrees.
# Math: sqrt(100 - 81) = 4.359. vc 100: n = 100000/(pi x 10) = 3183; 100000/(pi x 4.359) = 7302 -> about 7300.
#   True vc at 3183 rpm = pi x 4.359 x 3183 / 1000 = 43.6 m/min. vc 100 is an example. Axis vertical to a flat surface (no tilt).

# To scale, 26 px/mm: R5 = 130 px, ap 0.5 = 13 px, Dcap 4.36 = 113 px. Tip at y = 463, uncut top y = 450.
H104 = dict(hook="Ø10 ball, 0.5 deep: Ø10? ✗", hsize=56, hook2="rpm கணக்கில் எந்த diameter?", h2size=44, s=0, e=4.4, svg=f"""
<text class="fig" x="24" y="44">BALL NOSE END MILL · ap 0.5 mm</text><text class="fig" x="754" y="44" text-anchor="end" style="fill:{OR}">TO SCALE</text>
<rect x="20" y="450" width="738" height="96" fill="#4D7DA3" stroke="{LINE}" stroke-width="2"/>
<rect x="18" y="446" width="162" height="17" fill="{PANEL}"/><rect class="grow" data-t="0" data-d="2.0" data-w="210" x="180" y="446" width="0" height="17" fill="{PANEL}"/>
<path d="M20 463H390" stroke="{LINE}" stroke-width="0"/>
<g class="move" data-t="0" data-d="2.0" data-dx="210" data-dy="0">
<path d="M50 150V333A130 130 0 0 0 310 333V150Z" fill="#E6F0F7" stroke="{LINE}" stroke-width="2"/>
<path d="M50 300L310 200M62 390L310 290M110 443L290 370" stroke="#8FA9BD" stroke-width="7"/>
<path d="M180 80V476" stroke="{OR}" stroke-width="2" stroke-dasharray="18 6 4 6"/>
<path d="M52 122H308" stroke="{RED}" stroke-width="4" marker-start="url(#ar)" marker-end="url(#ar)"/>
<rect x="134" y="100" width="92" height="42" fill="{PANEL}"/><text x="180" y="132" text-anchor="middle" style="font:800 30px Inter" fill="{RED}">Ø10</text>
<g class="a" data-t="1.8"><path d="M123 450H237" stroke="#1E9E4A" stroke-width="9"/><path d="M123 450V500M237 450V500" stroke="#fff" stroke-width="3"/>
<text x="180" y="532" text-anchor="middle" style="font:800 30px Inter" fill="#fff">Ø4.36</text></g></g>
<g class="a" data-t="0.9"><text x="738" y="210" text-anchor="end" style="font:800 26px Inter" fill="{RED}">n FROM Ø10 ✗</text>
<text x="738" y="246" text-anchor="end" style="font:800 26px Inter" fill="{RED}">vc TOO LOW</text></g>
<text x="738" y="436" text-anchor="end" style="font:700 22px Inter" fill="{LAB}">WORKPIECE</text>
<g class="a" data-t="2.0">{box(40, 580, 698, 92, GRN, 3, "#12361F", 16)}
<text x="389" y="638" text-anchor="middle" style="font:800 32px Inter" fill="{GRN}">USE Dcap = Ø4.36 FOR rpm ✓</text>
<text x="389" y="716" text-anchor="middle" style="font:700 22px Inter" fill="{LAB}">SANDVIK COROMANT: MILLING FORMULAS</text></g>""")

R104 = dict(id="104", slug="Ball_Nose_Effective_Diameter", scenes=[
 H104,
 dict(s=4.4, e=11.4, tag="FORMULA  /  02", title="Dcap, not Dc", tsize=88, sub="உண்மையில் வெட்டும் Ø", ssize=48,
      svg=fig("Ø10 BALL NOSE · ap 0.5 mm", "SANDVIK", orange=True) + code(40, 70, [
          [("Dcap = √(D² − (D − 2 × ap)²)", "#E6F0F7")],
          [("     = √(10² − 9²) = ", "#E6F0F7"), ("4.36 mm", GRN)],
          [("n, Ø10:   ", "#E6F0F7"), ("3183 rev/min ✗", RED)],
          [("n, Ø4.36: ", "#E6F0F7"), ("7300 rev/min ✓", GRN)]], t0=0.1, dt=0.5, size=32, lh=66, w=698)
          + """<text class="m a" data-t="1.8" x="40" y="412" style="font-size:24px">n = vc × 1000 / (π × Ø) · vc 100 m/min</text>
<text class="m a" data-t="1.8" x="40" y="450" style="font-size:24px">vc = EXAMPLE · 7300 ROUNDED</text>""",
      body="3183-ல் உண்மையான vc 44 m/min மட்டுமே, 100 அல்ல.", body_t=1.4),
 dict(s=11.4, e=17.0, tag="CHECK  /  03", title="Before you set rpm", tsize=80, sub="Three quick checks", ssize=50,
      svg=fig("BALL NOSE", "CHECKS", orange=True) + f"""
{checkrow(100, 1, "Actual ap in the program", "ap மாறினால் Dcap-ம் மாறும்", 0.1)}
{checkrow(230, 2, "Spindle and tool max rpm", "Machine, holder வரம்பை மீற வேண்டாம்", 0.5)}
{checkrow(360, 3, "Recalculate the feed", "vf = n × fz × பற்களின் எண்ணிக்கை", 0.9)}""",
      body="Ball முனையின் மையத்தில் vc எப்போதும் zero.", body_t=1.4),
 dict(s=17.0, e=22.8, tag="INTERVIEW  /  04", title="Why 7300 rpm?", tsize=86, sub="Say it in one line", ssize=50,
      svg=fig("INTERVIEW ANSWER", "BALL NOSE", orange=True) + code(40, 70, [
          [("Q: ", OR), ("WHY A HIGHER rpm FOR A", "#E6F0F7")],
          [("   ", OR), ("SHALLOW BALL NOSE CUT?", "#E6F0F7")],
          [("A: ", GRN), ("IT CUTS ON A SMALLER Ø,", "#E6F0F7")],
          [("   ", GRN), ("SO I USE Dcap, NOT Dc", "#E6F0F7")]], t0=0.1, dt=0.4, size=32, lh=60, w=698)
          + '<text class="m a" data-t="1.8" x="389" y="400" text-anchor="middle" style="font-size:26px">Ø10, ap 0.5 mm → Dcap 4.36 mm</text>',
      body="Interview-ல்: \"Dcap வைத்து rpm கணக்கிடுவேன்.\"", body_t=1.8),
 dict(s=22.8, e=28.2, tag="REMEMBER  /  05", title="Ø10 ball → Ø4.36", tsize=80, sub="ap 0.5 mm-ல்", ssize=50,
      svg=fig("BALL NOSE rpm") + chip(40, 66, 214, "Ø10 ✗", 0.1, RED, RED) + chip(282, 66, 214, "ap 0.5 mm", 0.2)
          + chip(524, 66, 214, "Ø4.36 ✓", 0.3, GRN, GRN) + """
<text class="w a" data-t="0.4" x="40" y="230" style="font-size:30px">"Ball nose-ல் ap சிறியதானால்,</text>
<text class="w a" data-t="0.4" x="40" y="276" style="font-size:30px"> வெட்டும் Ø சிறியது. அந்த Ø-ல்</text>
<text class="w a" data-t="0.4" x="40" y="322" style="font-size:30px"> rpm கணக்கிடுங்கள்."</text>
<text class="m a" data-t="0.8" x="40" y="450" style="font-size:24px">TOOL VERTICAL, FLAT SURFACE · NO TILT</text>""",
      cta=True, cta_t=1.4, cta_icon="send", cta_text="நண்பருக்கு அனுப்புங்கள்."),
])

REELS = [R103, R104]
