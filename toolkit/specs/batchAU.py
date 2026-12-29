from gen import *


def box(x, y, w, h, stroke=LINE, sw=2, fill="#123A57", rx=12):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"/>'


def chip(x, y, w, lab, t, col="#fff", stroke=LINE):
    return (f'<g class="a" data-t="{t:.2f}">{box(x, y, w, 64, stroke, 3 if stroke != LINE else 2)}'
            f'<text x="{x + w/2:.0f}" y="{y + 43}" text-anchor="middle" style="font:700 24px Inter" fill="{col}">{esc(lab)}</text></g>')


# Both reels: each scene starts 0.2 s before the previous one ends, so the change is a crossfade and not a blank frame
# (reviewer note of 28 Dec 2026); panel text also builds faster than in Reels 101-106.
# =====================================================================================================
# REEL 107: Constant surface speed raises rpm towards the centre; G50 S sets the ceiling (Haas lathe example).
# Target 28.2 s. CTA: SAVE. Hook format: (4) verbatim interview question. Options considered:
#   "Why G50 S3000 before G96?" (interview question; chosen: a code and a number, the tool faces from frame 1, answer at 2.3 s)
#   "Ø100 to Ø10: 637 to 6366 rpm" (cold-open - rejected: Reel 105 was the last cold open and 109 is due)
#   "G96 S200: 200 rpm? ✗" (wrong vs right - rejected: Reel 108 is wrong vs right)
# Reel 06 is the plain rpm formula, Reel 103 parting-off feed; no earlier reel covers G96, G97 or G50.
# Sources (read 29 Dec 2026 through web search extracts of Haas's own pages; pages not opened or viewed):
#   Haas lathe G50 page (haascnc.com/service/codes-settings.type=gcode.machine=lathe.value=G50.html): the control does not allow the
#     spindle to exceed the S value in the G50 command; used in constant surface feed mode (G96). Example: G50 S3000.
#   Haas lathe G96 / G97 pages (same address, value=G96 / G97): G96 keeps a constant cutting speed at the tool tip, rpm follows the
#     diameter being cut and the S value; G97 cancels it, S is then a fixed rpm.
#   Haas Lathe Programming Workbook (haascnc.com/content/dam/haascnc/en/service/reference/programming-workbooks/
#     lathe---programming-workbook.pdf): spindle speed is limited by the maximum permissible speed of the power chuck; programming
#     G50 at the start of each tool constrains the effect of centrifugal force on grip and of an unbalanced workpiece.
# Math, vc 200 m/min (example): n = 1000 x 200 / (pi x D): D100 637, D50 1273, D20 3183, D10 6366.
#   3000 rev/min is reached at D = 200000 / (pi x 3000) = 21.2 mm.
# Turning: the workpiece rotates, the tool feeds.

# To scale 3 px/mm: O100 = 300 px (y 120-420), centre y 270. The tool tip moves from y 120 to 270 with ease 1-(1-x)^3 over 3.0 s:
# D = 100 (1-x)^3, so D50 at 0.62 s, D20 at 1.25 s, D10 at 1.61 s.
def rrow(y, t, d, n, col="#fff"):
    return (f'<g class="a" data-t="{t}"><text x="430" y="{y}" style="font:700 30px Inter" fill="{col}">{d}</text>'
            f'<text x="742" y="{y}" text-anchor="end" style="font:800 34px Inter" fill="{col}">{n}</text></g>')


