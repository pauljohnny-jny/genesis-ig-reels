from gen import *


def box(x, y, w, h, stroke=LINE, sw=2, fill="#123A57", rx=12):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"/>'


def chip(x, y, w, lab, t, col="#fff", stroke=LINE):
    return (f'<g class="a" data-t="{t:.2f}">{box(x, y, w, 64, stroke, 3 if stroke != LINE else 2)}'
            f'<text x="{x + w/2:.0f}" y="{y + 43}" text-anchor="middle" style="font:700 24px Inter" fill="{col}">{esc(lab)}</text></g>')


# =====================================================================================================
# REEL 89: Digimatic height gauge feed wheel – coarse feed: push the handle in and rotate the whole wheel;
# fine feed: pull the handle out and rotate its sleeve; during measurement rotate the feed wheel slowly for a
# constant measuring force.
# Target 28.2 s. CTA: SAVE. Hook format: (2) countdown quiz. Options considered:
#   "Fine feed: push or pull?" (countdown quiz; chosen: 3-2-1 timer while the feed wheel turns at frame 1;
#       options A "PUSH IN · TURN WHOLE WHEEL" / B "PULL OUT · TURN SLEEVE"; answered in scene 2 at 4.2 s – B;
#       echoed in scene 5)
#   "Fast wheel, wrong height ✗" (wrong vs right – rejected: Reel 88 used it on 21 Dec 19:30)
#   "Coarse vs fine feed?" (interview question – rejected: Reel 87 used it on 21 Dec 09:00; kept as scene 4)
#   Reel 67 (lower the slider slowly, light touch, base lift) and Reel 83 (scriber parking) are other angles;
#   this reel is the coarse/fine switch on the feed wheel. Other height gauge pages (pp.15–17) only say "rotate the
#   feed wheel slowly"; the coarse/fine switch is described on the Digimatic Height Gages page, so it is labelled.
# Source (verified 20 Dec 2026; PDF fetched through the Composio workbench, 3490721 bytes, SHA-256
#   f1c5acf6fd2aa33f76423fc23b812ae7469df8f3427524ed7354fcf9034e0ced, same file as 14–19 Dec, text extracted):
#   Mitutoyo E12024 "Check Points for Measuring Instruments", Digimatic Height Gages, printed p.14 (PDF p.18):
#     During Use 1 "During measurement, rotate the feed wheel slowly when applying a constant measuring force. (Photo 2)"
#     "Coarse/fine feed switching – Coarse feed or fine feed can be selected by pulling or pushing the handle of the
#       slider feed wheel. (Fig. 2)"  Fig. 2: "To use coarse feed push the handle in and rotate the whole wheel."
#       "To use fine feed, pull the handle out and rotate its sleeve."
#     Before Use 1 "Set the scriber as close to the main column as possible."
#     Before Use 4 "Move the slider throughout its range to check that the movement is smooth without jamming."
def feedwheel(x, y, r=110, spin=True):
    """Schematic slider feed wheel (front view) with the handle hub in the centre; spins when spin=True."""
    spokes = "".join(f'<path d="M{x} {y}L{x + r*0.86*c:.0f} {y + r*0.86*s:.0f}" stroke="{LINE}" stroke-width="6"/>'
                     for c, s in ((1, 0), (-0.5, 0.866), (-0.5, -0.866)))
    cls = f' class="spin" data-cx="{x}" data-cy="{y}" data-r="1.2"' if spin else ""
    return f'''<g{cls}><circle cx="{x}" cy="{y}" r="{r}" fill="#5F7E96" stroke="{LINE}" stroke-width="4"/>
<circle cx="{x}" cy="{y}" r="{r - 16}" fill="none" stroke="#8FA6B8" stroke-width="3" stroke-dasharray="10 8"/>{spokes}
<circle cx="{x + r*0.62:.0f}" cy="{y - r*0.62:.0f}" r="9" fill="{OR}"/></g>
<circle cx="{x}" cy="{y}" r="36" fill="#B9C7D3" stroke="{LINE}" stroke-width="3"/>
<circle cx="{x}" cy="{y}" r="16" fill="{PANEL}" stroke="{LINE}" stroke-width="2"/>'''


