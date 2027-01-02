from gen import *


def box(x, y, w, h, stroke=LINE, sw=2, fill="#123A57", rx=12):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"/>'


def chip(x, y, w, lab, t, col="#fff", stroke=LINE):
    return (f'<g class="a" data-t="{t:.2f}">{box(x, y, w, 64, stroke, 3 if stroke != LINE else 2)}'
            f'<text x="{x + w/2:.0f}" y="{y + 43}" text-anchor="middle" style="font:700 24px Inter" fill="{col}">{esc(lab)}</text></g>')


# Both reels: scenes overlap by 0.2 s and crossfade.


# =====================================================================================================
# REEL 115: G98 vs G99 return level with a clamp between two holes (Haas mill example).
# Target 28.2 s. CTA: SAVE. Hook format: (1) cold-open demo. Options considered:
#   "G99: drill hits the clamp" (cold-open; chosen: a code, the drill runs into the clamp from frame 1, the fix at 2.4 s)
#   "G98 or G99 near a clamp?" (countdown quiz - rejected: Reel 116 is the quiz)
#   "G98 vs G99: difference?" (interview question - rejected: Reel 113 was the interview question; kept as scene 4)
# Reel 10 compares G81/G83/G73 only; no earlier reel covers G98/G99.
# Sources (read 2 Jan 2027 through web search extracts; documents not opened or viewed):
#   Haas Mill Operator's Manual, G-codes (haascnc.com/service/online-operator-s-manuals/mill-operator-s-manual/mill---g-codes.html):
#     G98 returns Z to its height before the canned cycle, G99 to the R height; G98 is the default; the setting stays for later cycles.
#   Haas Mill Programming Workbook: G98 lets the tool go up and around a part, fixture or clamp in the path to the next location;
#     G99 stays at the R plane between holes when there is no obstruction; "G98 X.. Y.." = back to the initial point after drilling.
#   Haas Factory Outlet (Productivity) Mill Programming 2026: Z goes back to the initial height after the second hole, so the tool
#     can move over the toe clamp to the next hole. Hence G98 goes on the hole BEFORE the clamp.
# Example values: clamp top Z15, initial Z25, R2. Drawing not to scale.
def drill(x, tip):
    return (f'<rect x="{x-32}" y="{tip-180}" width="64" height="62" rx="6" fill="#9FC3DD" stroke="#fff" stroke-width="2"/>'
            f'<path d="M{x-18} {tip-118}H{x+18}V{tip-12}L{x} {tip}L{x-18} {tip-12}z" fill="{OR}" stroke="#FFD9AE" stroke-width="2"/>'
            f'<path d="M{x-18} {tip-40}L{x+18} {tip-62}M{x-18} {tip-76}L{x+18} {tip-98}" stroke="{PANEL}" stroke-width="5"/>')


