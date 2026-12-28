from gen import *


def box(x, y, w, h, stroke=LINE, sw=2, fill="#123A57", rx=12):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"/>'


def chip(x, y, w, lab, t, col="#fff", stroke=LINE):
    return (f'<g class="a" data-t="{t:.2f}">{box(x, y, w, 64, stroke, 3 if stroke != LINE else 2)}'
            f'<text x="{x + w/2:.0f}" y="{y + 43}" text-anchor="middle" style="font:700 24px Inter" fill="{col}">{esc(lab)}</text></g>')


# =====================================================================================================
# REEL 105: Boring bar overhang limit depends on the bar material: solid steel 4 x D, solid carbide 6 x D (turning).
# Target 28.2 s. CTA: SAVE. Hook format: (1) cold-open demo. Options considered:
#   "Steel bar, 120 mm out: chatter" (cold-open; chosen: a number, the bar vibrates from frame 1, answer at 2.2 s)
#   "Ø20 steel bar: 80 or 120 mm?" (countdown quiz - rejected: Reel 106 is the quiz)
#   "Same Ø20 bar: 6 × D? ✗" (wrong vs right - rejected: Reel 104 is wrong vs right)
# Reel 25 is end mill stick-out in general, Reel 97 is end mill deflection; no earlier reel covers boring bars.
# Sources (read 28 Dec 2026 through web search extracts of the maker's own pages; pages not opened or viewed):
#   Sandvik Coromant, Silent Tools for turning / how to use (sandvik.coromant.com/en-us/tools/turning-tools/internal-turning-tools/
#     silent-tools-turning/how-to-use-silent-tools-turning): max overhang, turning: steel bar 4 x DMM, carbide bar 6 x DMM;
#     grooving and threading: steel 3 x DMM.
#   Sandvik Coromant, "Turning tool set-up" (sandvik.coromant.com/en-gb/knowledge/general-turning/tool-set-up): recommended clamping
#     length 4 x bar diameter; minimize the overhang and select the largest possible tool size.
#   Damped bars reach further, but Sandvik pages differ (steel damped 7 or 10 x D), so no damped figure is claimed.
# Math: D = 20: 4 x 20 = 80 mm; 6 x 20 = 120 mm; clamping 4 x 20 = 80 mm.
# Turning: the workpiece rotates, the tool feeds.

# 3.4 px/mm: O20 bar = 68 px, 120 mm overhang = 408 px (x 212-620), 80 mm = 272 px (x 348-620). Vibration exaggerated, labelled.
H105 = dict(hook="Steel bar, 120 mm out: chatter", hsize=50, hook2="Ø20 steel bar-க்கு இது அதிகம்", h2size=42, s=0, e=4.6, svg=f"""
<text class="fig" x="24" y="44">BORING · Ø20 STEEL BAR</text><text class="fig" x="754" y="44" text-anchor="end" style="fill:{OR}">SECTION</text>
<rect x="30" y="100" width="70" height="336" rx="8" fill="#274D6B" stroke="{LINE}" stroke-width="3"/>
<rect x="100" y="130" width="330" height="72" fill="#4D7DA3" stroke="{LINE}" stroke-width="3"/>
<rect x="100" y="338" width="330" height="68" fill="#4D7DA3" stroke="{LINE}" stroke-width="3"/>
<path d="M100 330H212V338H100z" fill="#4D7DA3"/>
<text x="116" y="176" style="font:700 22px Inter" fill="#fff">WORKPIECE ROTATES</text>
<path d="M216 339q6 -8 12 0t12 0t12 0t12 0t12 0t12 0t12 0t12 0t12 0t12 0t12 0t12 0t12 0t12 0t12 0t12 0t12 0" fill="none" stroke="{RED}" stroke-width="6"/>
<g class="rock" data-per="0.17" data-amp="0.7" data-stop="2.21" data-cx="620" data-cy="290">
<path d="M250 256H640V324H250L226 312V268z" fill="#C9D6E0" stroke="{LINE}" stroke-width="2"/><path d="M212 338L220 306H256L248 330z" fill="{OR}"/></g>
<rect x="620" y="200" width="128" height="180" rx="8" fill="#274D6B" stroke="{LINE}" stroke-width="3"/>
<text x="684" y="298" text-anchor="middle" style="font:700 22px Inter" fill="#fff">HOLDER</text>
<text x="452" y="176" style="font:700 22px Inter" fill="{OR}">← TOOL FEEDS</text>
<path d="M212 344V462M620 384V526" stroke="#fff" stroke-width="2" stroke-dasharray="6 6"/>
<path d="M212 452H620" stroke="{RED}" stroke-width="4" marker-start="url(#ar)" marker-end="url(#ar)"/>
<rect x="286" y="432" width="260" height="42" fill="{PANEL}"/><text x="416" y="464" text-anchor="middle" style="font:800 27px Inter" fill="{RED}">120 mm = 6 × D ✗</text>
<g class="a" data-t="2.2"><path d="M348 516H620M348 502V530M620 502V530" stroke="{GRN}" stroke-width="5"/>
<text x="330" y="527" text-anchor="end" style="font:800 30px Inter" fill="{GRN}">80 mm = 4 × D ✓</text>
{box(40, 580, 698, 92, GRN, 3, "#12361F", 16)}
<text x="389" y="638" text-anchor="middle" style="font:800 32px Inter" fill="{GRN}">SOLID STEEL BAR: MAX 4 × D ✓</text></g>
<text x="389" y="716" text-anchor="middle" style="font:700 22px Inter" fill="{LAB}">VIBRATION EXAGGERATED FOR VISIBILITY</text>""")

