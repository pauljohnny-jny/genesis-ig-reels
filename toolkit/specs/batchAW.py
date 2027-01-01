from gen import *


def box(x, y, w, h, stroke=LINE, sw=2, fill="#123A57", rx=12):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"/>'


def chip(x, y, w, lab, t, col="#fff", stroke=LINE):
    return (f'<g class="a" data-t="{t:.2f}">{box(x, y, w, 64, stroke, 3 if stroke != LINE else 2)}'
            f'<text x="{x + w/2:.0f}" y="{y + 43}" text-anchor="middle" style="font:700 24px Inter" fill="{col}">{esc(lab)}</text></g>')


# All reels: scenes overlap by 0.2 s and crossfade.
# =====================================================================================================
# REEL 109 rev 2 (replaces the version in batchAV.py; reviewer correction of 30 Dec 2026):
#   - the example no longer starts with a Z50 move without a stated G90; no positioning move is shown at all;
#   - the drawing is a Z axis position scale, not a tool-tip path; hook reads "Z dives first";
#   - before the next cut: G90, work offset, tool length offset (G43 H) are checked / commanded again.
# Target 28.2 s. CTA: SAVE. Hook format: (1) cold-open demo. Options considered:
#   "G90 G28 Z0: Z dives first" (cold-open; chosen: a code, the Z position drops from frame 1, the fix at 2.4 s)
#   "G28 Z0: up or down first?" (countdown quiz - rejected: Reel 110 is the quiz)
#   "G90 G28 Z0 = home? ✗" (wrong vs right - rejected: Reel 112 is wrong vs right)
# Sources (read 30-31 Dec 2026 through web search extracts; documents not opened or viewed):
#   Haas mill G28 page (haascnc.com/service/codes-settings.type=gcode.machine=mill.value=G28.html): axis locations on the G28 line
#     are visited first, then machine zero; G28 G91 X0 Y0 Z0 goes directly to machine zero.
#   Haas Mill Programming Workbook: the specified location is the intermediate point; G28 does not recognize tool length
#     compensation in this move. Haas Mill Operator's Manual 2009 and 2012 (96-8000): G28 cancels tool length offsets.
#     The two texts differ on what happens to the offset afterwards, so the reel only says: command G43 H again before cutting.
#   Modern Machine Shop, "G28 Versus G53" (mmsonline.com/articles/g28-versus-g53): in absolute mode it rapids to program zero in Z first.
H109 = dict(hook="G90 G28 Z0: Z dives first", hsize=60, hook2="Home-க்கு முன் Z0-க்கு இறங்கும்", h2size=40, s=0, e=4.8, flash_t=0.75, svg=f"""
<text class="fig" x="24" y="44">HAAS MILL EXAMPLE</text><text class="fig" x="754" y="44" text-anchor="end" style="fill:{OR}">Z AXIS POSITION</text>
<path d="M250 110V560" stroke="{LINE}" stroke-width="6"/>
<path d="M210 130H400" stroke="{GRN}" stroke-width="4"/><text x="414" y="140" style="font:700 26px Inter" fill="{GRN}">MACHINE ZERO</text>
<path d="M210 330H400" stroke="{LINE}" stroke-width="3" stroke-dasharray="6 8"/><text x="414" y="340" style="font:700 26px Inter" fill="#fff">BEFORE: Z50</text>
<path d="M210 520H400" stroke="{RED}" stroke-width="4"/><text x="414" y="530" style="font:700 26px Inter" fill="{RED}">WORK Z0</text>
<g class="move" data-t="1.4" data-d="1.0" data-dx="0" data-dy="-390"><g class="move" data-t="0" data-d="0.9" data-dx="0" data-dy="190">
<path d="M52 296H186L246 330L186 364H52z" fill="{OR}" stroke="#FFD9AE" stroke-width="3"/><text x="122" y="346" text-anchor="middle" style="font:800 46px Inter" fill="{PANEL}">Z</text></g></g>
<path class="a" data-t="0" d="M340 346V504" stroke="{RED}" stroke-width="7" marker-end="url(#ar)"/>
<g class="a" data-t="0.7"><text x="414" y="440" style="font:800 32px Inter" fill="{RED}">1. DOWN ✗</text></g>
<g class="a" data-t="1.6"><text x="414" y="236" style="font:800 32px Inter" fill="{GRN}">2. THEN HOME</text></g>
<g class="a" data-t="2.4">{box(40, 600, 698, 80, GRN, 3, "#12361F", 16)}
<text x="389" y="652" text-anchor="middle" style="font:800 32px Inter" fill="{GRN}">G91 G28 Z0 = STRAIGHT HOME ✓</text></g>
<text x="389" y="724" text-anchor="middle" style="font:700 22px Inter" fill="{LAB}">SCHEMATIC SCALE · NOT THE TOOL-TIP PATH</text>""")