H107 = dict(hook="Why G50 S3000 before G96?", hsize=56, hook2="Centre அருகில் rpm என்ன ஆகும்?", h2size=40, s=0, e=4.8, svg=f"""
<text class="fig" x="24" y="44">FACING · HAAS LATHE EXAMPLE</text><text class="fig" x="754" y="44" text-anchor="end" style="fill:{OR}">G96 S200</text>
<rect x="24" y="86" width="86" height="368" rx="8" fill="#274D6B" stroke="{LINE}" stroke-width="3"/>
<rect x="110" y="120" width="170" height="300" fill="#4D7DA3" stroke="{LINE}" stroke-width="3"/>
<g class="move" data-t="0" data-d="3.0" data-dx="0" data-dy="150"><path d="M280 120L300 96H336V76H392V128H318z" fill="#C9D6E0" stroke="{LINE}" stroke-width="2"/>
<path d="M280 120L294 98L318 104L306 128z" fill="{OR}"/></g>
<path d="M16 270H410" stroke="#fff" stroke-width="2" stroke-dasharray="22 7 5 7"/>
<text x="128" y="344" style="font:700 21px Inter" fill="#fff">WORKPIECE</text><text x="128" y="372" style="font:700 21px Inter" fill="#fff">ROTATES</text>
<text x="300" y="344" style="font:700 21px Inter" fill="{OR}">TOOL</text><text x="300" y="372" style="font:700 21px Inter" fill="{OR}">FEEDS ↓</text>
<text x="742" y="112" text-anchor="end" style="font:700 22px Inter" fill="{LAB}">rev/min, NO LIMIT</text>
{rrow(172, 0, "Ø100", "637")}{rrow(238, 0.6, "Ø50", "1273")}{rrow(304, 1.2, "Ø20", "3183", OR)}{rrow(370, 1.6, "Ø10", "6366 ✗", RED)}
<g class="a" data-t="2.3">{box(40, 500, 698, 172, GRN, 3, "#12361F", 16)}
<text x="389" y="566" text-anchor="middle" style="font:800 36px Inter" fill="{GRN}">G50 S3000 = CEILING ✓</text>
<text x="389" y="630" text-anchor="middle" style="font:700 29px Inter" fill="#fff">SPINDLE NEVER ABOVE 3000 rev/min</text></g>
<text x="389" y="718" text-anchor="middle" style="font:700 22px Inter" fill="{LAB}">vc 200 m/min, 3000 = EXAMPLES</text>""")