R105 = dict(id="105", slug="Boring_Bar_Overhang_4xD_6xD", scenes=[
 H105,
 dict(s=4.6, e=11.4, tag="LIMIT  /  02", title="Bar material decides", tsize=76, sub="Maximum overhang, turning", ssize=48,
      svg=fig("BORING BAR Ø20", "SANDVIK COROMANT", orange=True) + code(40, 70, [
          [("SOLID STEEL:   ", "#E6F0F7"), ("4 × D", GRN)],
          [("  4 × 20 = ", "#E6F0F7"), ("80 mm", GRN)],
          [("SOLID CARBIDE: ", "#E6F0F7"), ("6 × D", GRN)],
          [("  6 × 20 = ", "#E6F0F7"), ("120 mm", GRN)]], t0=0.1, dt=0.5, size=34, lh=66, w=698)
          + """<text class="m a" data-t="1.8" x="40" y="412" style="font-size:24px">D = BAR Ø (DMM), mm</text>
<text class="m a" data-t="1.8" x="40" y="450" style="font-size:24px">GROOVING, THREADING: STEEL 3 × D</text>""",
      body="இதற்கு மேல் நீளம் வேண்டுமா? Damped bar, maker data பாருங்கள்.", body_t=1.4),
 dict(s=11.4, e=17.0, tag="CHECK  /  03", title="Before you bore", tsize=84, sub="Three quick checks", ssize=50,
      svg=fig("BORING BAR", "CHECKS", orange=True) + f"""
{checkrow(100, 1, "Shortest overhang", "தேவையான அளவு மட்டும் வெளியே", 0.1)}
{checkrow(230, 2, "Largest bar that fits", "Chip வெளியேற இடம் இருக்கட்டும்", 0.5)}
{checkrow(360, 3, "Clamp length 4 × D", "Ø20 bar: holder உள்ளே 80 mm", 0.9)}""",
      body="Overhang என்பது holder-க்கு வெளியே உள்ள நீளம்.", body_t=1.4),
 dict(s=17.0, e=22.8, tag="INTERVIEW  /  04", title="100 mm overhang?", tsize=84, sub="Say it in one line", ssize=50,
      svg=fig("INTERVIEW ANSWER", "Ø20 BAR", orange=True) + code(40, 70, [
          [("Q: ", OR), ("Ø20 BAR, 100 mm OVERHANG.", "#E6F0F7")],
          [("   ", OR), ("STEEL OR CARBIDE?", "#E6F0F7")],
          [("A: ", GRN), ("CARBIDE. 100 / 20 = 5 × D,", "#E6F0F7")],
          [("   ", GRN), ("STEEL STOPS AT 4 × D", "#E6F0F7")]], t0=0.1, dt=0.4, size=32, lh=60, w=698)
          + '<text class="m a" data-t="1.8" x="389" y="400" text-anchor="middle" style="font-size:26px">OVERHANG ÷ BAR Ø = × D</text>',
      body="Interview-ல்: \"முதலில் overhang ÷ D கணக்கிடுவேன்.\"", body_t=1.8),
 dict(s=22.8, e=28.2, tag="REMEMBER  /  05", title="Steel 4 × D, carbide 6 × D", tsize=58, sub="Ø20 bar: 80 mm, 120 mm", ssize=50,
      svg=fig("BORING BAR OVERHANG") + chip(40, 66, 214, "STEEL 120 ✗", 0.1, RED, RED) + chip(282, 66, 214, "STEEL 80 ✓", 0.2, GRN, GRN)
          + chip(524, 66, 214, "CARBIDE 120 ✓", 0.3, GRN, GRN) + """
<text class="w a" data-t="0.4" x="40" y="230" style="font-size:30px">"Overhang ÷ bar Ø கணக்கிடு.</text>
<text class="w a" data-t="0.4" x="40" y="276" style="font-size:30px"> 4-க்கு மேல் போனால் steel bar</text>
<text class="w a" data-t="0.4" x="40" y="322" style="font-size:30px"> வேண்டாம், chatter வரலாம்."</text>
<text class="m a" data-t="0.8" x="40" y="450" style="font-size:24px">TURNING · FOLLOW YOUR BAR MAKER</text>""",
      cta=True, cta_t=1.4, cta_text="Interview-க்காக save செய்யுங்கள்."),
])