H89 = dict(hook="Fine feed: push or pull?", hsize=58, hook2="3 வினாடியில் பதில்?", h2size=40, s=0, e=4.2, svg=f'''
<text class="fig" x="24" y="44">DIGIMATIC HEIGHT GAUGE · FEED WHEEL</text><text class="fig" x="754" y="44" text-anchor="end" style="fill:{OR}">SCHEMATIC</text>
<circle class="until" data-end="3.0" cx="110" cy="160" r="62" fill="none" stroke="#2E5878" stroke-width="12"/>
<circle class="draw" data-t="0" data-d="3.0" data-lin="1" data-hide="1" pathLength="1" cx="110" cy="160" r="62" fill="none" stroke="{OR}" stroke-width="12" transform="rotate(-90 110 160)"/>
<text class="count" data-t="0" data-n="3" x="110" y="184" text-anchor="middle" style="font:800 64px Inter" fill="#fff">3</text>
<text class="a" data-t="3.1" x="110" y="172" text-anchor="middle" style="font:800 30px Inter" fill="{OR}">TIME</text>
<rect x="250" y="90" width="300" height="400" rx="20" fill="#123A57" stroke="#2E5878" stroke-width="3"/>
{feedwheel(400, 290)}
<text class="a" data-t="0.3" x="400" y="460" text-anchor="middle" style="font:700 22px Inter" fill="{LAB}">HANDLE + SLEEVE (CENTRE)</text>
<g class="a" data-t="0.3"><text x="600" y="250" style="font:700 22px Inter" fill="{LAB}">SLIDER</text>
<text x="600" y="280" style="font:700 22px Inter" fill="{LAB}">FEED WHEEL</text></g>
<g style="font:700 30px Inter" fill="#fff">
<rect x="40" y="560" width="330" height="150" rx="18" fill="#123A57" stroke="{LINE}" stroke-width="3"/><text x="205" y="612" text-anchor="middle">A  PUSH IN</text>
<text x="205" y="660" text-anchor="middle" style="font:600 24px Inter" fill="#9FC3DD">TURN WHOLE WHEEL</text>
<rect x="408" y="560" width="330" height="150" rx="18" fill="#123A57" stroke="{LINE}" stroke-width="3"/><text x="573" y="612" text-anchor="middle">B  PULL OUT</text>
<text x="573" y="660" text-anchor="middle" style="font:600 24px Inter" fill="#9FC3DD">TURN THE SLEEVE</text></g>''')