R109 = dict(id="109", slug="G28_Z0_G90_vs_G91", scenes=[
 H109,
 dict(s=4.6, e=11.4, tag="RULE  /  02", title="Z = a stop on the way", tsize=70, sub="G28: அந்தப் புள்ளி, பிறகு home", ssize=44,
      svg=fig("Z POSITION BEFORE: 50", "HAAS MILL EXAMPLE", orange=True) + code(40, 70, [
          [("G90 G28 Z0", RED)],
          [("  Z50 → Z0 → HOME ✗", "#E6F0F7")],
          [("G91 G28 Z0", GRN)],
          [("  Z50 → HOME ✓", "#E6F0F7")]], t0=0.0, dt=0.3, size=36, lh=66, w=698)
          + """<text class="m a" data-t="1.2" x="40" y="398" style="font-size:24px">G90: Z0 = WORK ZERO</text>
<text class="m a" data-t="1.2" x="40" y="434" style="font-size:24px">G91: Z0 = MOVE 0 mm FROM HERE</text>
<text class="mo a" data-t="1.2" x="40" y="470" style="font-size:24px">TOOL LENGTH NOT COUNTED IN G28 MOVE</text>""",
      body="G90-ல் part, clamp மீது rapid-ல் மோதும் ஆபத்து உண்டு.", body_t=0.8),
 dict(s=11.2, e=17.2, tag="AFTER G28  /  03", title="Back to G90, G43", tsize=84, sub="அடுத்த cut-க்கு முன் check", ssize=46,
      svg=fig("Z RETRACT ONLY", "HAAS MILL EXAMPLE", orange=True) + code(40, 70, [
          [("G91 G28 Z0", GRN), ("   (Z HOME)", LAB)],
          [("G90", OR), ("          (ABSOLUTE AGAIN)", LAB)]], t0=0.0, dt=0.4, size=32, lh=64, w=698)
          + """<text class="mo a" data-t="0.9" x="40" y="284" style="font-size:26px">BEFORE THE NEXT Z MOVE:</text>
<text class="w a" data-t="1.0" x="40" y="330" style="font-size:28px">1. G90 ACTIVE</text>
<text class="w a" data-t="1.1" x="40" y="372" style="font-size:28px">2. CORRECT WORK OFFSET (G54...)</text>
<text class="w a" data-t="1.2" x="40" y="414" style="font-size:28px">3. G43 H: TOOL LENGTH OFFSET AGAIN</text>
<text class="m a" data-t="1.2" x="40" y="466" style="font-size:24px">G91 IS MODAL · NOT A COMPLETE PROGRAM</text>""",
      body="G90 மறந்தால் அடுத்த X, Y, Z எல்லாம் incremental ஆகும்.", body_t=0.8),
 dict(s=17.0, e=23.0, tag="INTERVIEW  /  04", title="Why G91 with G28?", tsize=80, sub="Say it in one line", ssize=50,
      svg=fig("INTERVIEW ANSWER", "HAAS MILL EXAMPLE", orange=True) + code(40, 70, [
          [("Q: ", OR), ("WHY G91 BEFORE G28 Z0?", "#E6F0F7")],
          [("A: ", GRN), ("G28 GOES TO THE Z POINT", "#E6F0F7")],
          [("   ", GRN), ("FIRST. IN G91, Z0 IS NO", "#E6F0F7")],
          [("   ", GRN), ("MOVE, SO Z GOES HOME", "#E6F0F7")]], t0=0.0, dt=0.3, size=32, lh=60, w=698)
          + '<text class="m a" data-t="1.2" x="389" y="400" text-anchor="middle" style="font-size:26px">OTHER CONTROLS: CHECK THE MANUAL</text>',
      body="Prove-out-ல் G28 வரியை single block-ல் பாருங்கள்.", body_t=1.0),
 dict(s=22.8, e=28.2, tag="REMEMBER  /  05", title="G91 G28 Z0, then G90", tsize=68, sub="G90 G28 Z0: முதலில் கீழே", ssize=46,
      svg=fig("Z HOME") + chip(40, 66, 336, "G90 G28 Z0: DOWN ✗", 0.0, RED, RED) + chip(402, 66, 336, "G91 G28 Z0: HOME ✓", 0.1, GRN, GRN) + """
<text class="w a" data-t="0.3" x="40" y="230" style="font-size:30px">"G28 வரியில் உள்ள Z,</text>
<text class="w a" data-t="0.3" x="40" y="276" style="font-size:30px"> home போகும் வழியில் உள்ள புள்ளி.</text>
<text class="w a" data-t="0.3" x="40" y="322" style="font-size:30px"> G91-ல் அது 0 mm நகர்வு."</text>
<text class="mo a" data-t="0.6" x="40" y="410" style="font-size:24px">G43 H AGAIN BEFORE CUTTING</text>
<text class="m a" data-t="0.6" x="40" y="450" style="font-size:24px">HAAS MILL EXAMPLE</text>""",
      cta=True, cta_t=1.0, cta_text="Interview-க்காக save செய்யுங்கள்."),
])