# =====================================================================================================
# REEL 106: Radial chip thinning: O20 cutter, ae 2 mm (10%): for a 0.1 mm chip, fz = 0.17, not 0.10.
# Target 28.2 s. CTA: SEND. Hook format: (2) countdown quiz. Options considered:
#   "ae 2 mm: fz 0.10 or 0.17?" (countdown quiz; chosen: numbers, the cutter cuts from frame 1, answered at 2.6 s)
#   "fz 0.10, chip only 0.06" (cold-open - rejected: gives the answer away and Reel 105 is the cold open)
#   "Why raise fz at small ae?" (interview question - Reel 103 was the interview question; kept as scene 4)
# Reel 66 is the entering-angle (45 deg face mill) factor and says the small-ae effect is not included; this reel is that effect.
# Source (read 28 Dec 2026 through web search extracts of the maker's own page; page not opened or viewed):
#   Sandvik Coromant, "Entering angle and chip thickness in milling" (sandvik.coromant.com/en-us/knowledge/milling/
#     entering-angle-and-chip-thickness), peripheral milling: when ae/DC is smaller than 50%, the maximum chip thickness is reduced
#     relative to fz; feed can be increased by the modification value: 50-100% 1.0, 25% 1.16, 20% 1.25, 15% 1.4, 10% 1.66, 5% 2.3.
#     Example: DC 20 mm, ae 2 mm, ae/DC 10%, hex 0.1 mm -> fz 0.17 mm/tooth.
#   Cross-check: Dapra radial chip thinning, about 1.70 at 10%. Geometry: 1 / (2 x sqrt(0.1 x 0.9)) = 1.667.
# Math: 0.1 x 1.66 = 0.166 -> 0.17. With fz 0.10: hex = 0.10 / 1.66 = 0.06 mm.
# Milling: the cutter rotates, relative feed between cutter and workpiece. Drawn as down (climb) milling, clockwise cutter.