R89 = dict(id="89", slug="Height_Gauge_Coarse_Fine_Feed", scenes=[
 H89,
 dict(s=4.2, e=11.2, tag="ANSWER  /  02", title="B: pull out", tsize=84, sub="Fine feed = turn the sleeve", ssize=46,
      svg=fig("FEED SWITCHING · FIG. 2", "MITUTOYO E12024 p.14", orange=True) + code(40, 70, [
          [("COARSE: ", OR), ("PUSH THE HANDLE IN", "#E6F0F7")],
          [("  → TURN THE ", "#E6F0F7"), ("WHOLE WHEEL", OR)],
          [("FINE:   ", GRN), ("PULL THE HANDLE OUT", "#E6F0F7")],
          [("  → TURN ITS ", "#E6F0F7"), ("SLEEVE", GRN)]], t0=0.2, dt=0.5, size=27, lh=62, w=698)
          + '<text class="m a" data-t="2.2" x="389" y="400" text-anchor="middle" style="font-size:26px">DIGIMATIC MODEL · OTHERS: SEE MANUAL</text>',
      body="Fine feed: handle-ஐ வெளியே இழுத்து sleeve-ஐச் சுழற்றுங்கள்.", body_t=2.4),
 dict(s=11.2, e=17.0, tag="CHECK  /  03", title="Also check", tsize=84, sub="Mitutoyo E12024 p.14", ssize=48,
      svg=fig("BEFORE / DURING USE", "CHECKS", orange=True) + f'''
{checkrow(100, 1, "Turn the wheel slowly", "Constant measuring force", 0.2)}
{checkrow(230, 2, "Scriber near the column", "Main column-க்கு அருகில்", 0.7)}
{checkrow(360, 3, "Slider: full range smooth", "Jamming இல்லாமல் நகர வேண்டும்", 1.2)}''',
      body="அளக்கும்போது feed wheel-ஐ மெதுவாகச் சுழற்றுங்கள்.", body_t=2.0),
 dict(s=17.0, e=22.8, tag="INTERVIEW  /  04", title="Coarse or fine?", tsize=80, sub="Say it in one line", ssize=50,
      svg=fig("INTERVIEW ANSWER", "MITUTOYO E12024 p.14", orange=True) + code(40, 70, [
          [("Q: ", OR), ("HEIGHT GAUGE FEED WHEEL –", "#E6F0F7")],
          [("   ", OR), ("COARSE VS FINE?", "#E6F0F7")],
          [("A: ", GRN), ("PUSH IN, WHOLE WHEEL = COARSE", "#E6F0F7")],
          [("   ", GRN), ("PULL OUT, SLEEVE = FINE", "#E6F0F7")]], t0=0.2, dt=0.5, size=27, lh=60, w=698)
          + '<text class="m a" data-t="2.4" x="389" y="400" text-anchor="middle" style="font-size:26px">LIGHT TOUCH, NO BASE LIFT: REEL 67</text>',
      body="Interview-ல்: \"Push = coarse; pull = fine.\"", body_t=2.4),
 dict(s=22.8, e=28.2, tag="REMEMBER  /  05", title="Fine feed: B", tsize=84, sub="Pull out, turn the sleeve", ssize=48,
      svg=fig("HEIGHT GAUGE") + chip(40, 66, 214, "PUSH = COARSE", 0.1, OR, OR) + chip(282, 66, 214, "PULL = FINE", 0.2, GRN, GRN)
          + chip(524, 66, 214, "TURN SLOWLY", 0.3, "#fff") + '''
<text class="w a" data-t="0.6" x="40" y="230" style="font-size:30px">"Handle-ஐ உள்ளே தள்ளி முழு wheel</text>
<text class="w a" data-t="0.6" x="40" y="276" style="font-size:30px"> = coarse; வெளியே இழுத்து sleeve</text>
<text class="w a" data-t="0.6" x="40" y="322" style="font-size:30px"> = fine. மெதுவாகச் சுழற்றுங்கள்."</text>
<text class="m a" data-t="1.0" x="40" y="450" style="font-size:26px">MITUTOYO E12024 p.14 · SCHEMATIC</text>''',
      cta=True, cta_t=1.6),
])


# =====================================================================================================
# REEL 90: Thickness gauge – if the zero point is displaced during measurement, clean the contact point and anvil and
# reset the zero point; in extended use reset the zero regularly for the effect of temperature change on the frame.
# Target 28.2 s. CTA: SEND. Hook format: (1) cold-open demo. Options considered:
#   "Anvil reads 0.012, not zero" (cold-open demo; chosen: the contact point closes on the anvil over a dirt speck at
#       frame 1, the reading shows 0.012 (example value) in red with a flash at 1.0 s, then "CLEAN → RESET ZERO" at
#       2.2 s and the reading 0.000 in green at 2.8 s; answered in the hook and scene 2; echoed in scene 5)
#   "Not zero? A or B?" (countdown quiz – rejected: Reel 89, the slot before, uses it)
#   "Why reset zero on a long shift?" (interview question – kept as scene 4)
#   0.012 is an example value only (labelled); dirt drawn oversize (EXAGGERATED FOR VISIBILITY). The source gives no
#   interval for "regularly" and no temperature value, so none is claimed. Not next to Reel 88 (storage, oiled paper).
# Source (verified 20 Dec 2026; same PDF, text extracted):
#   Mitutoyo E12024 Thickness Gages, printed p.21 (PDF p.25):
#     During Use 3 "If the zero-point is displaced during measurement, clean the contact point and anvil and reset the
#       zeropoint."
#     During Use 6 "If the instrument is in use for an extended period, regularly reset the zero point to allow for the
#       effect of temperature change on the frame."
#     During Use 5 "Do not attempt to replace the flat type of contact point. Contact Mitutoyo if replacement is needed."
#     Before Use 1 "Clean the spindle, contact point, and anvil with a dry cloth or one moistened with alcohol."
#     Before Use 5 "Check that zero is indicated when the contact point and the anvil are in contact."
def tgauge(x, y, dirt=True):
    """Schematic thickness gauge: indicator body, spindle down to a flat contact point over the anvil, C-frame."""
    d = (f'<g class="until" data-end="2.2"><circle cx="{x + 132}" cy="{y + 413}" r="10" fill="#C08040" stroke="{RED}" stroke-width="2"/>'
         f'<circle cx="{x + 172}" cy="{y + 414}" r="8" fill="#C08040" stroke="{RED}" stroke-width="2"/><circle cx="{x + 206}" cy="{y + 413}" r="10" fill="#C08040" stroke="{RED}" stroke-width="2"/>'
         f'<text x="{x + 20}" y="{y + 400}" style="font:800 24px Inter" fill="{RED}">DIRT</text>'
         f'<path d="M{x + 60} {y + 406}L{x + 116} {y + 412}" stroke="{RED}" stroke-width="3" marker-end="url(#ar)"/></g>'
         if dirt else "")
    return f'''<path d="M{x + 210} {y + 120}H{x + 330}V{y + 470}H{x + 230}" fill="none" stroke="#5F7E96" stroke-width="26" stroke-linejoin="round"/>
<circle cx="{x + 160}" cy="{y + 120}" r="104" fill="#5F7E96" stroke="{LINE}" stroke-width="3"/>
<circle cx="{x + 160}" cy="{y + 120}" r="86" fill="#F3F7FA" stroke="{LINE}" stroke-width="2"/>
<rect x="{x + 145}" y="{y + 224}" width="30" height="70" fill="#8FA6B8" stroke="{LINE}" stroke-width="2"/>
<g class="move" data-t="0" data-d="0.9" data-dy="48"><rect x="{x + 152}" y="{y + 290}" width="16" height="60" fill="#E6F0F7" stroke="{LINE}" stroke-width="2"/>
<rect x="{x + 110}" y="{y + 344}" width="100" height="20" rx="3" fill="{GRN}" stroke="{LINE}" stroke-width="2"/></g>
{d}<rect x="{x + 100}" y="{y + 418}" width="140" height="52" rx="4" fill="#B9C7D3" stroke="{LINE}" stroke-width="2"/>
<text x="{x + 170}" y="{y + 452}" text-anchor="middle" style="font:700 22px Inter" fill="{PANEL}">ANVIL</text>'''