# =====================================================================================================
# REEL 111: M98 P100 L4 runs the subprogram 4 times in total, not 1 + 4 (Haas mill example).
# Target 28.2 s. CTA: SAVE. Hook format: (4) verbatim interview question. Options considered:
#   "M98 P100 L4: how many runs?" (interview question; chosen: a code, the holes are drilled run by run from frame 1, answered at 2.8 s)
#   "L4 = 5 holes? ✗" (wrong vs right - rejected: Reel 112 is wrong vs right)
#   "4 runs or 5?" (countdown quiz - rejected: Reel 110 was the quiz)
# No earlier reel covers subprograms. Reel 17 is G90 vs G91.
# Sources (read 31 Dec 2026 through web search extracts; pages not opened or viewed):
#   Haas mill M98 page (haascnc.com/service/codes-settings.type=mcode.machine=mill.value=M98.html): P = subprogram number,
#     L = repeats the subprogram call (1-99) times; the subprogram must end with M99 to return to the main program.
#   Haas operator's manual (programming): "M98 P100 L4 (CALLS O00100 SUB 4 TIMES)"; Haas M97: P = N line in the same program, ends with M99.
#   Haas Mill Programming Workbook: incremental motions save effort when identical features are repeated.
# Example (own arithmetic): start X0, each run moves X +20 and drills one hole -> X20, X40, X60, X80; 4 x 20 = 80 mm.
STEP = 150
RUN_T = [0.0, 0.7, 1.4, 2.1]


def runs():
    out = []
    for k, t in enumerate(RUN_T):
        cx = 164 + k * STEP
        out.append(f'<circle cx="{cx}" cy="250" r="34" fill="none" stroke="{LINE}" stroke-width="2" stroke-dasharray="6 6"/>')
        out.append(f'<g class="a" data-t="{t + 0.3:.2f}"><circle cx="{cx}" cy="250" r="34" fill="{PANEL}" stroke="#fff" stroke-width="3"/></g>')
        out.append(f'<text x="{cx}" y="340" text-anchor="middle" style="font:700 26px Inter" fill="#fff">X{20*(k+1)}</text>')
        out.append(f'<g class="a" data-t="{t + 0.3:.2f}">{box(cx - 62, 400, 124, 64, GRN, 3, "#12361F", 12)}<text x="{cx}" y="443" text-anchor="middle" style="font:800 28px Inter" fill="{GRN}">RUN {k+1}</text></g>')
    tool = f'<circle cx="164" cy="250" r="44" fill="none" stroke="{OR}" stroke-width="9"/><path d="M164 196V304M110 250H218" stroke="{OR}" stroke-width="4"/>'
    for t in reversed(RUN_T[1:]):
        tool = f'<g class="move" data-t="{t - 0.1:.2f}" data-d="0.35" data-dx="{STEP}" data-dy="0">{tool}</g>'
    tool = f'<g transform="translate(-110 0)"><g class="move" data-t="0" data-d="0.35" data-dx="110" data-dy="0">{tool}</g></g>'
    return "\n".join(out) + tool


