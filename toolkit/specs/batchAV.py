from gen import *


def box(x, y, w, h, stroke=LINE, sw=2, fill="#123A57", rx=12):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"/>'


def chip(x, y, w, lab, t, col="#fff", stroke=LINE):
    return (f'<g class="a" data-t="{t:.2f}">{box(x, y, w, 64, stroke, 3 if stroke != LINE else 2)}'
            f'<text x="{x + w/2:.0f}" y="{y + 43}" text-anchor="middle" style="font:700 24px Inter" fill="{col}">{esc(lab)}</text></g>')


# Both reels: scenes overlap by 0.2 s and crossfade (reviewer note of 28 Dec 2026).
# =====================================================================================================
# SUPERSEDED by rev 2 in batchAW.py (reviewer correction of 30 Dec 2026); do not render or publish this version.
# REEL 109: The Z in a G28 line is an intermediate point: in G90, G28 Z0 first goes to work Z0, then home (Haas mill example).
# Target 28.2 s. CTA: SAVE. Hook format: (1) cold-open demo. Options considered:
#   "G90 G28 Z0: tool dives" (cold-open; chosen: a code, the tool drops to the part from frame 1, the fix at 2.4 s)
#   "G28 Z0: up or down first?" (countdown quiz - rejected: Reel 110 is the quiz)
#   "G90 G28 Z0 = home? ✗" (wrong vs right - rejected: Reel 108 is wrong vs right)
# Reel 17 is G90 vs G91 for normal moves, Reel 36 the safe-start line; no earlier reel covers G28.
# Sources (read 30 Dec 2026 through web search extracts; pages not opened or viewed):
#   Haas mill G28 page (haascnc.com/service/codes-settings.type=gcode.machine=mill.value=G28.html): when axis locations are given on
#     the G28 line, G28 moves to those locations and then to machine zero; Haas's own example G28 G91 X0 Y0 Z0 moves directly to machine zero.
#   Modern Machine Shop, "G28 Versus G53" (mmsonline.com/articles/g28-versus-g53): in absolute mode the command rapids to program zero
#     in Z, possibly causing a crash, then to zero return; with G91 and Z0 the first step of G28 does not move.
#   Haas tip video page (haascnc.com/video/tipoftheday/rd-h0ya9izq.html): G53 instead of G28 saves time and reduces crash risk.
# Example positions: tool tip at Z50. G90 G28 Z0: Z50 -> Z0 -> home. G91 G28 Z0: Z50 -> home. G90 G28 Z100.: Z50 -> Z100 -> home.
# Schematic: where the spindle stops at the intermediate point also depends on the active tool length offset.

# Tool tip: Z50 at y 390, work Z0 at y 520, home at y 270 (not to scale).
H109 = dict(hook="G90 G28 Z0: tool dives", hsize=62, hook2="Home-க்கு முன் Z0-க்கு இறங்கும்", h2size=40, s=0, e=4.8, flash_t=0.75, svg=f"""
<text class="fig" x="24" y="44">HAAS MILL EXAMPLE</text><text class="fig" x="754" y="44" text-anchor="end" style="fill:{OR}">SIDE VIEW</text>
<path d="M30 270H400" stroke="{GRN}" stroke-width="3" stroke-dasharray="12 8"/><text x="414" y="280" style="font:700 26px Inter" fill="{GRN}">MACHINE ZERO</text>
<path d="M30 390H400" stroke="{LINE}" stroke-width="2" stroke-dasharray="6 8"/><text x="414" y="400" style="font:700 26px Inter" fill="#fff">START: Z50</text>
<rect x="60" y="520" width="310" height="66" fill="#4D7DA3" stroke="{LINE}" stroke-width="3"/><text x="215" y="563" text-anchor="middle" style="font:700 22px Inter" fill="#fff">WORKPIECE</text>
<path d="M30 520H400" stroke="{RED}" stroke-width="3"/><text x="414" y="530" style="font:700 26px Inter" fill="{RED}">WORK Z0</text>
<g class="move" data-t="1.4" data-d="1.0" data-dx="0" data-dy="-250"><g class="move" data-t="0" data-d="0.9" data-dx="0" data-dy="130">
<path d="M160 220H270V262L250 296H180L160 262z" fill="#C9D6E0" stroke="{LINE}" stroke-width="2"/>
<rect x="194" y="296" width="42" height="94" fill="{OR}"/><path d="M194 318L236 340M194 348L236 370" stroke="#8A4A08" stroke-width="5"/></g></g>
<path class="a" data-t="0" d="M340 396V508" stroke="{RED}" stroke-width="7" marker-end="url(#ar)"/>
<g class="a" data-t="0.7"><text x="414" y="462" style="font:800 32px Inter" fill="{RED}">1. DOWN ✗</text></g>
<g class="a" data-t="1.6"><text x="414" y="216" style="font:800 32px Inter" fill="{GRN}">2. THEN HOME</text></g>
<g class="a" data-t="2.4">{box(40, 610, 698, 80, GRN, 3, "#12361F", 16)}
<text x="389" y="662" text-anchor="middle" style="font:800 32px Inter" fill="{GRN}">G91 G28 Z0 = STRAIGHT HOME ✓</text></g>
<text x="389" y="728" text-anchor="middle" style="font:700 22px Inter" fill="{LAB}">SCHEMATIC, NOT TO SCALE</text>""")

