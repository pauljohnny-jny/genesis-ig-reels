from gen import *


def box(x, y, w, h, stroke=LINE, sw=2, fill="#123A57", rx=12):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"/>'


def chip(x, y, w, lab, t, col="#fff", stroke=LINE):
    return (f'<g class="a" data-t="{t:.2f}">{box(x, y, w, 64, stroke, 3 if stroke != LINE else 2)}'
            f'<text x="{x + w/2:.0f}" y="{y + 43}" text-anchor="middle" style="font:700 24px Inter" fill="{col}">{esc(lab)}</text></g>')


def cutter(cx, cy, r, col=OR, teeth=8):
    """Face mill seen from above; spins clockwise (M03 seen from above)."""
    t = "".join(f'<path d="M{cx} {cy - r}l-8 15h16z" fill="{col}" transform="rotate({k*360/teeth:.1f} {cx} {cy})"/>' for k in range(teeth))
    return (f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{col}" fill-opacity="0.18" stroke="{col}" stroke-width="3"/>'
            f'<g class="spin" data-cx="{cx}" data-cy="{cy}" data-r="1">{t}'
            f'<path d="M{cx} {cy - r + 20}V{cy + r - 20}M{cx - r + 20} {cy}H{cx + r - 20}" stroke="{col}" stroke-opacity="0.5" stroke-width="2"/></g>'
            f'<circle cx="{cx}" cy="{cy}" r="6" fill="{col}"/>')


def work(x, y, w, h):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="#4D7DA3" fill-opacity="0.55" stroke="{LINE}" stroke-width="3"/>'


# =====================================================================================================
# REEL 93: Face mill entry – going straight in gives a thick chip at exit until the cutter is fully engaged; reduce the
# feed on entry until it is fully engaged, or roll into the cut on an arc.
# Target 28.2 s. CTA: SAVE. Hook format: (1) cold-open demo. Options considered:
#   "Full feed into the edge?" (cold-open; chosen: the cutter drives straight into the work edge at frame 1, red THICK
#       CHIP AT EXIT at 0.9 s, both entry methods at 2.2 s; repeated in scene 2 and echoed in scene 5)
#   "Straight in ✗ / roll in ✓" (wrong vs right – rejected: Reel 92, the slot before, uses it; and a straight entry is
#       allowed by the source when the feed is reduced)
#   "How does a face mill enter?" (interview question – rejected: Reel 91 used it on 23 Dec; kept as scene 4)
# Source (read 22 Dec 2026 through the Composio workbench, text layer with label positions; the figure itself was not
#   viewed as an image): Sandvik Coromant Application guide "Heat resistant super alloys" C-2920:034 ENG/03
#   (cdn.sandvik.coromant.com/files/sitecollectiondocuments/downloads/global/technical%20guides/en-gb/c-2920-034.pdf,
#   24477583 bytes, SHA-256 1b9aaf1727b530690cf142b9c8d71e3e8628f8290d83cf7df00f66c7a4b8ed0d), "Milling with indexable inserts":
#     printed p.66: "always avoid a thick chip on exit"; "The milling cutter should always be positioned off-centre
#       producing the thinnest chip on exit."
#     printed p.67: "3) Entry into the workpiece should be programmed carefully until the cutter is in full cut by one of
#       the following methods:" figure labels "Roll on entry", "Reduced feed on entry", "Thick chip on exit of cut until
#       cutter is fully engaged"; "select tool path to keep the milling cutter in full contact rather than perform several
#       parallel passes. When changing direction, include a radial tool path to keep cutter moving, avoiding dwell and
#       chatter tendencies."
#   The page gives no feed percentage, so none is claimed. The figure's programmed-radius formula is not used.
#   Reel 58 (cutter off-centre, Dc vs ae) is the steady-cut position; this one is only the entry.
# Geometry (top view, M03 clockwise, feed to the right, down milling): chip thickness ~ fz × |cos| of the tooth angle from
#   the feed direction. Straight in, a partly engaged cutter leaves the work edge near the feed axis → thick exit. On a
#   clockwise arc ending in the feed direction, teeth leave the work where the chip is near zero.
H93 = dict(hook="Full feed into the edge?", hsize=62, hook2="Face mill entry – என்ன ஆகும்?", h2size=44, s=0, e=4.2, flash_t=0.9, svg=f'''
<text class="fig" x="24" y="44">FACE MILL ENTRY · TOP VIEW · M03</text><text class="fig" x="754" y="44" text-anchor="end" style="fill:{OR}">SCHEMATIC</text>
{work(330, 130, 440, 280)}
<g class="move" data-t="0" data-d="1.0" data-dx="130">{cutter(60, 235, 180)}</g>
<g class="a shake" data-t="0.9"><path d="M330 348l34 -20l10 26l-34 14z" fill="{RED}" stroke="#fff" stroke-width="2"/>
<rect x="410" y="196" width="328" height="116" rx="16" fill="#3A1A1A" stroke="{RED}" stroke-width="3"/>
<text x="574" y="246" text-anchor="middle" style="font:800 30px Inter" fill="{RED}">THICK CHIP AT EXIT</text>
<text x="574" y="288" text-anchor="middle" style="font:700 22px Inter" fill="#E6F0F7">UNTIL FULLY ENGAGED</text></g>
<g class="a" data-t="2.2"><rect x="40" y="450" width="698" height="96" rx="16" fill="#12361F" stroke="{GRN}" stroke-width="3"/>
<text x="389" y="510" text-anchor="middle" style="font:800 34px Inter" fill="{GRN}">1 · ROLL ON ENTRY ✓</text></g>
<g class="a" data-t="2.5"><rect x="40" y="566" width="698" height="96" rx="16" fill="#12361F" stroke="{GRN}" stroke-width="3"/>
<text x="389" y="626" text-anchor="middle" style="font:800 34px Inter" fill="{GRN}">2 · OR REDUCE THE FEED ✓</text></g>
<text class="a" data-t="2.8" x="389" y="716" text-anchor="middle" style="font:700 24px Inter" fill="{LAB}">SANDVIK COROMANT C-2920:034 p.67</text>''')