H111 = dict(hook="M98 P100 L4: how many runs?", hsize=54, hook2="4 முறையா, 5 முறையா?", h2size=48, s=0, e=4.8, svg=f"""
<text class="fig" x="24" y="44">TOP VIEW · 1 RUN = 1 HOLE</text><text class="fig" x="754" y="44" text-anchor="end" style="fill:{OR}">HAAS MILL EXAMPLE</text>
<rect x="24" y="150" width="730" height="220" rx="10" fill="#4D7DA3" stroke="{LINE}" stroke-width="2"/>
<text x="40" y="118" style="font:500 40px Plex" fill="#fff">M98 P100 <tspan fill="{OR}">L4</tspan></text>
{runs()}
<g class="a" data-t="2.8">{box(40, 520, 698, 96, GRN, 4, "#12361F", 16)}
<text x="389" y="582" text-anchor="middle" style="font:800 40px Inter" fill="{GRN}">L4 = 4 RUNS IN TOTAL ✓</text></g>
<g class="a" data-t="3.1"><text x="389" y="672" text-anchor="middle" style="font:800 32px Inter" fill="{RED}">NOT 1 + 4 = 5 ✗</text></g>
<text x="389" y="726" text-anchor="middle" style="font:700 22px Inter" fill="{LAB}">SCHEMATIC, NOT TO SCALE</text>""")