H90 = dict(hook="Anvil reads 0.012, not zero", hsize=56, hook2="அப்படியே அளக்கலாமா?", h2size=40, s=0, e=4.2, flash_t=1.0, svg=f'''
<text class="fig" x="24" y="44">THICKNESS GAUGE · DURING USE</text><text class="fig" x="754" y="44" text-anchor="end" style="fill:{OR}">SCHEMATIC</text>
{tgauge(20, 70)}
<g class="a" data-t="0.1"><rect x="128" y="160" width="104" height="44" rx="6" fill="#C9D8C2" stroke="{PANEL}" stroke-width="2"/></g>
<text class="until" data-end="2.8" x="180" y="192" text-anchor="middle" style="font:800 28px Inter" fill="{RED}">0.012</text>
<text class="a" data-t="2.8" x="180" y="192" text-anchor="middle" style="font:800 28px Inter" fill="#1E7A34">0.000</text>
<g class="a" data-t="0.4"><text x="420" y="150" style="font:700 24px Inter" fill="{LAB}">POINT ON ANVIL</text>
<text x="420" y="182" style="font:700 22px Inter" fill="{OR}">0.012 = EXAMPLE VALUE</text></g>
<g class="a shake" data-t="1.0"><rect x="400" y="216" width="338" height="110" rx="16" fill="#3A1A1A" stroke="{RED}" stroke-width="3"/>
<text x="569" y="264" text-anchor="middle" style="font:800 30px Inter" fill="{RED}">ZERO DISPLACED</text>
<text x="569" y="306" text-anchor="middle" style="font:800 26px Inter" fill="{RED}">KEEP MEASURING ✗</text></g>
<g class="a" data-t="2.2"><rect x="400" y="360" width="338" height="110" rx="16" fill="#12361F" stroke="{GRN}" stroke-width="3"/>
<text x="569" y="408" text-anchor="middle" style="font:800 28px Inter" fill="{GRN}">CLEAN POINT + ANVIL</text>
<text x="569" y="450" text-anchor="middle" style="font:800 28px Inter" fill="{GRN}">→ RESET ZERO ✓</text></g>
<text class="a" data-t="0.4" x="389" y="600" text-anchor="middle" style="font:700 22px Inter" fill="{OR}">DIRT: EXAGGERATED FOR VISIBILITY</text>
<g class="a" data-t="2.8"><text x="389" y="660" text-anchor="middle" style="font:700 30px Inter" fill="#E6F0F7">CLEAN, THEN SET ZERO AGAIN</text></g>''')