R93 = dict(id="93", slug="Face_Mill_Entry_Roll_In", scenes=[
 H93,
 dict(s=4.2, e=11.2, tag="TWO WAYS  /  02", title="Enter carefully", tsize=80, sub="Until the cutter is in full cut", ssize=44,
      svg=fig("TOP VIEW · M03 · DOWN MILLING", "SANDVIK p.67", orange=True) + f'''
<text class="a" data-t="0.1" x="195" y="84" text-anchor="middle" style="font:800 26px Inter" fill="{GRN}">REDUCED FEED</text>
<text class="a" data-t="0.1" x="585" y="84" text-anchor="middle" style="font:800 26px Inter" fill="{GRN}">ROLL ON ENTRY</text>
<path d="M389 70V440" stroke="#2E5878" stroke-width="2"/>
{work(190, 130, 170, 132)}
<g class="move" data-t="0.2" data-d="6" data-dx="130">{cutter(100, 179, 85)}</g>
{work(610, 130, 148, 132)}
<path d="M477 272A93 93 0 0 1 570 179" fill="none" stroke="#fff" stroke-width="3" stroke-dasharray="10 8"/>
<g class="move" data-t="2.6" data-d="3" data-dx="60"><g class="rock" data-per="10.4" data-amp="90" data-off="-90" data-stop="2.6" data-cx="570" data-cy="272">{cutter(570, 179, 85)}</g></g>
<g class="a" data-t="0.8"><text x="195" y="400" text-anchor="middle" style="font:700 24px Inter" fill="#E6F0F7">SLOWER UNTIL</text>
<text x="195" y="432" text-anchor="middle" style="font:700 24px Inter" fill="#E6F0F7">FULLY ENGAGED</text></g>
<g class="a" data-t="1.2"><text x="585" y="400" text-anchor="middle" style="font:700 24px Inter" fill="#E6F0F7">ARC PATH INTO</text>
<text x="585" y="432" text-anchor="middle" style="font:700 24px Inter" fill="#E6F0F7">THE CUT</text></g>
<text class="m a" data-t="1.6" x="389" y="490" text-anchor="middle" style="font-size:22px">SCHEMATIC · NO FEED % GIVEN ON THIS PAGE</text>''',
      body="முழுவதும் engage ஆகும் வரை feed குறையுங்கள், அல்லது arc path-ல் நுழையுங்கள்.", body_t=1.8),
 dict(s=11.2, e=17.0, tag="CHECK  /  03", title="In the tool path", tsize=78, sub="Sandvik C-2920:034 p.66–67", ssize=44,
      svg=fig("FACE MILLING PATH", "CHECKS", orange=True) + f'''
{checkrow(100, 1, "Cutter off-centre", "Exit-ல் மிக மெல்லிய chip (Reel 58)", 0.2)}
{checkrow(230, 2, "Stay in contact", "Entry / exit எண்ணிக்கை குறைவாக", 0.7)}
{checkrow(360, 3, "Arc when changing direction", "Dwell, chatter தவிர்க்க", 1.2)}''',
      body="Cutter-ஐ work-உடன் தொடர்ந்து contact-ல் வையுங்கள்.", body_t=2.0),
 dict(s=17.0, e=22.8, tag="INTERVIEW  /  04", title="Face mill entry?", tsize=78, sub="Say it in one line", ssize=50,
      svg=fig("INTERVIEW ANSWER", "SANDVIK p.67", orange=True) + code(40, 70, [
          [("Q: ", OR), ("HOW SHOULD A FACE MILL", "#E6F0F7")],
          [("   ", OR), ("ENTER THE WORK?", "#E6F0F7")],
          [("A: ", GRN), ("ROLL IN, OR REDUCE FEED", "#E6F0F7")],
          [("   ", GRN), ("UNTIL FULLY ENGAGED", "#E6F0F7")]], t0=0.2, dt=0.5, size=28, lh=60, w=698)
          + '<text class="m a" data-t="2.4" x="389" y="400" text-anchor="middle" style="font-size:26px">WHY: AVOID A THICK EXIT CHIP</text>',
      body="Interview-ல்: \"Thick exit chip தவிர்க்க roll in செய்வேன்.\"", body_t=2.4),
 dict(s=22.8, e=28.2, tag="REMEMBER  /  05", title="Not at full feed", tsize=78, sub="Roll in, or reduce the feed", ssize=46,
      svg=fig("FACE MILL ENTRY") + chip(40, 66, 214, "ROLL IN ✓", 0.1, GRN, GRN) + chip(282, 66, 214, "LESS FEED ✓", 0.2, GRN, GRN)
          + chip(524, 66, 214, "THICK EXIT ✗", 0.3, RED, RED) + '''
<text class="w a" data-t="0.6" x="40" y="230" style="font-size:30px">"Edge-க்குள் நேராக full feed-ல்</text>
<text class="w a" data-t="0.6" x="40" y="276" style="font-size:30px"> போகாமல், roll in செய்யுங்கள்</text>
<text class="w a" data-t="0.6" x="40" y="322" style="font-size:30px"> அல்லது feed குறையுங்கள்."</text>
<text class="m a" data-t="1.0" x="40" y="450" style="font-size:26px">SANDVIK C-2920:034 p.67 · SCHEMATIC</text>''',
      cta=True, cta_t=1.6),
])