H115 = dict(hook="G99: drill hits the clamp", hsize=62, hook2="Hole 2-லேயே G98 வேண்டும்", h2size=46, s=0, e=5.0, flash_t=0.75, svg=f"""
<text class="fig" x="24" y="40">HAAS MILL EXAMPLE</text><text class="fig" x="754" y="40" text-anchor="end" style="fill:{OR}">G81 DRILLING</text>
<path d="M24 240H754" stroke="{GRN}" stroke-width="3" stroke-dasharray="10 9"/><text x="24" y="228" style="font:700 24px Inter" fill="{GRN}">START Z25</text>
<path d="M24 436H754" stroke="{RED}" stroke-width="3" stroke-dasharray="10 9"/><text x="24" y="424" style="font:700 24px Inter" fill="{RED}">R2</text>
<rect x="24" y="470" width="730" height="130" fill="#4D7DA3"/>
<rect x="112" y="470" width="36" height="72" fill="#0A2236"/><rect x="262" y="470" width="36" height="72" fill="#0A2236"/>
<path d="M602 470V542H638V470" fill="none" stroke="#E6F0F7" stroke-width="3" stroke-dasharray="7 6"/>
<text x="130" y="584" text-anchor="middle" style="font:800 32px Inter" fill="#fff">1</text><text x="280" y="584" text-anchor="middle" style="font:800 32px Inter" fill="#fff">2</text><text x="620" y="584" text-anchor="middle" style="font:800 32px Inter" fill="#fff">3</text>
<g class="shake" data-t="0.75"><rect x="400" y="330" width="110" height="140" rx="6" fill="#7E8E9B" stroke="#fff" stroke-width="3"/><text x="455" y="410" text-anchor="middle" style="font:800 24px Inter" fill="#0A2236">CLAMP</text></g>
<g class="until" data-end="2.4"><g class="move" data-t="0" data-d="0.9" data-dx="102" data-dy="0">{drill(280, 436)}</g></g>
<g class="a" data-t="0.8"><g class="until" data-end="2.4">{box(24, 622, 730, 76, RED, 3, "#3A1A1A", 16)}
<text x="389" y="672" text-anchor="middle" style="font:800 32px Inter" fill="{RED}">G99 STAYS AT R2 BETWEEN HOLES ✗</text></g></g>
<g class="a" data-t="2.4"><path d="M280 436V240H620V436" fill="none" stroke="{GRN}" stroke-width="6"/>
<g class="move" data-t="3.7" data-d="0.5" data-dx="0" data-dy="196"><g class="move" data-t="3.0" data-d="0.7" data-dx="340" data-dy="0"><g class="move" data-t="2.5" data-d="0.5" data-dx="0" data-dy="-196">{drill(280, 436)}</g></g></g>
{box(24, 622, 730, 76, GRN, 3, "#12361F", 16)}
<text x="389" y="672" text-anchor="middle" style="font:800 32px Inter" fill="{GRN}">G98 ON HOLE 2: UP, THEN OVER ✓</text></g>
<text x="389" y="736" text-anchor="middle" style="font:700 22px Inter" fill="{LAB}">SCHEMATIC · NOT TO SCALE</text>""")

R115 = dict(id="115", slug="G98_vs_G99_Clamp_Between_Holes", scenes=[
 H115,
 dict(s=4.8, e=11.4, tag="RULE  /  02", title="G98 high, G99 low", tsize=84, sub="Hole முடிந்ததும் Z எங்கே போகும்", ssize=41,
      svg=fig("Z AFTER EACH HOLE", "HAAS MILL EXAMPLE", orange=True) + code(40, 70, [
          [("G98 ", GRN), ("→ BACK TO INITIAL Z", "#E6F0F7")],
          [("G99 ", OR), ("→ BACK TO R PLANE", "#E6F0F7")]], t0=0.0, dt=0.4, size=38, lh=84, w=698)
          + """<text class="m a" data-t="0.9" x="40" y="318" style="font-size:25px">INITIAL Z = Z JUST BEFORE THE CYCLE</text>
<text class="m a" data-t="0.9" x="40" y="360" style="font-size:25px">BOTH STAY ACTIVE UNTIL CHANGED</text>
<text class="m a" data-t="0.9" x="40" y="402" style="font-size:25px">HAAS DEFAULT: G98</text>
<text class="mo a" data-t="1.3" x="40" y="462" style="font-size:25px">CLEAR PATH → G99 SAVES TIME</text>""",
      body="Clamp, fixture வழியில் இருந்தால் G98; பாதை திறந்திருந்தால் G99.", body_t=0.8),
 dict(s=11.2, e=17.6, tag="EXAMPLE  /  03", title="G98 on hole 2", tsize=92, sub="Clamp-க்கு முன் உள்ள hole-ல்", ssize=46,
      svg=fig("CLAMP TOP Z15", "HAAS MILL EXAMPLE", orange=True) + code(40, 66, [
          [("G43 H01 Z25.  ", "#E6F0F7"), ("(INITIAL Z)", LAB)],
          [("G99", OR), (" G81 X20. Z-10. R2. F120.", "#E6F0F7")],
          [("G98", GRN), (" X40.  ", "#E6F0F7"), ("(2, THEN UP TO Z25)", LAB)],
          [("G99", OR), (" X90.  ", "#E6F0F7"), ("(3, OVER THE CLAMP)", LAB)],
          [("G80", "#E6F0F7")]], t0=0.0, dt=0.3, size=30, lh=58, w=698)
          + """<text class="mo a" data-t="1.5" x="40" y="428" style="font-size:24px">G98 ON HOLE 3 IS TOO LATE</text>
<text class="m a" data-t="1.5" x="40" y="462" style="font-size:24px">G90 ACTIVE · mm · Z0 = PART TOP</text>
<text class="m a" data-t="1.5" x="40" y="496" style="font-size:24px">NOT A COMPLETE PROGRAM</text>""",
      body="G98, அந்த hole முடிந்த பிறகு வேலை செய்யும்.", body_t=1.0),
 dict(s=17.4, e=23.0, tag="INTERVIEW  /  04", title="G98 vs G99?", tsize=92, sub="Say it in one line", ssize=50,
      svg=fig("INTERVIEW ANSWER", "HAAS MILL EXAMPLE", orange=True) + code(40, 70, [
          [("Q: ", OR), ("CLAMP BETWEEN HOLES 2", "#E6F0F7")],
          [("   ", OR), ("AND 3. G98 OR G99?", "#E6F0F7")],
          [("A: ", GRN), ("G98 ON HOLE 2. THE DRILL", "#E6F0F7")],
          [("   ", GRN), ("GOES UP BEFORE IT MOVES", "#E6F0F7")]], t0=0.0, dt=0.3, size=32, lh=60, w=698)
          + '<text class="m a" data-t="1.2" x="389" y="400" text-anchor="middle" style="font-size:26px">OTHER CONTROLS: CHECK THE MANUAL</text>',
      body="Initial Z, clamp-ஐயும் bolt-ஐயும் விட உயரமா என்று பாருங்கள்.", body_t=1.0),
 dict(s=22.8, e=28.2, tag="REMEMBER  /  05", title="G98 before the clamp", tsize=72, sub="G99: திறந்த பாதைக்கு மட்டும்", ssize=44,
      svg=fig("RETURN LEVEL") + chip(40, 66, 336, "G99 INTO CLAMP ✗", 0.0, RED, RED) + chip(402, 66, 336, "G98 OVER CLAMP ✓", 0.1, GRN, GRN) + """
<text class="w a" data-t="0.3" x="40" y="230" style="font-size:30px">"G98: cycle-க்கு முன் இருந்த Z.</text>
<text class="w a" data-t="0.3" x="40" y="276" style="font-size:30px"> G99: R plane.</text>
<text class="w a" data-t="0.3" x="40" y="322" style="font-size:30px"> Clamp-க்கு முன் உள்ள hole-ல் G98."</text>
<text class="mo a" data-t="0.6" x="40" y="414" style="font-size:24px">PROVE OUT IN SINGLE BLOCK</text>
<text class="m a" data-t="0.6" x="40" y="450" style="font-size:24px">HAAS MILL EXAMPLE · CHECK YOUR MANUAL</text>""",
      cta=True, cta_t=1.0, cta_text="Interview-க்காக save செய்யுங்கள்."),
])