# Top view, to scale 9 px/mm: O20 = 180 px (r 90), ae 2 = 18 px. Uncut edge y = 250, cut edge y = 268, cutter centre y = 178.
TEETH = "".join(f'<path d="M150 {178-90}L132 {178-74}L150 {178-58}z" transform="rotate({a} 150 178)" fill="{OR}"/>' for a in (0, 90, 180, 270))
H106 = dict(hook="ae 2 mm: fz 0.10 or 0.17?", hsize=60, hook2="0.1 mm chip-க்கு: A-யா B-யா?", h2size=42, s=0, e=4.4, svg=f"""
<text class="fig" x="24" y="44">Ø20 CUTTER · ae 2 mm</text><text class="fig" x="754" y="44" text-anchor="end" style="fill:{OR}">TOP VIEW</text>
<rect x="20" y="250" width="738" height="216" fill="#4D7DA3"/><path d="M20 250H758" stroke="{LINE}" stroke-width="2"/>
<rect x="18" y="246" width="132" height="22" fill="{PANEL}"/><rect class="grow" data-t="0" data-d="2.4" data-w="330" x="149" y="246" width="0" height="22" fill="{PANEL}"/>
<path d="M20 250H480" stroke="{LAB}" stroke-width="2" stroke-dasharray="8 7"/>
<g class="move" data-t="0" data-d="2.4" data-dx="330" data-dy="0"><g class="spin" data-r="1.5" data-cx="150" data-cy="178">
<circle cx="150" cy="178" r="82" fill="#E6F0F7"/>{TEETH}<circle cx="150" cy="178" r="26" fill="#8FA9BD"/></g>
<circle cx="150" cy="178" r="90" fill="none" stroke="{LINE}" stroke-width="2" stroke-dasharray="6 6"/></g>
<path d="M56 200V249" stroke="#fff" stroke-width="3" marker-end="url(#aw)"/><path d="M56 318V269" stroke="#fff" stroke-width="3" marker-end="url(#aw)"/>
<text x="76" y="312" style="font:800 28px Inter" fill="#fff">ae 2 mm</text>
<text x="389" y="372" text-anchor="middle" style="font:800 32px Inter" fill="#fff">WANTED CHIP (hex) = 0.1 mm</text>
<text x="389" y="436" text-anchor="middle" style="font:700 22px Inter" fill="#fff">WORKPIECE · RELATIVE FEED →</text>
<text class="count" data-t="0.2" data-n="3" data-step="0.8" x="676" y="204" text-anchor="middle" style="font:800 130px Inter" fill="{OR}">3</text>
<rect x="40" y="500" width="698" height="78" rx="16" fill="#123A57" stroke="{LINE}" stroke-width="2"/>
<rect x="40" y="596" width="698" height="78" rx="16" fill="#123A57" stroke="{LINE}" stroke-width="2"/>
<text x="70" y="551" style="font:800 32px Inter" fill="#fff">A · fz 0.10</text>
<text x="70" y="647" style="font:800 32px Inter" fill="#fff">B · fz 0.17</text>
<g class="a" data-t="2.6"><text x="708" y="551" text-anchor="end" style="font:800 28px Inter" fill="{RED}">CHIP ONLY 0.06 mm ✗</text>
<rect x="40" y="596" width="698" height="78" rx="16" fill="#12361F" stroke="{GRN}" stroke-width="4"/>
<text x="70" y="647" style="font:800 32px Inter" fill="{GRN}">B · fz 0.17</text><text x="708" y="647" text-anchor="end" style="font:800 28px Inter" fill="{GRN}">CHIP 0.1 mm ✓</text>
<text x="389" y="724" text-anchor="middle" style="font:700 24px Inter" fill="{LAB}">SANDVIK COROMANT EXAMPLE</text></g>""")