# =====================================================================================================
# REEL 94: Cleaning micrometer measuring faces – clamp a sheet of lint-free paper between anvil and spindle as if measuring
# its thickness, and slowly draw it away.
# Target 28.2 s. CTA: SEND. Hook format: (2) countdown quiz. Options considered:
#   "Dusty faces: A or B?" (countdown quiz; chosen: the spindle closes on the paper at frame 1, 3-2-1, answer B at 2.6 s;
#       repeated in scene 2 and echoed in scene 5)
#   "Paper in the micrometer – why?" (interview question – rejected: Reel 91 used it on 23 Dec; kept as scene 4)
#   "Dirt on the anvil: zero shifts" (cold-open – rejected: Reel 93 is a cold open, and close to Reel 90)
#   Reel 65 lists lint-free paper as one check line inside the ratchet topic; this reel is the cleaning step itself.
# Source (verified 22 Dec 2026; PDF 3490721 bytes, SHA-256 f1c5acf6fd2aa33f76423fc23b812ae7469df8f3427524ed7354fcf9034e0ced):
#   Mitutoyo E12024 "Check Points for Measuring Instruments", printed p.2 Before Use 3 and p.3 Before Use 2: "Clamp a sheet
#     of lint-free paper between the anvil and spindle, as if measuring its thickness, and slowly draw it away to remove dust
#     or dirt adhering to the measuring faces."
#   p.3 Before Use 1 thimble moves smoothly over its range; Before Use 3 "Slowly bring the measuring faces into contact and:
#     Rotate the ratchet stop (1.5 to 2 turns) ... 3 to 5 times for a zero-point check*" "* Only for 0-25mm range micrometers."
#   printed p.1: "Measuring face cleaning paper – Cleaning paper for micrometer measuring faces (1,000 pieces) Order No.04AZB581".
#   The source does not mention blowing, so option A is only "not this step", not called harmful.
def mic(paper_t, draw_d, close=True):
    """Schematic outside micrometer: anvil left, spindle right (moves in 50 px at t = 0), paper between the faces."""
    mv = 'class="move" data-t="0" data-d="0.9" data-dx="-50"' if close else ''
    sx = 0 if close else -50
    return f'''<path d="M196 190H250V330C250 400 470 400 470 330V190H524V340C524 470 196 470 196 340Z" fill="#5F7E96" stroke="{LINE}" stroke-width="3"/>
<rect x="250" y="200" width="70" height="44" fill="#E6F0F7" stroke="{LINE}" stroke-width="2"/>
<g class="move" data-t="{paper_t}" data-d="{draw_d}" data-dx="0" data-dy="-70"><rect x="321" y="140" width="8" height="190" fill="#fff" stroke="{OR}" stroke-width="2"/></g>
<g {mv}><g transform="translate({sx} 0)"><rect x="380" y="200" width="150" height="44" fill="#E6F0F7" stroke="{LINE}" stroke-width="2"/>
<rect x="530" y="184" width="70" height="76" rx="6" fill="#B9C7D3" stroke="{LINE}" stroke-width="2"/><rect x="600" y="172" width="110" height="100" rx="8" fill="#8FA6B8" stroke="{LINE}" stroke-width="2"/></g></g>
<text x="285" y="190" text-anchor="middle" style="font:700 18px Inter" fill="{LAB}">ANVIL</text><text x="430" y="190" text-anchor="middle" style="font:700 18px Inter" fill="{LAB}">SPINDLE</text>
<text x="352" y="322" style="font:700 20px Inter" fill="{OR}">PAPER</text>
<text x="389" y="474" text-anchor="middle" style="font:700 20px Inter" fill="{OR}">PAPER THICKNESS: EXAGGERATED FOR VISIBILITY</text>'''