# =====================================================================================================
# REEL 116: Thread turning infeed direction: radial vs modified flank (Sandvik Coromant; pitch 3 example).
# Target 28.2 s. CTA: SEND. Hook format: (2) countdown quiz. Options considered:
#   "P 3 thread chatter: A or B?" (countdown quiz; chosen: a number, both inserts step in from frame 1, answered at 2.6 s)
#   "Straight in? Stiff V chip" (cold-open - rejected: Reel 115 is the cold open)
#   "Radial infeed for P 3? X" (wrong vs right - rejected: Reel 114 is wrong vs right, and radial is a valid method)
# Reel 112 is the DEPTH of each pass; this reel is the DIRECTION of the infeed.
# Sources (read 2 Jan 2027 through web search extracts; pages not opened or viewed):
#   Sandvik Coromant "How to choose infeed method in thread turning operations": modified flank = first choice, longest tool life, best chip
#     control; slightly angled so the insert edge does not rub; thicker chip on one side only; less heat in the insert; larger threads and
#     vibration problems. Chip-breaking geometry: 1 degree. Radial: stiff V chip, tip hot, suitable for fine pitches, vibration risk in large
#     pitches, not for chip-breaking geometries. Incremental: recommended above pitch 5 mm.
#   Sandvik Coromant "Thread turning troubleshooting": vibration -> modified flank infeed, and also overhang and setup checks.
# Math (producer's own): 60 deg thread, half angle 30 deg; 30 - 1 = 29 deg; 0.20 x tan 29 deg = 0.111 mm axial shift per 0.20 mm depth.
# Turning: the workpiece rotates, the tool feeds.
def vcut(x, flank, lab, name, col, verdict):
    """Section of the thread groove. The insert steps in four times; thick red edges are the ones that cut."""
    k = 0.5543 if flank else 0.0          # tan 29 deg
    ax, ay, h = 175 + 120 * k, 200, 0.57735
    L = 190
    ins = f'M{ax:.1f} {ay}L{ax - L*h:.1f} {ay - L}V{ay - 330}H{ax + L*h:.1f}V{ay - L}z'
    left = f'<path d="M{ax:.1f} {ay}L{ax - 150*h:.1f} {ay - 150}" stroke="{RED}" stroke-width="12"/>'
    right = "" if flank else f'<path d="M{ax:.1f} {ay}L{ax + 150*h:.1f} {ay - 150}" stroke="{RED}" stroke-width="12"/>'
    arrow = f'<path d="M{ax + 60*k:.1f} {ay - 165}L{ax - 30*k:.1f} {ay - 55}" stroke="#fff" stroke-width="7" marker-end="url(#aw)"/>'
    g = f'<path d="{ins}" fill="{OR}" stroke="#FFD9AE" stroke-width="3"/>{left}{right}{arrow}'
    for i in range(4):
        g = f'<g class="move" data-t="{i*0.6:.1f}" data-d="0.45" data-dx="{-30*k:.2f}" data-dy="30">{g}</g>'
    return f'''<svg x="{x}" y="70" width="350" height="390" viewBox="0 0 350 390"><rect width="350" height="390" fill="#0A2236"/>
<rect x="0" y="160" width="350" height="230" fill="#4D7DA3"/>{g}
<rect x="8" y="10" width="62" height="56" rx="10" fill="#fff"/><text x="39" y="52" text-anchor="middle" style="font:800 38px Inter" fill="{PANEL}">{lab}</text></svg>
<rect x="{x}" y="70" width="350" height="390" fill="none" stroke="{LINE}" stroke-width="3"/>
<text x="{x + 175}" y="446" text-anchor="middle" style="font:800 28px Inter" fill="#fff">{name}</text>
<g class="a" data-t="2.6">{box(x, 476, 350, 84, col, 4, "#0A2236", 14)}<text x="{x + 175}" y="530" text-anchor="middle" style="font:800 30px Inter" fill="{col}">{verdict}</text></g>'''