R111 = dict(id="111", slug="M98_Subprogram_Repeat_L", scenes=[
 H111,
 dict(s=4.6, e=11.4, tag="RULE  /  02", title="L = total runs", tsize=92, sub="P: எந்த program, L: எத்தனை முறை", ssize=40,
      svg=fig("M98 SUBPROGRAM CALL", "HAAS MILL EXAMPLE", orange=True) + code(40, 70, [
          [("M98 P100 L4", "#E6F0F7")],
          [("P100 ", OR), ("= PROGRAM O00100", "#E6F0F7")],
          [("L4   ", OR), ("= RUN IT 4 TIMES", GRN)],
          [("M99  ", OR), ("= END, GO BACK", "#E6F0F7")]], t0=0.0, dt=0.3, size=36, lh=66, w=698)
          + """<text class="m a" data-t="1.2" x="40" y="398" style="font-size:24px">HAAS MILL: L FROM 1 TO 99</text>
<text class="m a" data-t="1.2" x="40" y="436" style="font-size:24px">M98 = A SEPARATE PROGRAM</text>
<text class="m a" data-t="1.2" x="40" y="472" style="font-size:24px">M97 = N LINE IN THE SAME PROGRAM</text>""",
      body="நான்காவது M99-க்குப் பிறகு main program-ன் அடுத்த வரி.", body_t=0.8),
 dict(s=11.2, e=17.2, tag="EXAMPLE  /  03", title="4 holes, 20 mm apart", tsize=70, sub="ஒரு run, ஒரு hole", ssize=48,
      svg=fig("O00100 (SUBPROGRAM)", "EXAMPLE", orange=True) + code(40, 70, [
          [("G91 G00 X20. ", "#E6F0F7"), ("(NEXT HOLE)", LAB)],
          [("G90          ", OR), ("(ABSOLUTE AGAIN)", LAB)],
          [("(DRILL ONE HOLE HERE)", LAB)],
          [("M99          ", "#E6F0F7"), ("(BACK)", LAB)]], t0=0.0, dt=0.3, size=32, lh=60, w=698)
          + """<text class="w a" data-t="1.2" x="40" y="388" style="font-size:28px">START X0 → X20, X40, X60, X80</text>
<text class="m a" data-t="1.4" x="40" y="430" style="font-size:24px">4 × 20 = 80 mm · Z CLEAR BEFORE EACH X MOVE</text>
<text class="m a" data-t="1.4" x="40" y="468" style="font-size:24px">PART OF A PROGRAM · NOT COMPLETE</text>""",
      body="G90 X20. என்றால் 4 run-உம் அதே X20-ல் நடக்கும்.", body_t=1.0),
 dict(s=17.0, e=23.0, tag="INTERVIEW  /  04", title="What does L4 do?", tsize=84, sub="Say it in one line", ssize=50,
      svg=fig("INTERVIEW ANSWER", "HAAS MILL EXAMPLE", orange=True) + code(40, 70, [
          [("Q: ", OR), ("M98 P100 L4. HOW MANY", "#E6F0F7")],
          [("   ", OR), ("TIMES DOES O00100 RUN?", "#E6F0F7")],
          [("A: ", GRN), ("4 TIMES IN TOTAL. THEN", "#E6F0F7")],
          [("   ", GRN), ("THE NEXT MAIN BLOCK", "#E6F0F7")]], t0=0.0, dt=0.3, size=32, lh=60, w=698)
          + '<text class="m a" data-t="1.2" x="389" y="400" text-anchor="middle" style="font-size:26px">OTHER CONTROLS: FORMAT CAN DIFFER</text>',
      body="Prove-out-ல்: முதலில் L1 கொடுத்து ஒரு run-ஐப் பாருங்கள்.", body_t=1.0),
 dict(s=22.8, e=28.2, tag="REMEMBER  /  05", title="L4 = 4 runs, not 5", tsize=80, sub="M98 P100 L4", ssize=50,
      svg=fig("M98 AND L") + chip(40, 66, 214, "P = PROGRAM", 0.0) + chip(282, 66, 214, "L = RUNS", 0.1, GRN, GRN)
          + chip(524, 66, 214, "M99 = BACK", 0.2) + """
<text class="w a" data-t="0.3" x="40" y="230" style="font-size:30px">"L என்பது மொத்த முறை.</text>
<text class="w a" data-t="0.3" x="40" y="276" style="font-size:30px"> L4 என்றால் 4 முறை,</text>
<text class="w a" data-t="0.3" x="40" y="322" style="font-size:30px"> 1 + 4 அல்ல."</text>
<text class="m a" data-t="0.6" x="40" y="450" style="font-size:24px">HAAS MILL EXAMPLE</text>""",
      cta=True, cta_t=1.0, cta_text="Interview-க்காக save செய்யுங்கள்."),
])


# =====================================================================================================
# REEL 112: Thread turning: decreasing infeed per pass, not equal passes (Sandvik Coromant; pitch 1.5, 0.94 mm in 6 passes).
# Target 28.2 s. CTA: SEND. Hook format: (3) wrong vs right. Options considered:
#   "6 equal thread passes? ✗" (wrong vs right; chosen: a number, wrong way first, layers build up pass by pass from frame 1)
#   "Pass 1: 0.16 or 0.23?" (countdown quiz - rejected: Reel 110 was the quiz)
#   "Last pass cuts 31%" (cold-open - rejected: Reel 109 is the cold open; kept as the panel answer)
# No earlier reel covers thread turning infeed (30 = M10 x 1.5 meaning, 54 = thread milling, 45 = plug gauge, 60 = pitch gauge).
# Sources (read 31 Dec 2026 through web search extracts; pages not opened or viewed):
#   Sandvik Coromant "How to choose infeed method in thread turning operations": decreasing depth per pass is the first choice for all
#     thread turning; first pass deepest; more balanced chip area. Constant depth: less productive, not for pitches larger than 1.5 mm.
#   Sandvik Coromant "Threading formulas and definitions": total depth 0.94 mm, pitch 1.5, 6 passes -> 0.23, 0.19, 0.17, 0.14, 0.11, 0.10 mm;
#     cumulative depth = ap / sqrt(nap - 1) x sqrt(Y), Y = 0.3, 1, then pass number - 1. Starting values.
# Math: 0.94 / sqrt(5) = 0.420; x sqrt(0.3) = 0.23, x 1 = 0.42, x sqrt(2) = 0.59, x sqrt(3) = 0.73, x 2 = 0.84, x sqrt(5) = 0.94.
#   Equal passes: 0.94 / 6 = 0.157. Simple V model (area ~ depth^2): equal last pass (36 - 25) / 36 = 31%, first 3%;
#   decreasing: 0.3 / 5 = 6%, 14%, then 20% each.
# Turning: the workpiece rotates, the tool feeds.
EQ = [0.94 * k / 6 for k in range(1, 7)]
DE = [0.23, 0.42, 0.59, 0.73, 0.84, 0.94]