H94 = dict(hook="Dusty faces: A or B?", hsize=70, hook2="Micrometer faces சுத்தம் எப்படி?", h2size=42, s=0, e=4.2, svg=f'''
<text class="fig" x="24" y="44">MICROMETER · MEASURING FACES</text><text class="fig" x="754" y="44" text-anchor="end" style="fill:{OR}">SCHEMATIC</text>
{mic(0.9, 3.2)}
<text class="count" data-t="0.2" data-n="3" data-step="0.8" x="100" y="300" text-anchor="middle" style="font:800 130px Inter" fill="{OR}">3</text>
<rect x="40" y="490" width="698" height="84" rx="16" fill="#123A57" stroke="{LINE}" stroke-width="2"/>
<text x="70" y="544" style="font:800 32px Inter" fill="#fff">A · JUST BLOW ON THEM</text>
<rect x="40" y="594" width="698" height="84" rx="16" fill="#123A57" stroke="{LINE}" stroke-width="2"/>
<text x="70" y="648" style="font:800 32px Inter" fill="#fff">B · CLAMP PAPER, DRAW IT OUT</text>
<g class="a" data-t="2.6"><rect x="40" y="594" width="698" height="84" rx="16" fill="#12361F" stroke="{GRN}" stroke-width="4"/>
<text x="70" y="648" style="font:800 32px Inter" fill="{GRN}">B · CLAMP PAPER, DRAW IT OUT ✓</text>
<text x="389" y="724" text-anchor="middle" style="font:700 24px Inter" fill="{LAB}">MITUTOYO E12024 p.2–3</text></g>''')

