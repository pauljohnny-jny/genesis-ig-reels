from gen import *


def box(x, y, w, h, stroke=LINE, sw=2, fill="#123A57", rx=12):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"/>'


def chip(x, y, w, lab, t, col="#fff", stroke=LINE):
    return (f'<g class="a" data-t="{t:.2f}">{box(x, y, w, 64, stroke, 3 if stroke != LINE else 2)}'
            f'<text x="{x + w/2:.0f}" y="{y + 43}" text-anchor="middle" style="font:700 24px Inter" fill="{col}">{esc(lab)}</text></g>')


# All reels: scenes overlap by 0.2 s and crossfade.


# =====================================================================================================
# REEL 109 rev 3 (replaces rev 2 in batchAW.py; reviewer correction of 31 Dec 2026):
#   - rev 2 said without qualification that the tool length is not counted in the G28 move. Haas texts differ by control version:
#     the Haas V Series manual (June 2004, 96-9100 rev J, printed p.211; read by the reviewer) applies work and tool offsets to the
#     intermediate move and then cancels the length offset; the Mill Programming Workbook says G28 does not recognize it.
#     Scenes 2, 3 and 5 and the caption now say that this depends on the control and software version.
# Rev 2 notes (reviewer correction of 30 Dec 2026):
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
          + """<text class="m a" data-t="1.2" x="40" y="392" style="font-size:24px">G90: Z0 = WORK ZERO</text>
<text class="m a" data-t="1.2" x="40" y="426" style="font-size:24px">G91: Z0 = MOVE 0 mm FROM HERE</text>
<text class="mo a" data-t="1.2" x="40" y="466" style="font-size:24px">TOOL OFFSET HERE: VARIES BY CONTROL</text>
<text class="mo a" data-t="1.2" x="40" y="498" style="font-size:24px">AND SOFTWARE VERSION · SEE MANUAL</text>""",
      body="G90-ல் part, clamp மீது rapid-ல் மோதும் ஆபத்து உண்டு.", body_t=0.8),
 dict(s=11.2, e=17.2, tag="AFTER G28  /  03", title="Back to G90, G43", tsize=84, sub="அடுத்த cut-க்கு முன் check", ssize=46,
      svg=fig("Z RETRACT ONLY", "HAAS MILL EXAMPLE", orange=True) + code(40, 70, [
          [("G91 G28 Z0", GRN), ("   (Z HOME)", LAB)],
          [("G90", OR), ("          (ABSOLUTE AGAIN)", LAB)]], t0=0.0, dt=0.4, size=32, lh=64, w=698)
          + """<text class="mo a" data-t="0.9" x="40" y="284" style="font-size:26px">BEFORE THE NEXT Z MOVE:</text>
<text class="w a" data-t="1.0" x="40" y="330" style="font-size:28px">1. G90 ACTIVE</text>
<text class="w a" data-t="1.1" x="40" y="372" style="font-size:28px">2. CORRECT WORK OFFSET (G54...)</text>
<text class="w a" data-t="1.2" x="40" y="414" style="font-size:28px">3. G43 H: TOOL LENGTH OFFSET AGAIN</text>
<text class="m a" data-t="1.2" x="40" y="466" style="font-size:24px">G91 IS MODAL · NOT A COMPLETE PROGRAM</text>
<text class="mo a" data-t="1.2" x="40" y="500" style="font-size:24px">G28 OFFSET RULE: VARIES BY VERSION</text>""",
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
<text class="mo a" data-t="0.6" x="40" y="446" style="font-size:24px">G28 TOOL OFFSET: VARIES BY VERSION</text>
<text class="m a" data-t="0.6" x="40" y="482" style="font-size:24px">HAAS MILL EXAMPLE · CHECK YOUR MANUAL</text>""",
      cta=True, cta_t=1.0, cta_text="Interview-க்காக save செய்யுங்கள்."),
])


# =====================================================================================================
# REEL 113: M00 always stops; M01 stops only when OPTIONAL STOP is on (Haas mill example).
# Target 28.2 s. CTA: SAVE. Hook format: (4) verbatim interview question. Options considered:
#   "M00 vs M01: difference?" (interview question; chosen: two codes, both programs run from frame 1, answered at 2.3 s)
#   "M01 did not stop. Why?" (cold-open - rejected: Reel 109 is the cold open)
#   "M01 always stops? X" (wrong vs right - rejected: Reel 114 is wrong vs right)
# No earlier reel covers M00 or M01.
# Sources (read 1 Jan 2027 through web search extracts; pages not opened or viewed):
#   Haas mill M00 page (haascnc.com/service/codes-settings.type=mcode.machine=mill.value=M00.html): stops the axes, the spindle, turns off the
#     coolant; next block highlighted; CYCLE START continues from it.
#   Haas mill M01 page (...value=M01.html): works the same as M00, except the optional stop feature must be on; [OPTION STOP] toggles it.
#   Haas Mill Programming Workbook: after M00/M01 the program must command the spindle and the coolant on again.
def lane(x, mcode, dy, d, col, verdict, sub):
    rows = ["(TOOL 1 DONE)", mcode, "(NEXT BLOCK)", "(TOOL 2...)"]
    out = [f'<rect x="{x}" y="120" width="350" height="340" rx="12" fill="#0A2236" stroke="{LINE}" stroke-width="3"/>']
    out.append(f'<g class="move" data-t="0" data-d="{d}" data-dx="0" data-dy="{dy}"><rect x="{x+8}" y="138" width="334" height="64" rx="8" fill="#2E5878"/><path d="M{x+18} 152L{x+44} 170L{x+18} 188z" fill="{OR}"/></g>')
    for k, r in enumerate(rows):
        big = k == 1
        out.append(f'<text x="{x+62}" y="{182 + k*80 if big else 180 + k*80}" style="font:{"800 40px Inter" if big else "500 28px Plex"}" fill="{col if big else "#E6F0F7"}">{r}</text>')
    out.append(f'<g class="a" data-t="2.3">{box(x, 480, 350, 104, col, 4, "#0A2236", 14)}<text x="{x+175}" y="524" text-anchor="middle" style="font:800 34px Inter" fill="{col}">{verdict}</text>'
               f'<text x="{x+175}" y="562" text-anchor="middle" style="font:700 24px Inter" fill="#fff">{sub}</text></g>')
    return "\n".join(out)


H113 = dict(hook="M00 vs M01: difference?", hsize=64, hook2="எது எப்போதும் நிற்கும்?", h2size=48, s=0, e=4.8, svg=f"""
<text class="fig" x="24" y="44">HAAS MILL EXAMPLE</text><text class="fig" x="754" y="44" text-anchor="end" style="fill:{OR}">OPTIONAL STOP: OFF</text>
<text x="203" y="98" text-anchor="middle" style="font:700 26px Inter" fill="#fff">PROGRAM A</text><text x="575" y="98" text-anchor="middle" style="font:700 26px Inter" fill="#fff">PROGRAM B</text>
{lane(28, "M00", 80, 1.2, GRN, "STOPS", "ALWAYS")}
{lane(400, "M01", 240, 2.4, RED, "NO STOP", "OPTIONAL STOP IS OFF")}
<g class="a" data-t="2.9">{box(28, 606, 722, 84, GRN, 3, "#12361F", 16)}
<text x="389" y="660" text-anchor="middle" style="font:800 31px Inter" fill="{GRN}">M01 STOPS ONLY IF OPT. STOP IS ON</text></g>
<text x="389" y="730" text-anchor="middle" style="font:700 22px Inter" fill="{LAB}">SCHEMATIC · NOT COMPLETE PROGRAMS</text>""")

R113 = dict(id="113", slug="M00_vs_M01_Optional_Stop", scenes=[
 H113,
 dict(s=4.6, e=11.4, tag="RULE  /  02", title="M00: stop. M01: maybe.", tsize=66, sub="M01: button ON என்றால் மட்டும்", ssize=44,
      svg=fig("PROGRAM STOP CODES", "HAAS MILL EXAMPLE", orange=True) + code(40, 70, [
          [("M00 ", OR), ("= STOPS EVERY TIME", GRN)],
          [("M01 ", OR), ("= STOPS ONLY IF", "#E6F0F7")],
          [("      OPTION STOP IS ON", "#E6F0F7")],
          [("CYCLE START ", OR), ("= CONTINUE", "#E6F0F7")]], t0=0.0, dt=0.3, size=34, lh=66, w=698)
          + """<text class="m a" data-t="1.2" x="40" y="400" style="font-size:24px">WHEN THEY STOP, BOTH STOP THE AXES</text>
<text class="m a" data-t="1.2" x="40" y="436" style="font-size:24px">AND SPINDLE, AND TURN COOLANT OFF</text>
<text class="mo a" data-t="1.2" x="40" y="478" style="font-size:24px">A PROGRAM STOP IS NOT A LOCKOUT</text>""",
      body="[OPTION STOP] key M01-ஐ ON, OFF செய்யும்.", body_t=0.8),
 dict(s=11.2, e=17.2, tag="EXAMPLE  /  03", title="After the stop", tsize=92, sub="Spindle, coolant மீண்டும் ON", ssize=46,
      svg=fig("RESTART AFTER STOP", "HAAS MILL EXAMPLE", orange=True) + code(40, 70, [
          [("(Z CLEAR OF THE PART)", LAB)],
          [("M01        ", OR), ("(CHECK SIZE)", LAB)],
          [("S3000 M03  ", "#E6F0F7"), ("(SPINDLE ON)", LAB)],
          [("M08        ", "#E6F0F7"), ("(COOLANT ON)", LAB)]], t0=0.0, dt=0.3, size=32, lh=60, w=698)
          + """<text class="w a" data-t="1.2" x="40" y="388" style="font-size:28px">M03, M08: COMMAND THEM AGAIN</text>
<text class="m a" data-t="1.4" x="40" y="432" style="font-size:24px">S3000 IS AN EXAMPLE VALUE</text>
<text class="m a" data-t="1.4" x="40" y="468" style="font-size:24px">PART OF A PROGRAM · NOT COMPLETE</text>""",
      body="Spindle ON ஆகாமல் tool feed ஆனால் tool உடையலாம்.", body_t=1.0),
 dict(s=17.0, e=23.0, tag="INTERVIEW  /  04", title="M00 or M01?", tsize=92, sub="Say it in one line", ssize=50,
      svg=fig("INTERVIEW ANSWER", "HAAS MILL EXAMPLE", orange=True) + code(40, 70, [
          [("Q: ", OR), ("M00 AND M01: WHAT IS", "#E6F0F7")],
          [("   ", OR), ("THE DIFFERENCE?", "#E6F0F7")],
          [("A: ", GRN), ("M00 ALWAYS STOPS. M01", "#E6F0F7")],
          [("   ", GRN), ("NEEDS OPTIONAL STOP ON", "#E6F0F7")]], t0=0.0, dt=0.3, size=32, lh=60, w=698)
          + '<text class="m a" data-t="1.2" x="389" y="400" text-anchor="middle" style="font-size:26px">OTHER CONTROLS: CHECK THE MANUAL</text>',
      body="கட்டாய வேலைக்கு M00; தேவைப்பட்டால் check-க்கு M01.", body_t=1.0),
 dict(s=22.8, e=28.2, tag="REMEMBER  /  05", title="M00 always, M01 if ON", tsize=70, sub="OPTION STOP-ஐப் பாருங்கள்", ssize=42,
      svg=fig("M00 AND M01") + chip(40, 66, 336, "M00: ALWAYS", 0.0, GRN, GRN) + chip(402, 66, 336, "M01: IF ON", 0.1, OR, OR) + """
<text class="w a" data-t="0.3" x="40" y="230" style="font-size:30px">"M00 எப்போதும் நிற்கும்.</text>
<text class="w a" data-t="0.3" x="40" y="276" style="font-size:30px"> M01, OPTIONAL STOP ON</text>
<text class="w a" data-t="0.3" x="40" y="322" style="font-size:30px"> என்றால் மட்டும் நிற்கும்."</text>
<text class="mo a" data-t="0.6" x="40" y="410" style="font-size:24px">THEN M03 AND M08 AGAIN</text>
<text class="m a" data-t="0.6" x="40" y="450" style="font-size:24px">HAAS MILL EXAMPLE</text>""",
      cta=True, cta_t=1.0, cta_text="Interview-க்காக save செய்யுங்கள்."),
])


# =====================================================================================================
# REEL 114: Turning, fast flank wear: check the cutting speed first; cutting ap costs output and changes tool life little.
# Target 28.2 s. CTA: SEND. Hook format: (3) wrong vs right. Options considered:
#   "Fast flank wear: cut ap? X" (wrong vs right; chosen: names the mistake, both output bars shrink from frame 1, answered at 2.3 s)
#   "vc, fn, ap: which wears most?" (countdown quiz - rejected: Reel 110 is the quiz)
#   "Output halved, tool still worn" (cold-open - rejected: Reel 109 is the cold open, and it claims a test result)
# Reel 24 = wear types, 62 = milling removal rate, 107 = G50/G96, 110 = smallest ap. None ranks vc, fn and ap.
# Sources (read 1 Jan 2027 through web search extracts; documents not opened or viewed):
#   Sandvik Coromant "How to improve tool life in turning" (sandvik.coromant.com/en-gb/knowledge/general-turning/how-to-improve-tool-life-in-turning)
#     and Turning Handbook C-1020:18: vc has a large effect on tool life, fn less than vc, ap little. Best tool life: maximize ap, maximize fn,
#     then adjust vc. vc too high: rapid flank wear; too low: built-up edge. Excessive flank wear: reduce cutting speed.
#   Sandvik Coromant "Turning formulas": Q = vc x ap x fn (cm3/min; m/min, mm, mm/r).
# Math: 200 x 3 x 0.3 = 180; ap 1.5 -> 90 (-50%); vc 160 -> 144 (-20%). Example data, no tool life number is claimed.
# Turning: the workpiece rotates, the tool feeds.
def qbar(y, frac, col, lab, after, eff):
    w = 700
    return f"""<text x="40" y="{y}" style="font:800 34px Inter" fill="{col}">{lab}</text>
<svg x="40" y="{y+18}" width="{w}" height="70" viewBox="0 0 {w} 70"><rect width="{w}" height="70" fill="{col}"/>
<g class="move" data-t="0" data-d="2.2" data-dx="{-w*(1-frac):.0f}" data-dy="0"><rect x="{w}" width="{w}" height="70" fill="#0A2236"/></g></svg>
<rect x="40" y="{y+18}" width="{w}" height="70" fill="none" stroke="{LINE}" stroke-width="3" stroke-dasharray="8 6"/>
<g class="a" data-t="2.0"><text x="40" y="{y+128}" style="font:700 28px Inter" fill="#fff">{after}</text></g>
<g class="a" data-t="2.3"><text x="40" y="{y+168}" style="font:800 28px Inter" fill="{col}">{eff}</text></g>"""


H114 = dict(hook="Fast flank wear: cut ap? ✗", hsize=58, hook2="முதலில் cutting speed-ஐப் பாருங்கள்", h2size=38, s=0, e=4.8, svg=f"""
<text class="fig" x="24" y="44">TURNING · OUTPUT Q</text><text class="fig" x="754" y="44" text-anchor="end" style="fill:{OR}">START: 180 cm³/min</text>
{qbar(112, 0.5, RED, "ap 3 → 1.5 mm ✗", "Q 90 cm³/min  (−50%)", "TOOL LIFE EFFECT: LITTLE")}
{qbar(352, 0.8, GRN, "vc 200 → 160 m/min ✓", "Q 144 cm³/min  (−20%)", "TOOL LIFE EFFECT: LARGE")}
<g class="a" data-t="2.7">{box(28, 570, 722, 92, GRN, 3, "#12361F", 16)}
<text x="389" y="628" text-anchor="middle" style="font:800 34px Inter" fill="{GRN}">CHECK vc FIRST, NOT ap ✓</text></g>
<text x="389" y="718" text-anchor="middle" style="font:700 22px Inter" fill="{LAB}">EXAMPLE DATA · fn 0.3 mm/rev · NOT A TEST RESULT</text>""")

R114 = dict(id="114", slug="Turning_Tool_Life_vc_fn_ap", scenes=[
 H114,
 dict(s=4.6, e=11.4, tag="RULE  /  02", title="vc > fn > ap", tsize=92, sub="Tool life மீது தாக்கம்", ssize=48,
      svg=fig("EFFECT ON TOOL LIFE", "SANDVIK COROMANT", orange=True) + code(40, 70, [
          [("vc  ", OR), ("LARGE EFFECT", RED)],
          [("fn  ", OR), ("LESS THAN vc", "#E6F0F7")],
          [("ap  ", OR), ("LITTLE EFFECT", GRN)]], t0=0.0, dt=0.3, size=38, lh=72, w=698)
          + """<text class="w a" data-t="1.0" x="40" y="370" style="font-size:27px">SET ap FIRST, THEN fn, THEN ADJUST vc</text>
<text class="m a" data-t="1.2" x="40" y="414" style="font-size:24px">vc = CUTTING SPEED, fn = FEED PER REV</text>
<text class="m a" data-t="1.2" x="40" y="450" style="font-size:24px">ap = DEPTH OF CUT (ONE SIDE)</text>
<text class="m a" data-t="1.2" x="40" y="486" style="font-size:24px">STAY INSIDE THE INSERT MAKER LIMITS</text>""",
      body="vc கூடினால் edge-ல் வெப்பம் கூடும்; wear வேகமாகும்.", body_t=0.8),
 dict(s=11.2, e=17.2, tag="EXAMPLE  /  03", title="What does it cost?", tsize=78, sub="Q = vc × ap × fn", ssize=50,
      svg=fig("METAL REMOVAL RATE", "cm³/min", orange=True) + code(40, 70, [
          [("START  200 × 3   × 0.3 = ", "#E6F0F7"), ("180", OR)],
          [("ap ↓   200 × 1.5 × 0.3 = ", "#E6F0F7"), (" 90", RED)],
          [("vc ↓   160 × 3   × 0.3 = ", "#E6F0F7"), ("144", GRN)]], t0=0.0, dt=0.4, size=33, lh=74, w=698)
          + """<text class="w a" data-t="1.4" x="40" y="376" style="font-size:28px">HALF THE ap = HALF THE OUTPUT</text>
<text class="m a" data-t="1.4" x="40" y="420" style="font-size:24px">vc m/min · ap mm · fn mm/rev</text>
<text class="m a" data-t="1.4" x="40" y="456" style="font-size:24px">EXAMPLE VALUES, NOT A RECOMMENDATION</text>""",
      body="ap பாதி என்றால் அதே metal-க்கு இரண்டு மடங்கு நேரம்.", body_t=1.0),
 dict(s=17.0, e=23.0, tag="INTERVIEW  /  04", title="Which one first?", tsize=84, sub="Say it in one line", ssize=50,
      svg=fig("INTERVIEW ANSWER", "CNC TURNING", orange=True) + code(40, 70, [
          [("Q: ", OR), ("FAST FLANK WEAR. WHAT", "#E6F0F7")],
          [("   ", OR), ("DO YOU CHECK FIRST?", "#E6F0F7")],
          [("A: ", GRN), ("CUTTING SPEED. IT HAS", "#E6F0F7")],
          [("   ", GRN), ("THE LARGEST EFFECT", "#E6F0F7")]], t0=0.0, dt=0.3, size=32, lh=60, w=698)
          + """<text class="m a" data-t="1.2" x="40" y="392" style="font-size:24px">vc TOO LOW: BUILT-UP EDGE</text>
<text class="m a" data-t="1.2" x="40" y="430" style="font-size:24px">CHIPPING OR BREAKAGE: OTHER CAUSES</text>
<text class="m a" data-t="1.2" x="40" y="468" style="font-size:24px">ALSO CHECK COOLANT AND GRADE</text>""",
      body="முதலில் insert-ன் wear எந்த வகை என்று பாருங்கள்.", body_t=1.0),
 dict(s=22.8, e=28.2, tag="REMEMBER  /  05", title="Flank wear: vc first", tsize=78, sub="ap குறைப்பது முதல் தீர்வு அல்ல", ssize=42,
      svg=fig("FAST FLANK WEAR") + chip(40, 66, 336, "CUT ap FIRST ✗", 0.0, RED, RED) + chip(402, 66, 336, "CHECK vc FIRST ✓", 0.1, GRN, GRN) + """
<text class="w a" data-t="0.3" x="40" y="230" style="font-size:30px">"Tool life-ஐ அதிகம் பாதிப்பது vc.</text>
<text class="w a" data-t="0.3" x="40" y="276" style="font-size:30px"> அடுத்து feed.</text>
<text class="w a" data-t="0.3" x="40" y="322" style="font-size:30px"> ap-ன் தாக்கம் குறைவு."</text>
<text class="m a" data-t="0.6" x="40" y="450" style="font-size:24px">TURNING · WORKPIECE ROTATES</text>""",
      cta=True, cta_t=1.0, cta_icon="send", cta_text="நண்பருக்கு அனுப்புங்கள்."),
])

REELS = [R109, R113, R114]