R107 = dict(id="107", slug="G50_Before_G96_Speed_Limit", scenes=[
 H107,
 dict(s=4.6, e=11.4, tag="WHY  /  02", title="Small Ø, high rpm", tsize=84, sub="G96: vc மாறாது, rpm மாறும்", ssize=46,
      svg=fig("G96 S200 (m/min)", "HAAS LATHE EXAMPLE", orange=True) + code(40, 70, [
          [("n = 1000 × vc / (π × D)", "#E6F0F7")],
          [("Ø100:  637 rev/min", "#E6F0F7")],
          [("Ø50:  1273 rev/min", "#E6F0F7")],
          [("Ø20:  3183 → ", "#E6F0F7"), ("3000 (G50)", GRN)]], t0=0.0, dt=0.3, size=34, lh=66, w=698)
          + """<text class="m a" data-t="1.2" x="40" y="412" style="font-size:24px">LIMIT REACHED AT Ø21.2 mm</text>
<text class="m a" data-t="1.2" x="40" y="450" style="font-size:24px">BELOW THAT vc DROPS, rpm STAYS 3000</text>""",
      body="Limit இல்லையென்றால் centre அருகில் rpm மிக அதிகமாகும்.", body_t=0.8),
 dict(s=11.2, e=17.2, tag="PROGRAM  /  03", title="Limit first", tsize=92, sub="Haas lathe example, metric", ssize=48,
      svg=fig("O00107", "HAAS LATHE EXAMPLE", orange=True) + code(40, 70, [
          [("G50 S3000", GRN), ("      (MAX rev/min)", LAB)],
          [("G97 S637 M03", "#E6F0F7"), ("   (FIXED rpm)", LAB)],
          [("G96 S200", OR), ("       (vc, m/min)", LAB)],
          [("(FACE THE PART)", LAB)],
          [("G97 S637", "#E6F0F7"), ("       (CSS OFF)", LAB)]], t0=0.0, dt=0.3, size=32, lh=62, w=698)
          + """<text class="m a" data-t="1.4" x="40" y="456" style="font-size:24px">PART OF A PROGRAM · NOT COMPLETE</text>""",
      body="G50 எண்: chuck, part, machine எதன் வரம்பு குறைவோ அதற்குள்.", body_t=0.8),
 dict(s=17.0, e=23.0, tag="INTERVIEW  /  04", title="Why G50 first?", tsize=88, sub="Say it in one line", ssize=50,
      svg=fig("INTERVIEW ANSWER", "CNC LATHE", orange=True) + code(40, 70, [
          [("Q: ", OR), ("WHY G50 S3000 BEFORE G96?", "#E6F0F7")],
          [("A: ", GRN), ("G96 RAISES rpm AS THE Ø", "#E6F0F7")],
          [("   ", GRN), ("GETS SMALLER. G50 SETS", "#E6F0F7")],
          [("   ", GRN), ("THE HIGHEST rpm ALLOWED", "#E6F0F7")]], t0=0.0, dt=0.3, size=32, lh=60, w=698)
          + '<text class="m a" data-t="1.2" x="389" y="400" text-anchor="middle" style="font-size:26px">G96 = vc · G97 = FIXED rpm · G50 = LIMIT</text>',
      body="அதிக rpm-ல் chuck பிடி குறையலாம், part ஆபத்தாகலாம்.", body_t=1.0),
 dict(s=22.8, e=28.2, tag="REMEMBER  /  05", title="G50 first, then G96", tsize=74, sub="rpm-க்கு ஒரு மேல் வரம்பு", ssize=48,
      svg=fig("CONSTANT SURFACE SPEED") + chip(40, 66, 214, "G50 = LIMIT", 0.0, GRN, GRN) + chip(282, 66, 214, "G96 = vc", 0.1, OR, OR)
          + chip(524, 66, 214, "G97 = rpm", 0.2) + """
<text class="w a" data-t="0.3" x="40" y="230" style="font-size:30px">"G96-ல் Ø குறைந்தால் rpm கூடும்.</text>
<text class="w a" data-t="0.3" x="40" y="276" style="font-size:30px"> G50 S3000 அதை 3000-ல்</text>
<text class="w a" data-t="0.3" x="40" y="322" style="font-size:30px"> நிறுத்தும்."</text>
<text class="m a" data-t="0.6" x="40" y="412" style="font-size:24px">HAAS LATHE EXAMPLE</text>
<text class="m a" data-t="0.6" x="40" y="450" style="font-size:24px">OTHER CONTROLS: CHECK THE MANUAL</text>""",
      cta=True, cta_t=1.0, cta_text="Interview-க்காக save செய்யுங்கள்."),
])