R94 = dict(id="94", slug="Micrometer_Faces_Lint_Free_Paper", scenes=[
 H94,
 dict(s=4.2, e=11.2, tag="ANSWER  /  02", title="B: paper method", tsize=78, sub="Lint-free paper", ssize=50,
      svg=fig("BEFORE USE", "MITUTOYO E12024 p.2–3", orange=True) + code(40, 70, [
          [("1 ", OR), ("LINT-FREE PAPER ", GRN), ("BETWEEN", "#E6F0F7")],
          [("  ANVIL AND SPINDLE", "#E6F0F7")],
          [("2 ", OR), ("CLAMP, AS IF MEASURING IT", "#E6F0F7")],
          [("3 ", OR), ("SLOWLY ", GRN), ("DRAW IT AWAY", "#E6F0F7")]], t0=0.2, dt=0.6, size=28, lh=62, w=698)
          + '<text class="m a" data-t="2.8" x="389" y="400" text-anchor="middle" style="font-size:26px">REMOVES DUST AND DIRT FROM THE FACES</text>',
      body="Paper-ஐ அளப்பது போல clamp செய்து, மெதுவாக வெளியே இழுங்கள்.", body_t=2.4),
 dict(s=11.2, e=17.0, tag="CHECK  /  03", title="Before measuring", tsize=76, sub="Mitutoyo E12024 p.3", ssize=48,
      svg=fig("BEFORE USE", "CHECKS", orange=True) + f'''
{checkrow(100, 1, "Thimble moves smoothly", "முழு range-லும் jamming இல்லாமல்", 0.2)}
{checkrow(230, 2, "Faces cleaned with paper", "Dust, dirt நீக்க", 0.7)}
{checkrow(360, 3, "Then the zero check", "Faces-ஐத் தொடும் check: 0–25 mm மட்டும்", 1.2)}''',
      body="சுத்தம் செய்த பிறகே zero-வைச் சரிபாருங்கள்.", body_t=2.0),
 dict(s=17.0, e=22.8, tag="INTERVIEW  /  04", title="Why the paper?", tsize=80, sub="Say it in one line", ssize=50,
      svg=fig("INTERVIEW ANSWER", "MITUTOYO E12024 p.3", orange=True) + code(40, 70, [
          [("Q: ", OR), ("WHY CLAMP PAPER IN A", "#E6F0F7")],
          [("   ", OR), ("MICROMETER?", "#E6F0F7")],
          [("A: ", GRN), ("TO REMOVE DUST AND DIRT", "#E6F0F7")],
          [("   ", GRN), ("FROM THE MEASURING FACES", "#E6F0F7")]], t0=0.2, dt=0.5, size=28, lh=60, w=698)
          + '<text class="m a" data-t="2.4" x="389" y="400" text-anchor="middle" style="font-size:26px">RATCHET ZERO CHECK: REEL 65</text>',
      body="Interview-ல்: \"Zero check-க்கு முன் faces-ஐ paper-ஆல் சுத்தம்.\"", body_t=2.4),
 dict(s=22.8, e=28.2, tag="REMEMBER  /  05", title="B: clamp and draw", tsize=74, sub="Clean faces, then zero", ssize=50,
      svg=fig("MICROMETER FACES") + chip(40, 66, 214, "PAPER", 0.1, OR, OR) + chip(282, 66, 214, "CLAMP", 0.2, GRN, GRN)
          + chip(524, 66, 214, "DRAW SLOWLY", 0.3, GRN, GRN) + '''
<text class="w a" data-t="0.6" x="40" y="230" style="font-size:30px">"Lint-free paper-ஐ clamp செய்து,</text>
<text class="w a" data-t="0.6" x="40" y="276" style="font-size:30px"> மெதுவாக இழுத்து, பிறகு</text>
<text class="w a" data-t="0.6" x="40" y="322" style="font-size:30px"> zero-வைச் சரிபாருங்கள்."</text>
<text class="m a" data-t="1.0" x="40" y="450" style="font-size:26px">MITUTOYO E12024 p.2–3 · SCHEMATIC</text>''',
      cta=True, cta_t=1.6, cta_icon="send", cta_text="நண்பருக்கு அனுப்புங்கள்."),
])

REELS = [R93, R94]