R90 = dict(id="90", slug="Thickness_Gauge_Zero_Displaced_Reset", scenes=[
 H90,
 dict(s=4.2, e=11.2, tag="RIGHT WAY  /  02", title="Clean, reset", tsize=84, sub="Zero shifted during use", ssize=48,
      svg=fig("DURING USE 3", "MITUTOYO E12024 p.21", orange=True) + code(40, 70, [
          [("ZERO DISPLACED DURING", "#E6F0F7")],
          [("MEASUREMENT → ", "#E6F0F7"), ("CLEAN", GRN)],
          [("  CONTACT POINT + ANVIL", GRN)],
          [("  → ", "#E6F0F7"), ("RESET THE ZERO POINT", GRN)]], t0=0.2, dt=0.5, size=27, lh=62, w=698)
          + '<text class="m a" data-t="2.2" x="389" y="400" text-anchor="middle" style="font-size:26px">CLEAN: DRY OR ALCOHOL CLOTH</text>',
      body="Zero மாறினால்: point, anvil சுத்தம் → zero மீண்டும் அமைக்கவும்.", body_t=2.4),
 dict(s=11.2, e=17.0, tag="CHECK  /  03", title="Also check", tsize=84, sub="Mitutoyo E12024 p.21", ssize=48,
      svg=fig("BEFORE / DURING USE", "CHECKS", orange=True) + f'''
{checkrow(100, 1, "Long use: reset zero often", "Frame temperature மாறும்", 0.2)}
{checkrow(230, 2, "Point on anvil = zero", "Before use-லேயே check", 0.7)}
{checkrow(360, 3, "Flat point: do not replace", "Maker-ஐத் தொடர்புகொள்ளவும்", 1.2)}''',
      body="நீண்ட நேரப் பயன்பாட்டில் zero-ஐ அடிக்கடி reset செய்யுங்கள்.", body_t=2.0),
 dict(s=17.0, e=22.8, tag="INTERVIEW  /  04", title="Long shift?", tsize=84, sub="Why reset zero again?", ssize=50,
      svg=fig("INTERVIEW ANSWER", "MITUTOYO E12024 p.21", orange=True) + code(40, 70, [
          [("Q: ", OR), ("THICKNESS GAUGE, LONG USE –", "#E6F0F7")],
          [("   ", OR), ("WHY RESET ZERO?", "#E6F0F7")],
          [("A: ", GRN), ("TEMPERATURE CHANGE ON THE", "#E6F0F7")],
          [("   ", GRN), ("FRAME – RESET REGULARLY", "#E6F0F7")]], t0=0.2, dt=0.5, size=27, lh=60, w=698)
          + '<text class="m a" data-t="2.4" x="389" y="400" text-anchor="middle" style="font-size:26px">STORAGE WITH OILED PAPER: REEL 88</text>',
      body="Interview-ல்: \"Frame temperature மாறுவதால் zero reset.\"", body_t=2.4),
 dict(s=22.8, e=28.2, tag="REMEMBER  /  05", title="Not zero?", tsize=84, sub="Clean, then reset zero", ssize=48,
      svg=fig("THICKNESS GAUGE") + chip(40, 66, 214, "CARRY ON ✗", 0.1, RED, RED) + chip(282, 66, 214, "CLEAN ✓", 0.2, GRN, GRN)
          + chip(524, 66, 214, "RESET ZERO", 0.3, OR, OR) + '''
<text class="w a" data-t="0.6" x="40" y="230" style="font-size:30px">"அளக்கும்போது zero மாறினால்,</text>
<text class="w a" data-t="0.6" x="40" y="276" style="font-size:30px"> contact point, anvil-ஐச் சுத்தம்</text>
<text class="w a" data-t="0.6" x="40" y="322" style="font-size:30px"> செய்து zero-ஐ reset செய்யுங்கள்."</text>
<text class="m a" data-t="1.0" x="40" y="450" style="font-size:26px">MITUTOYO E12024 p.21 · SCHEMATIC</text>''',
      cta=True, cta_t=1.6, cta_icon="send", cta_text="நண்பருக்கு அனுப்புங்கள்."),
])

REELS = [R89, R90]