# =====================================================================================================
# REEL 108: G04 dwell: without a decimal point P is milliseconds, with one it is seconds (Haas mill example).
# Target 28.2 s. CTA: SEND. Hook format: (3) wrong vs right. Options considered:
#   "G04 P2: 2 seconds? ✗" (wrong vs right; chosen: a code and a number, wrong value first, a 2 s bar fills from frame 1)
#   "G04 P2 or G04 P2.?" (countdown quiz - rejected: Reel 106 was the quiz)
#   "One dot: 0.002 s or 2 s" (cold-open - rejected: gives the answer away)
# No earlier reel covers G04 or the dwell time.
# Source (read 29 Dec 2026 through web search extracts of Haas's own page; page not opened or viewed):
#   Haas mill G04 page (haascnc.com/service/codes-settings.type=gcode.machine=mill.value=G04.html): P is the dwell time in seconds
#     or milliseconds; "G04 P10." is a dwell of 10 seconds, "G04 P10" is a dwell of 10 milliseconds; use the decimal point correctly.
# Math: P2 = 2 ms = 0.002 s; P2. = 2 s = P2000. At 600 rev/min (example) one turn = 60 / 600 = 0.1 s, two turns = 0.2 s = P0.2 = P200;
#   P2 gives 0.002 / 0.1 = 0.02 turn.
# Milling: the cutter rotates; during G04 the axes wait and the spindle keeps turning.
BLADES = "".join(f'<path d="M150 112L168 150L150 188L132 150z" transform="rotate({a} 150 206) translate(0 -2)" fill="{OR}"/>' for a in (0, 90, 180, 270))
H108 = dict(hook="G04 P2: 2 seconds? ✗", hsize=68, hook2="ஒரு decimal point-ன் வித்தியாசம்", h2size=40, s=0, e=4.8, svg=f"""
<text class="fig" x="24" y="44">DWELL · HAAS MILL EXAMPLE</text><text class="fig" x="754" y="44" text-anchor="end" style="fill:{OR}">TOP VIEW</text>
<rect x="24" y="76" width="730" height="260" rx="10" fill="#4D7DA3" stroke="{LINE}" stroke-width="2"/>
<circle cx="150" cy="206" r="104" fill="{PANEL}" stroke="{LINE}" stroke-width="3"/>
<g class="spin" data-r="1.5" data-cx="150" data-cy="206"><circle cx="150" cy="206" r="78" fill="#E6F0F7"/>{BLADES}<circle cx="150" cy="206" r="22" fill="#8FA9BD"/></g>
<text x="290" y="156" style="font:800 30px Inter" fill="#fff">AXES WAIT AT DEPTH</text>
<text x="290" y="206" style="font:700 26px Inter" fill="#fff">CUTTER KEEPS TURNING</text>
<text x="290" y="256" style="font:700 26px Inter" fill="#fff">HOW LONG? → P</text>
{box(24, 362, 730, 120, RED, 3, "#3A1D22", 14)}
<text x="48" y="436" style="font:500 42px Plex" fill="#fff">G04 P2</text>
<rect x="290" y="404" width="4" height="36" fill="{RED}"/>
<text class="a" data-t="0" x="730" y="436" text-anchor="end" style="font:800 40px Inter" fill="{RED}">0.002 s ✗</text>
{box(24, 504, 730, 120, GRN, 3, "#12361F", 14)}
<text x="48" y="578" style="font:500 42px Plex" fill="#fff">G04 P2<tspan fill="{OR}" style="font-weight:700">.</tspan></text>
<path d="M290 564H560" stroke="#274D6B" stroke-width="36"/>
<path class="draw" data-t="0.1" data-d="2.0" data-lin="1" pathLength="1" d="M290 564H560" stroke="{GRN}" stroke-width="36" fill="none"/>
<text class="a" data-t="2.1" x="730" y="578" text-anchor="end" style="font:800 40px Inter" fill="{GRN}">2 s ✓</text>
<text class="a" data-t="2.3" x="389" y="700" text-anchor="middle" style="font:800 32px Inter" fill="#fff">NO DOT = ms · WITH DOT = SECONDS</text>""")