R109 = dict(id="109", slug="G28_Z0_G90_vs_G91", scenes=[
 H109,
 dict(s=4.6, e=11.4, tag="RULE  /  02", title="Z = a stop on the way", tsize=70, sub="G28: அந்தப் புள்ளி, பிறகு home", ssize=44,
      svg=fig("TOOL AT Z50", "HAAS MILL EXAMPLE", orange=True) + code(40, 70, [
          [("G90 G28 Z0", RED)],
          [("  Z50 → Z0 → HOME ✗", "#E6F0F7")],
          [("G91 G28 Z0", GRN)],
          [("  Z50 → HOME ✓", "#E6F0F7")]], t0=0.0, dt=0.3, size=36, lh=66, w=698)
          + """<text class="m a" data-t="1.2" x="40" y="412" style="font-size:24px">G90: Z0 = WORK ZERO</text>
<text class="m a" data-t="1.2" x="40" y="450" style="font-size:24px">G91: Z0 = MOVE 0 mm FROM HERE</text>""",
      body="G90-ல் part, clamp மீது rapid-ல் மோதும் ஆபத்து உண்டு.", body_t=0.8),
 dict(s=11.2, e=17.2, tag="PROGRAM  /  03", title="Then back to G90", tsize=84, sub="G91 தானாக மாறாது", ssize=48,
      svg=fig("END OF TOOL", "HAAS MILL EXAMPLE", orange=True) + code(40, 70, [
          [("G00 Z50.", "#E6F0F7"), ("     (ABOVE THE PART)", LAB)],
          [("G91 G28 Z0", GRN), ("   (Z HOME)", LAB)],
          [("G90", OR), ("          (ABSOLUTE AGAIN)", LAB)]], t0=0.0, dt=0.4, size=32, lh=76, w=698)
          + """<text class="m a" data-t="1.2" x="40" y="380" style="font-size:24px">G91 IS MODAL: IT STAYS ON UNTIL G90</text>
<text class="m a" data-t="1.2" x="40" y="418" style="font-size:24px">Z50 = EXAMPLE · CHECK CLAMP HEIGHT</text>
<text class="m a" data-t="1.2" x="40" y="456" style="font-size:24px">PART OF A PROGRAM · NOT COMPLETE</text>""",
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
<text class="m a" data-t="0.6" x="40" y="450" style="font-size:24px">HAAS MILL EXAMPLE</text>""",
      cta=True, cta_t=1.0, cta_text="Interview-க்காக save செய்யுங்கள்."),
])


# =====================================================================================================
# REEL 110: Turning: the depth of cut should be at least 2/3 of the insert nose radius: 0.8 mm nose -> ap 0.53 mm or more.
# Target 28.2 s. CTA: SEND. Hook format: (2) countdown quiz. Options considered:
#   "Nose 0.8: ap 0.4 or 0.6?" (countdown quiz; chosen: numbers, both inserts cut from frame 1, answered at 2.6 s)
#   "ap 0.4, nose 0.8: vibration" (cold-open - rejected: gives the answer away and Reel 109 is the cold open)
#   "Why not a 0.8 nose for 0.4?" (interview question - Reel 107 was the interview question; kept as scene 4)
# Reel 99 is feed and nose radius vs profile depth; no earlier reel covers the smallest depth of cut for a nose radius.
# Sources (read 30 Dec 2026 through web search extracts; pages not opened or viewed):
#   Sandvik Coromant technical guide C-1020:18 (coromantstrgprod.blob.core.windows.net/files/.../technical guides/en-gb/c-1020-18.pdf):
#     depth of cut ap should be no less than 2/3 of the nose radius RE, to avoid vibration and bad chips; smaller RE if vibration is a tendency.
#   Sandvik Coromant, "How to choose correct turning insert" (sandvik.coromant.com/en-gb/knowledge/general-turning/
#     how-to-choose-correct-turning-insert): rule of thumb, nose radius equal to or smaller than the depth of cut; large radius = higher radial forces.
# Math: 2/3 x 0.4 = 0.27, x 0.8 = 0.53, x 1.2 = 0.80. Stock 0.8 mm on the diameter -> ap = 0.8 / 2 = 0.4 mm.
# Turning: the workpiece rotates, the tool feeds.

def cut(x, ap, lab, col, verdict):
    """Close-up, 160 px/mm: nose radius 0.8 mm = 128 px; the tool and a mask over the removed stock move left together."""
    r, u, cx, d = 128, 236, 236, ap * 160
    cy = u + d - r
    ins = (f'M{cx - 0.996*r:.1f} {cy - 0.087*r:.1f}L{cx - 0.996*r + 0.087*300:.1f} {cy - 0.087*r - 0.996*300:.1f}H{cx + 330}V{cy + 0.996*r - 0.087*320:.1f}'
           f'L{cx + 0.087*r:.1f} {cy + 0.996*r:.1f}A{r} {r} 0 0 1 {cx - 0.996*r:.1f} {cy - 0.087*r:.1f}z')
    return f'''<svg x="{x}" y="70" width="350" height="390" viewBox="0 0 350 390"><rect width="350" height="390" fill="#0A2236"/>
<rect x="0" y="{u}" width="350" height="154" fill="#4D7DA3"/>
<g class="move" data-t="0" data-d="4.0" data-dx="-64" data-dy="0"><rect x="{cx}" y="{u-4}" width="400" height="{d+4:.0f}" fill="#0A2236"/><path d="{ins}" fill="{OR}" stroke="#FFD9AE" stroke-width="3"/>
<text x="{cx + 4}" y="{min(cy, 190):.0f}" text-anchor="middle" style="font:800 28px Inter" fill="{PANEL}">rε 0.8</text></g>
<path d="M0 {u}H350" stroke="#fff" stroke-width="2" stroke-dasharray="8 7"/><path d="M0 {u + d:.0f}H350" stroke="#fff" stroke-width="2" stroke-dasharray="8 7"/>
<rect x="8" y="10" width="66" height="60" rx="10" fill="#fff"/><text x="41" y="54" text-anchor="middle" style="font:800 40px Inter" fill="{PANEL}">{lab}</text>
<text x="175" y="374" text-anchor="middle" style="font:800 34px Inter" fill="#fff">ap {ap} mm</text></svg>
<rect x="{x}" y="70" width="350" height="390" fill="none" stroke="{LINE}" stroke-width="3"/>
<g class="a" data-t="2.6">{box(x, 476, 350, 84, col, 4, "#0A2236", 14)}<text x="{x + 175}" y="530" text-anchor="middle" style="font:800 32px Inter" fill="{col}">{verdict}</text></g>'''


H110 = dict(hook="Nose 0.8: ap 0.4 or 0.6?", hsize=62, hook2="எந்த ap சரி? A அல்லது B", h2size=46, s=0, e=4.8, svg=f"""
<text class="fig" x="24" y="44">TURNING · CLOSE-UP</text><text class="fig" x="754" y="44" text-anchor="end" style="fill:{OR}">← TOOL FEEDS</text>
{cut(28, 0.4, "A", RED, "1/2 × rε ✗")}
{cut(400, 0.6, "B", GRN, "3/4 × rε ✓")}
<g class="until" data-end="2.6"><circle cx="389" cy="600" r="66" fill="{OR}"/><text class="count" data-t="0" data-n="3" data-step="0.86" x="389" y="630" text-anchor="middle" style="font:800 84px Inter" fill="{PANEL}">3</text></g>
<g class="a" data-t="2.6">{box(28, 580, 722, 88, GRN, 3, "#12361F", 16)}
<text x="389" y="636" text-anchor="middle" style="font:800 34px Inter" fill="{GRN}">ap ≥ 2/3 × rε = 0.53 mm ✓</text></g>
<text x="389" y="718" text-anchor="middle" style="font:700 22px Inter" fill="{LAB}">rε = NOSE RADIUS · WORKPIECE ROTATES</text>""")

R110 = dict(id="110", slug="Turning_Min_Depth_Nose_Radius", scenes=[
 H110,
 dict(s=4.6, e=11.4, tag="RULE  /  02", title="ap ≥ 2/3 × rε", tsize=92, sub="இதைவிடக் குறைய வேண்டாம்", ssize=42,
      svg=fig("SMALLEST ap", "SANDVIK COROMANT", orange=True) + code(40, 70, [
          [("rε 0.4 mm → ", "#E6F0F7"), ("ap ≥ 0.27 mm", GRN)],
          [("rε 0.8 mm → ", "#E6F0F7"), ("ap ≥ 0.53 mm", GRN)],
          [("rε 1.2 mm → ", "#E6F0F7"), ("ap ≥ 0.80 mm", GRN)]], t0=0.0, dt=0.35, size=36, lh=76, w=698)
          + """<text class="m a" data-t="1.2" x="40" y="380" style="font-size:24px">ap = DEPTH OF CUT, ONE SIDE (mm)</text>
<text class="m a" data-t="1.2" x="40" y="418" style="font-size:24px">rε = INSERT NOSE RADIUS (mm)</text>
<text class="m a" data-t="1.2" x="40" y="456" style="font-size:24px">BETTER: ap EQUAL TO rε OR MORE</text>""",
      body="Nose மட்டும் வெட்டினால் radial force கூடும், vibration வரலாம்.", body_t=0.8),
 dict(s=11.2, e=17.2, tag="EXAMPLE  /  03", title="0.8 mm left on Ø", tsize=84, sub="Finishing pass, எந்த insert?", ssize=48,
      svg=fig("FINISHING", "EXAMPLE", orange=True) + code(40, 70, [
          [("STOCK ON Ø = 0.8 mm", "#E6F0F7")],
          [("ap = 0.8 / 2 = ", "#E6F0F7"), ("0.4 mm", OR)],
          [("rε 0.8: NEEDS 0.53 ", "#E6F0F7"), ("✗", RED)],
          [("rε 0.4: NEEDS 0.27 ", "#E6F0F7"), ("✓", GRN)]], t0=0.0, dt=0.4, size=34, lh=66, w=698)
          + """<text class="m a" data-t="1.6" x="40" y="412" style="font-size:24px">OR LEAVE MORE STOCK FOR rε 0.8</text>
<text class="m a" data-t="1.6" x="40" y="450" style="font-size:24px">SMALLER rε: CHECK FEED FOR FINISH</text>""",
      body="Ø-ல் 0.8 mm என்றால் ஒரு பக்கம் ap 0.4 mm மட்டுமே.", body_t=1.0),
 dict(s=17.0, e=23.0, tag="INTERVIEW  /  04", title="ap 0.4, nose 0.8?", tsize=84, sub="Say it in one line", ssize=50,
      svg=fig("INTERVIEW ANSWER", "CNC TURNING", orange=True) + code(40, 70, [
          [("Q: ", OR), ("ap 0.4 WITH A 0.8 NOSE.", "#E6F0F7")],
          [("   ", OR), ("OK FOR FINISHING?", "#E6F0F7")],
          [("A: ", GRN), ("NO. MINIMUM IS 2/3 × 0.8 =", "#E6F0F7")],
          [("   ", GRN), ("0.53. USE A 0.4 NOSE", "#E6F0F7")]], t0=0.0, dt=0.3, size=32, lh=60, w=698)
          + '<text class="m a" data-t="1.2" x="389" y="400" text-anchor="middle" style="font-size:26px">INSERT MAKER DATA DECIDES</text>',
      body="Interview-ல்: \"முதலில் ap-ஐ rε-உடன் ஒப்பிடுவேன்.\"", body_t=1.0),
 dict(s=22.8, e=28.2, tag="REMEMBER  /  05", title="Nose 0.8 → ap ≥ 0.53", tsize=68, sub="0.4 ✗ · 0.6 ✓", ssize=50,
      svg=fig("ap AND NOSE RADIUS") + chip(40, 66, 214, "ap 0.4 ✗", 0.0, RED, RED) + chip(282, 66, 214, "ap 0.6 ✓", 0.1, GRN, GRN)
          + chip(524, 66, 214, "MIN 2/3 × rε", 0.2) + """
<text class="w a" data-t="0.3" x="40" y="230" style="font-size:30px">"ap, nose radius-ன் 2/3-க்குக்</text>
<text class="w a" data-t="0.3" x="40" y="276" style="font-size:30px"> குறையக் கூடாது. ap சிறியதா?</text>
<text class="w a" data-t="0.3" x="40" y="322" style="font-size:30px"> சிறிய nose radius எடு."</text>
<text class="m a" data-t="0.6" x="40" y="450" style="font-size:24px">TURNING · FOLLOW YOUR INSERT MAKER</text>""",
      cta=True, cta_t=1.0, cta_icon="send", cta_text="நண்பருக்கு அனுப்புங்கள்."),
])

REELS = [R109, R110]