R106 = dict(id="106", slug="Radial_Chip_Thinning_ae_10_Percent", scenes=[
 H106,
 dict(s=4.4, e=11.4, tag="WHY  /  02", title="Small ae, thin chip", tsize=80, sub="ae சிறியது, chip மெல்லியது", ssize=48,
      svg=fig("Ø20 · ae 2 mm", "SANDVIK COROMANT", orange=True) + code(40, 70, [
          [("ae / Dc = 2 / 20 = ", "#E6F0F7"), ("10%", OR)],
          [("FACTOR AT 10% = ", "#E6F0F7"), ("1.66", OR)],
          [("fz = 0.1 × 1.66 = ", "#E6F0F7"), ("0.17 ✓", GRN)],
          [("0.10 / 1.66 = CHIP ", "#E6F0F7"), ("0.06 ✗", RED)]], t0=0.1, dt=0.5, size=34, lh=66, w=698)
          + """<text class="m a" data-t="1.8" x="40" y="412" style="font-size:24px">fz = mm/tooth · CHIP = MAX THICKNESS</text>
<text class="m a" data-t="1.8" x="40" y="450" style="font-size:24px">90° CUTTER, STRAIGHT EDGE · ROUNDED</text>""",
      body="மிக மெல்லிய chip என்றால் tool வெட்டாமல் உரசலாம்.", body_t=1.4),
 dict(s=11.4, e=17.0, tag="TABLE  /  03", title="Feed factor by ae", tsize=84, sub="fz = chip × factor", ssize=50,
      svg=fig("SIDE MILLING", "ae / Dc", orange=True) + code(40, 70, [
          [("50–100%   ", "#E6F0F7"), ("× 1.0", "#E6F0F7")],
          [("25%       ", "#E6F0F7"), ("× 1.16", "#E6F0F7")],
          [("20%       ", "#E6F0F7"), ("× 1.25", "#E6F0F7")],
          [("10%       ", GRN), ("× 1.66", GRN)],
          [(" 5%       ", "#E6F0F7"), ("× 2.3", "#E6F0F7")]], t0=0.1, dt=0.3, size=34, lh=60, w=698)
          + """<text class="m a" data-t="1.8" x="40" y="450" style="font-size:24px">SANDVIK COROMANT TABLE</text>""",
      body="Inside corner-ல் ae கூடும்: அங்கே இந்த factor பொருந்தாது.", body_t=1.4),
 dict(s=17.0, e=22.8, tag="INTERVIEW  /  04", title="Why raise fz?", tsize=92, sub="Say it in one line", ssize=50,
      svg=fig("INTERVIEW ANSWER", "CHIP THINNING", orange=True) + code(40, 70, [
          [("Q: ", OR), ("WHY RAISE fz WHEN ae IS", "#E6F0F7")],
          [("   ", OR), ("BELOW 50% OF CUTTER Ø?", "#E6F0F7")],
          [("A: ", GRN), ("THE CHIP GETS THINNER, SO", "#E6F0F7")],
          [("   ", GRN), ("I RESTORE ITS THICKNESS", "#E6F0F7")]], t0=0.1, dt=0.4, size=32, lh=60, w=698)
          + '<text class="m a" data-t="1.8" x="389" y="400" text-anchor="middle" style="font-size:26px">Ø20, ae 2 mm: fz 0.10 → 0.17</text>',
      body="Interview-ல்: \"ae / Dc பார்த்து fz-ஐ மாற்றுவேன்.\"", body_t=1.8),
 dict(s=22.8, e=28.2, tag="REMEMBER  /  05", title="ae 10% → fz × 1.66", tsize=78, sub="0.1 mm chip-க்கு fz 0.17", ssize=50,
      svg=fig("RADIAL CHIP THINNING") + chip(40, 66, 214, "fz 0.10 ✗", 0.1, RED, RED) + chip(282, 66, 214, "ae 2 / Ø20", 0.2)
          + chip(524, 66, 214, "fz 0.17 ✓", 0.3, GRN, GRN) + """
<text class="w a" data-t="0.4" x="40" y="230" style="font-size:30px">"ae பாதி Ø-க்குக் குறைந்தால்</text>
<text class="w a" data-t="0.4" x="40" y="276" style="font-size:30px"> chip மெலியும். அதே chip வேண்டுமா?</text>
<text class="w a" data-t="0.4" x="40" y="322" style="font-size:30px"> fz-ஐ factor-ஆல் பெருக்கு."</text>
<text class="m a" data-t="0.8" x="40" y="450" style="font-size:24px">STAY WITHIN YOUR TOOL MAKER'S DATA</text>""",
      cta=True, cta_t=1.4, cta_icon="send", cta_text="நண்பருக்கு அனுப்புங்கள்."),
])

REELS = [R105, R106]