R108 = dict(id="108", slug="G04_Dwell_P_Decimal_Point", scenes=[
 H108,
 dict(s=4.6, e=11.4, tag="RULE  /  02", title="Dot = seconds", tsize=92, sub="Decimal இல்லையா? milliseconds", ssize=44,
      svg=fig("G04 P", "HAAS MILL EXAMPLE", orange=True) + code(40, 70, [
          [("G04 P2     ", "#E6F0F7"), ("2 ms = 0.002 s", RED)],
          [("G04 P2.    ", "#E6F0F7"), ("2 s", GRN)],
          [("G04 P2000  ", "#E6F0F7"), ("2000 ms = 2 s", GRN)],
          [("G04 P0.2   ", "#E6F0F7"), ("0.2 s", GRN)]], t0=0.0, dt=0.3, size=34, lh=66, w=698)
          + """<text class="m a" data-t="1.2" x="40" y="412" style="font-size:24px">1 s = 1000 ms</text>
<text class="m a" data-t="1.2" x="40" y="450" style="font-size:24px">DOT MISSED = 1000 TIMES SHORTER</text>""",
      body="Alarm வராமலே dwell மிகக் குறைவாகி விடலாம்.", body_t=0.8),
 dict(s=11.2, e=17.2, tag="EXAMPLE  /  03", title="Dwell for 2 turns", tsize=84, sub="600 rev/min, spot face", ssize=48,
      svg=fig("n = 600 rev/min", "EXAMPLE", orange=True) + code(40, 70, [
          [("1 TURN  = 60 / 600 = ", "#E6F0F7"), ("0.1 s", OR)],
          [("2 TURNS = 2 × 0.1 = ", "#E6F0F7"), ("0.2 s", OR)],
          [("G04 P0.2 ", "#E6F0F7"), ("or", LAB), (" P200 ", "#E6F0F7"), ("✓", GRN)],
          [("G04 P2 = ", "#E6F0F7"), ("0.02 TURN ✗", RED)]], t0=0.0, dt=0.4, size=34, lh=66, w=698)
          + """<text class="m a" data-t="1.6" x="40" y="412" style="font-size:24px">TIME PER TURN = 60 / n, SECONDS</text>
<text class="m a" data-t="1.6" x="40" y="450" style="font-size:24px">2 TURNS = EXAMPLE VALUE</text>""",
      body="0.002 s-ல் cutter ஒரு சுற்றில் 2% மட்டுமே சுழலும்.", body_t=1.0),
 dict(s=17.0, e=23.0, tag="INTERVIEW  /  04", title="P2 or P2.?", tsize=96, sub="Say it in one line", ssize=50,
      svg=fig("INTERVIEW ANSWER", "HAAS MILL EXAMPLE", orange=True) + code(40, 70, [
          [("Q: ", OR), ("HOW DO YOU PROGRAM A", "#E6F0F7")],
          [("   ", OR), ("2 SECOND DWELL?", "#E6F0F7")],
          [("A: ", GRN), ("G04 P2. WITH THE DOT,", "#E6F0F7")],
          [("   ", GRN), ("OR G04 P2000 WITHOUT IT", "#E6F0F7")]], t0=0.0, dt=0.3, size=32, lh=60, w=698)
          + '<text class="m a" data-t="1.2" x="389" y="400" text-anchor="middle" style="font-size:26px">OTHER CONTROLS: CHECK THE MANUAL</text>',
      body="Interview-ல்: \"P-யில் dot இருக்கிறதா என்று பார்ப்பேன்.\"", body_t=1.0),
 dict(s=22.8, e=28.2, tag="REMEMBER  /  05", title="P2 ✗ · P2. ✓", tsize=92, sub="2 seconds dwell-க்கு", ssize=48,
      svg=fig("G04 DWELL") + chip(40, 66, 214, "P2 = 0.002 s", 0.0, RED, RED) + chip(282, 66, 214, "P2. = 2 s", 0.1, GRN, GRN)
          + chip(524, 66, 214, "P2000 = 2 s", 0.2, GRN, GRN) + """
<text class="w a" data-t="0.3" x="40" y="230" style="font-size:30px">"Dot இருந்தால் seconds,</text>
<text class="w a" data-t="0.3" x="40" y="276" style="font-size:30px"> இல்லாவிட்டால் milliseconds.</text>
<text class="w a" data-t="0.3" x="40" y="322" style="font-size:30px"> G04 வரியை இருமுறை பாருங்கள்."</text>
<text class="m a" data-t="0.6" x="40" y="450" style="font-size:24px">HAAS MILL EXAMPLE</text>""",
      cta=True, cta_t=1.0, cta_icon="send", cta_text="நண்பருக்கு அனுப்புங்கள்."),
])

REELS = [R107, R108]