H116 = dict(hook="P 3 thread chatter: A or B?", hsize=57, hook2="எந்த infeed முயற்சி செய்வீர்கள்?", h2size=41, s=0, e=5.0, svg=f"""
<text class="fig" x="24" y="44">THREAD TURNING · SECTION</text><text class="fig" x="754" y="44" text-anchor="end" style="fill:{RED}">RED = CUTTING EDGE</text>
{vcut(28, False, "A", "STRAIGHT IN", OR, "BOTH SIDES CUT")}
{vcut(400, True, "B", "ALONG ONE FLANK", GRN, "ONE SIDE CUTS ✓")}
<g class="until" data-end="2.6"><circle cx="389" cy="600" r="66" fill="{OR}"/><text class="count" data-t="0" data-n="3" data-step="0.86" x="389" y="630" text-anchor="middle" style="font:800 84px Inter" fill="{PANEL}">3</text></g>
<g class="a" data-t="2.6">{box(28, 580, 722, 88, GRN, 3, "#12361F", 16)}
<text x="389" y="635" text-anchor="middle" style="font:800 31px Inter" fill="{GRN}">B: MODIFIED FLANK, FIRST CHOICE ✓</text></g>
<text x="389" y="718" text-anchor="middle" style="font:700 22px Inter" fill="{LAB}">SCHEMATIC · WORKPIECE ROTATES, TOOL FEEDS</text>""")