def vee(x, deps, col, lab, last, t_last):
    s, cx, top, hw = 290 / 0.94, x + 175, 120, 0.57735
    out = [f'<rect x="{x}" y="{top}" width="350" height="330" fill="#4D7DA3"/>']
    prev = 0
    cols = ["#E6F0F7", "#AFC6D8"]
    for k, d in enumerate(deps):
        # V of depth d minus V of depth prev; both grooves are open at the top, so each pass removes a V-shaped layer.
        D, P = d * s, prev * s
        pth = f'M{cx - D*hw:.1f} {top}L{cx} {top + D:.1f}L{cx + D*hw:.1f} {top}H{cx + P*hw:.1f}L{cx} {top + P:.1f}L{cx - P*hw:.1f} {top}z'
        f = col if k == 5 else cols[k % 2]
        out.append(f'<path class="a" data-t="{0 if k == 0 else 0.05 + k*0.4:.2f}" d="{pth}" fill="{f}" stroke="{PANEL}" stroke-width="2"/>')
        prev = d
    out.append(f'<rect x="{x}" y="{top}" width="350" height="330" fill="none" stroke="{LINE}" stroke-width="3"/>')
    out.append(f'<text x="{cx}" y="100" text-anchor="middle" style="font:800 28px Inter" fill="{col}">{lab}</text>')
    out.append(f'<g class="a" data-t="{t_last}">{box(x, 470, 350, 100, col, 4, "#0A2236", 14)}<text x="{cx}" y="510" text-anchor="middle" style="font:700 24px Inter" fill="#fff">LAST PASS CUTS</text>'
               f'<text x="{cx}" y="552" text-anchor="middle" style="font:800 36px Inter" fill="{col}">{last}</text></g>')
    return "\n".join(out)


H112 = dict(hook="6 equal thread passes? ✗", hsize=60, hook2="கடைசி pass-ல் load அதிகம்", h2size=46, s=0, e=4.8, svg=f"""
<text class="fig" x="24" y="44">THREAD TURNING · P 1.5</text><text class="fig" x="754" y="44" text-anchor="end" style="fill:{OR}">DEPTH 0.94 mm</text>
{vee(28, EQ, RED, "EQUAL: 0.157 × 6", "≈ 31% ✗", 2.3)}
{vee(400, DE, GRN, "DECREASING", "≈ 20% ✓", 2.5)}
<g class="a" data-t="2.8">{box(28, 590, 722, 88, GRN, 3, "#12361F", 16)}
<text x="389" y="646" text-anchor="middle" style="font:800 34px Inter" fill="{GRN}">0.23 FIRST → 0.10 LAST ✓</text></g>
<text x="389" y="724" text-anchor="middle" style="font:700 22px Inter" fill="{LAB}">SIMPLE 60° V MODEL · % OF METAL REMOVED</text>""")