R116 = dict(id="116", slug="Thread_Infeed_Radial_vs_Modified_Flank", scenes=[
 H116,
 dict(s=4.8, e=11.4, tag="RULE  /  02", title="One flank, easier chip", tsize=70, sub="Chip ஒரு பக்கம் மட்டும் உருவாகும்", ssize=39,
      svg=fig("INFEED METHOD", "SANDVIK COROMANT", orange=True) + code(40, 70, [
          [("A  RADIAL", OR)],
          [("   STIFF V CHIP, HOT TIP", "#E6F0F7")],
          [("B  MODIFIED FLANK", GRN)],
          [("   CHIP FORMS ON ONE SIDE", "#E6F0F7")]], t0=0.0, dt=0.3, size=34, lh=64, w=698)
          + """<text class="m a" data-t="1.3" x="40" y="398" style="font-size:24px">RADIAL SUITS FINE PITCHES</text>
<text class="m a" data-t="1.3" x="40" y="436" style="font-size:24px">LARGE PITCH + RADIAL: VIBRATION RISK</text>
<text class="m a" data-t="1.3" x="40" y="474" style="font-size:24px">ABOVE P 5: SEE INCREMENTAL INFEED</text>""",
      body="Radial-ல் இரண்டு flank-ம் ஒன்றாக வெட்டும்; chip-ஐ கட்டுப்படுத்துவது கடினம்.", body_t=0.8),
 dict(s=11.2, e=17.6, tag="EXAMPLE  /  03", title="Depth 0.20 → Z 0.11", tsize=76, sub="ஒவ்வொரு pass-லும் Z நகரும்", ssize=46,
      svg=fig("60° THREAD", "EXAMPLE", orange=True) + code(40, 70, [
          [("FLANK ANGLE  60 / 2 = 30°", "#E6F0F7")],
          [("INFEED ANGLE 30 − 1 = ", "#E6F0F7"), ("29°", OR)],
          [("Z = 0.20 × tan 29° = ", "#E6F0F7"), ("0.11 mm", GRN)],
          [("RADIAL: Z SHIFT = 0", LAB)]], t0=0.0, dt=0.4, size=32, lh=66, w=698)
          + """<text class="mo a" data-t="1.6" x="40" y="402" style="font-size:24px">1° SO THE OTHER EDGE DOES NOT RUB</text>
<text class="m a" data-t="1.6" x="40" y="440" style="font-size:24px">1° = SANDVIK, CHIP-BREAKING GEOMETRY</text>
<text class="m a" data-t="1.6" x="40" y="478" style="font-size:24px">OTHER INSERTS: FOLLOW THE MAKER</text>""",
      body="ஆழம் 0.20 mm கூடினால் tool, Z-ல் 0.11 mm நகரும்.", body_t=1.0),
 dict(s=17.4, e=23.0, tag="INTERVIEW  /  04", title="Why modified flank?", tsize=78, sub="Say it in one line", ssize=50,
      svg=fig("INTERVIEW ANSWER", "CNC TURNING", orange=True) + code(40, 70, [
          [("Q: ", OR), ("P 3 THREAD CHATTERS.", "#E6F0F7")],
          [("   ", OR), ("WHICH INFEED?", "#E6F0F7")],
          [("A: ", GRN), ("MODIFIED FLANK. ONE SIDE", "#E6F0F7")],
          [("   ", GRN), ("CUTS, LESS HEAT IN INSERT", "#E6F0F7")]], t0=0.0, dt=0.3, size=32, lh=60, w=698)
          + '<text class="m a" data-t="1.2" x="389" y="400" text-anchor="middle" style="font-size:26px">ALSO CHECK OVERHANG AND CLAMPING</text>',
      body="Infeed மட்டும் காரணம் அல்ல; overhang, clamping-ஐயும் பாருங்கள்.", body_t=1.0),
 dict(s=22.8, e=28.2, tag="REMEMBER  /  05", title="Chatter: try flank infeed", tsize=64, sub="B: ஒரு பக்கம் மட்டும் வெட்டும்", ssize=44,
      svg=fig("THREAD INFEED") + chip(40, 66, 336, "RADIAL: FINE PITCH", 0.0, OR, OR) + chip(402, 66, 336, "FLANK: FIRST CHOICE ✓", 0.1, GRN, GRN) + """
<text class="w a" data-t="0.3" x="40" y="230" style="font-size:30px">"Radial: இரண்டு பக்கமும் வெட்டும்.</text>
<text class="w a" data-t="0.3" x="40" y="276" style="font-size:30px"> Modified flank: ஒரு பக்கம் வெட்டும்,</text>
<text class="w a" data-t="0.3" x="40" y="322" style="font-size:30px"> chip-ஐ கட்டுப்படுத்துவது எளிது."</text>
<text class="m a" data-t="0.6" x="40" y="450" style="font-size:24px">TURNING · FOLLOW YOUR INSERT MAKER</text>""",
      cta=True, cta_t=1.0, cta_icon="send", cta_text="நண்பருக்கு அனுப்புங்கள்."),
])

REELS = [R115, R116]