R112 = dict(id="112", slug="Threading_Decreasing_Infeed_Passes", scenes=[
 H112,
 dict(s=4.6, e=11.4, tag="RULE  /  02", title="Deep first, light last", tsize=74, sub="Pass-க்கு pass ஆழம் குறையும்", ssize=44,
      svg=fig("P 1.5 · 6 PASSES", "SANDVIK COROMANT", orange=True) + code(40, 70, [
          [("PASS 1  0.23   ", "#E6F0F7"), ("TOTAL 0.23", LAB)],
          [("PASS 2  0.19   ", "#E6F0F7"), ("TOTAL 0.42", LAB)],
          [("PASS 3  0.17   ", "#E6F0F7"), ("TOTAL 0.59", LAB)],
          [("PASS 4  0.14   ", "#E6F0F7"), ("TOTAL 0.73", LAB)],
          [("PASS 5  0.11   ", "#E6F0F7"), ("TOTAL 0.84", LAB)],
          [("PASS 6  0.10   ", "#E6F0F7"), ("TOTAL 0.94", GRN)]], t0=0.0, dt=0.2, size=32, lh=52, w=698)
          + """<text class="m a" data-t="1.4" x="40" y="452" style="font-size:24px">mm, RADIAL DEPTH · STARTING VALUES</text>""",
      body="ஆழம் கூடக் கூட insert-ன் வெட்டும் நீளமும் கூடும்.", body_t=0.8),
 dict(s=11.2, e=17.2, tag="WHY  /  03", title="Keep the load even", tsize=80, sub="ஒவ்வொரு pass-ன் chip area", ssize=46,
      svg=fig("METAL PER PASS", "V MODEL, APPROX.", orange=True) + code(40, 70, [
          [("PASS     1    2   3   4   5   6", LAB)],
          [("EQUAL    3%   8  14  19  25  ", "#E6F0F7"), ("31", RED)],
          [("DECR.    6%  14  20  20  20  ", "#E6F0F7"), ("20", GRN)]], t0=0.0, dt=0.4, size=31, lh=76, w=698)
          + """<text class="m a" data-t="1.4" x="40" y="372" style="font-size:24px">V AREA GROWS WITH DEPTH SQUARED</text>
<text class="m a" data-t="1.4" x="40" y="410" style="font-size:24px">EQUAL DEPTH: SANDVIK SAYS NOT FOR</text>
<text class="m a" data-t="1.4" x="40" y="446" style="font-size:24px">PITCH ABOVE 1.5 mm; LESS PRODUCTIVE</text>""",
      body="சம ஆழம் கொடுத்தால் கடைசி pass அதிக metal வெட்டும்.", body_t=1.0),
 dict(s=17.0, e=23.0, tag="INTERVIEW  /  04", title="Why reduce the depth?", tsize=68, sub="Say it in one line", ssize=50,
      svg=fig("INTERVIEW ANSWER", "CNC TURNING", orange=True) + code(40, 70, [
          [("Q: ", OR), ("WHY IS EACH THREADING", "#E6F0F7")],
          [("   ", OR), ("PASS SMALLER?", "#E6F0F7")],
          [("A: ", GRN), ("THE V GETS WIDER. LESS", "#E6F0F7")],
          [("   ", GRN), ("DEPTH KEEPS LOAD EVEN", "#E6F0F7")]], t0=0.0, dt=0.3, size=32, lh=60, w=698)
          + '<text class="m a" data-t="1.2" x="389" y="400" text-anchor="middle" style="font-size:26px">INSERT MAKER DATA DECIDES</text>',
      body="Interview-ல்: \"முதல் pass ஆழம், கடைசி pass லேசு.\"", body_t=1.0),
 dict(s=22.8, e=28.2, tag="REMEMBER  /  05", title="0.23 first, 0.10 last", tsize=76, sub="Equal ✗ · Decreasing ✓", ssize=48,
      svg=fig("THREADING PASSES") + chip(40, 66, 336, "EQUAL PASSES ✗", 0.0, RED, RED) + chip(402, 66, 336, "DECREASING ✓", 0.1, GRN, GRN) + """
<text class="w a" data-t="0.3" x="40" y="230" style="font-size:30px">"Thread ஆழமாகும்போது</text>
<text class="w a" data-t="0.3" x="40" y="276" style="font-size:30px"> ஒவ்வொரு pass-ன் ஆழத்தைக் குறை.</text>
<text class="w a" data-t="0.3" x="40" y="322" style="font-size:30px"> Insert மீது load சீராக இருக்கும்."</text>
<text class="m a" data-t="0.6" x="40" y="450" style="font-size:24px">TURNING · WORKPIECE ROTATES</text>""",
      cta=True, cta_t=1.0, cta_icon="send", cta_text="நண்பருக்கு அனுப்புங்கள்."),
])

REELS = [R109, R111, R112]
