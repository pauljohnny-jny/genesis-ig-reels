from gen import *


def box(x, y, w, h, stroke=LINE, sw=2, fill="#123A57", rx=12):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"/>'


def chip(x, y, w, lab, t, col="#fff", stroke=LINE):
    return (f'<g class="a" data-t="{t:.2f}">{box(x, y, w, 64, stroke, 3 if stroke != LINE else 2)}'
            f'<text x="{x + w/2:.0f}" y="{y + 43}" text-anchor="middle" style="font:700 24px Inter" fill="{col}">{esc(lab)}</text></g>')


# =====================================================================================================
# REEL 91: Offset centerline caliper – the fixed and moving jaws are offset to allow for the different heights of the
# holes; apply consistent force on all measurements and stabilise the measuring faces; do not measure with the
# measuring faces tilted.
# Target 28.2 s. CTA: SEND. Hook format: (4) verbatim interview question. Options considered:
#   "Why are these jaws offset?" (interview question; chosen: the moving jaw slides in at frame 1 towards two holes
#       on a stepped part; answer "holes at different heights" shown at 2.4 s in the hook, repeated in scene 2 and
#       echoed in scene 5)
#   "Tilted jaws ✗ / square ✓" (wrong vs right – rejected: Reel 88 used it two slots before, and tilt alone overlaps
#       Reel 44 / 63; tilt is kept as one check in scene 3)
#   "Offset jaws: A or B?" (countdown quiz – rejected: Reel 89 used it on 22 Dec 09:00)
#   The source does not state what number the display shows (centre distance or otherwise), so no reading is claimed.
#   Other caliper reels: 44 (Abbe), 63 (inside/groove), 78 (storage), 80 (light check), 82 (beam oil) – this one is
#   the purpose of the offset jaws plus force and tilt. Not next to another caliper reel (Reels 89/90 before).
# Source (verified 21 Dec 2026; PDF fetched through the Composio workbench, 3490721 bytes, SHA-256
#   f1c5acf6fd2aa33f76423fc23b812ae7469df8f3427524ed7354fcf9034e0ced, same file as 14–20 Dec, text extracted):
#   Mitutoyo E12024 "Check Points for Measuring Instruments", ABSOLUTE Coolant Proof Offset Centerline Calipers,
#   printed p.13 (PDF p.17):
#     figure label "Fixed and moving jaws are offset to allow for the different heights of the holes"; "Measuring points"
#     During Use 1 "Make sure to apply consistent force on all measurements, and stabilize the measuring faces. (Fig. 5)"
#     During Use 2 "Do not measure an object with the measuring faces tilted. (Fig. 6)"
#     Before Use 5 light check (Reel 80); Before Use 4 battery → clean, ORIGIN zero.
def stepped_part(x, y):
    """Schematic stepped part (side section) with one hole on the low step and one on the high step."""
    return f'''<path d="M{x} {y + 260}V{y + 140}H{x + 260}V{y}H{x + 560}V{y + 260}Z" fill="#5F7E96" stroke="{LINE}" stroke-width="3"/>
<rect x="{x + 90}" y="{y + 140}" width="70" height="120" fill="{PANEL}" stroke="{LINE}" stroke-width="2"/>
<rect x="{x + 380}" y="{y}" width="70" height="260" fill="{PANEL}" stroke="{LINE}" stroke-width="2"/>
<text x="{x + 125}" y="{y + 300}" text-anchor="middle" style="font:700 22px Inter" fill="{LAB}">HOLE 1</text>
<text x="{x + 415}" y="{y + 300}" text-anchor="middle" style="font:700 22px Inter" fill="{LAB}">HOLE 2</text>'''


def offset_jaws(x0, y0, dx_move=0, t=0.0, d=1.2):
    """Two jaws hanging from a beam: fixed jaw tip lower, moving jaw tip higher (offset)."""
    fixed = (f'<rect x="{x0}" y="{y0}" width="560" height="34" rx="6" fill="#B9C7D3" stroke="{LINE}" stroke-width="2"/>'
             f'<path d="M{x0 + 100} {y0 + 34}V{y0 + 310}h26V{y0 + 34}" fill="#E6F0F7" stroke="{LINE}" stroke-width="2"/>')
    moving = (f'<g class="move" data-t="{t}" data-d="{d}" data-dx="{dx_move}"><g transform="translate({-dx_move} 0)"><rect x="{x0 + 330}" y="{y0 - 10}" width="110" height="54" rx="6" fill="#8FA6B8" stroke="{LINE}" stroke-width="2"/>'
              f'<path d="M{x0 + 380} {y0 + 44}V{y0 + 170}h26V{y0 + 44}" fill="#E6F0F7" stroke="{LINE}" stroke-width="2"/></g></g>')
    return fixed + moving


H91 = dict(hook="Why are these jaws offset?", hsize=54, hook2="Interview கேள்வி – பதில்?", h2size=40, s=0, e=4.2, svg=f'''
<text class="fig" x="24" y="44">OFFSET CENTERLINE CALIPER</text><text class="fig" x="754" y="44" text-anchor="end" style="fill:{OR}">SCHEMATIC</text>
{offset_jaws(110, 100, dx_move=-200, t=0, d=1.6)}
{stepped_part(110, 240)}
<g class="a" data-t="0.4"><circle cx="223" cy="410" r="12" fill="{OR}"/>
<text x="30" y="210" style="font:700 22px Inter" fill="{OR}">JAW TIPS AT</text>
<text x="30" y="238" style="font:700 22px Inter" fill="{OR}">DIFFERENT</text>
<text x="30" y="266" style="font:700 22px Inter" fill="{OR}">HEIGHTS</text></g>
<g class="a" data-t="1.6"><circle cx="503" cy="270" r="12" fill="{OR}"/></g>
<g class="a" data-t="1.2"><text x="660" y="260" text-anchor="middle" style="font:800 80px Inter" fill="{OR}">?</text></g>
<g class="a" data-t="2.4"><rect x="40" y="590" width="698" height="110" rx="16" fill="#12361F" stroke="{GRN}" stroke-width="3"/>
<text x="389" y="640" text-anchor="middle" style="font:800 32px Inter" fill="{GRN}">HOLES AT DIFFERENT HEIGHTS</text>
<text x="389" y="682" text-anchor="middle" style="font:700 24px Inter" fill="#E6F0F7">MITUTOYO E12024 p.13</text></g>''')

R91 = dict(id="91", slug="Offset_Centerline_Caliper_Jaws", scenes=[
 H91,
 dict(s=4.2, e=11.2, tag="ANSWER  /  02", title="Different heights", tsize=74, sub="Offset jaws reach both holes", ssize=44,
      svg=fig("OFFSET CENTERLINE CALIPER", "MITUTOYO E12024 p.13", orange=True) + code(40, 70, [
          [("FIXED JAW + MOVING JAW", "#E6F0F7")],
          [("  ARE ", "#E6F0F7"), ("OFFSET", OR)],
          [("  → FOR HOLES AT ", "#E6F0F7"), ("DIFFERENT", GRN)],
          [("    ", "#E6F0F7"), ("HEIGHTS", GRN), (" (STEPPED PART)", "#E6F0F7")]], t0=0.2, dt=0.5, size=27, lh=62, w=698)
          + '<text class="m a" data-t="2.2" x="389" y="400" text-anchor="middle" style="font-size:26px">DISPLAY READING: SEE THE MANUAL</text>',
      body="Hole-கள் வெவ்வேறு உயரத்தில் இருப்பதால் jaws offset.", body_t=2.4),
 dict(s=11.2, e=17.0, tag="CHECK  /  03", title="While measuring", tsize=76, sub="Mitutoyo E12024 p.13", ssize=48,
      svg=fig("DURING USE", "CHECKS", orange=True) + f'''
{checkrow(100, 1, "Same force every time", "எல்லா அளவிலும் ஒரே force", 0.2)}
{checkrow(230, 2, "Faces steady in the holes", "Measuring faces நிலையாக", 0.7)}
{checkrow(360, 3, "Faces not tilted", "சாய்ந்த faces-ஆல் அளக்காதீர்", 1.2)}''',
      body="ஒவ்வொரு அளவிலும் ஒரே force, faces நேராக.", body_t=2.0),
 dict(s=17.0, e=22.8, tag="INTERVIEW  /  04", title="Offset jaws?", tsize=80, sub="Say it in one line", ssize=50,
      svg=fig("INTERVIEW ANSWER", "MITUTOYO E12024 p.13", orange=True) + code(40, 70, [
          [("Q: ", OR), ("WHY ARE THE CALIPER JAWS", "#E6F0F7")],
          [("   ", OR), ("OFFSET?", "#E6F0F7")],
          [("A: ", GRN), ("HOLES AT DIFFERENT HEIGHTS;", "#E6F0F7")],
          [("   ", GRN), ("SAME FORCE, FACES NOT TILTED", "#E6F0F7")]], t0=0.2, dt=0.5, size=27, lh=60, w=698)
          + '<text class="m a" data-t="2.4" x="389" y="400" text-anchor="middle" style="font-size:26px">JAW LIGHT CHECK: REEL 80</text>',
      body="Interview-ல்: \"Different height holes-க்காக offset.\"", body_t=2.4),
 dict(s=22.8, e=28.2, tag="REMEMBER  /  05", title="Offset = heights", tsize=78, sub="Same force, faces square", ssize=48,
      svg=fig("OFFSET CENTERLINE CALIPER") + chip(40, 66, 214, "OFFSET JAWS", 0.1, OR, OR) + chip(282, 66, 214, "SAME FORCE", 0.2, GRN, GRN)
          + chip(524, 66, 214, "NO TILT", 0.3, "#fff") + '''
<text class="w a" data-t="0.6" x="40" y="230" style="font-size:30px">"வெவ்வேறு உயர hole-களுக்கு</text>
<text class="w a" data-t="0.6" x="40" y="276" style="font-size:30px"> jaws offset; ஒரே force,</text>
<text class="w a" data-t="0.6" x="40" y="322" style="font-size:30px"> faces சாயாமல் அளக்கவும்."</text>
<text class="m a" data-t="1.0" x="40" y="450" style="font-size:26px">MITUTOYO E12024 p.13 · SCHEMATIC</text>''',
      cta=True, cta_t=1.6, cta_icon="send", cta_text="நண்பருக்கு அனுப்புங்கள்."),
])


# =====================================================================================================
# REEL 92: Gauge blocks – to wring two blocks, apply thin grease or oil to the measuring surfaces and wipe off the
# excess, leaving only a very thin layer; with insufficient oil or grease wringing may be ineffective and block wear
# accelerated over time.
# Target 28.2 s. CTA: SEND. Hook format: (3) wrong vs right. Options considered:
#   "Wring them bone dry? ✗" (wrong vs right; chosen: two dry blocks slide together at frame 1, red ✗ "DRY" at 0.9 s
#       with a flash, green "THIN OIL FILM, WIPE EXCESS ✓" at 2.2 s; answered in the hook, repeated in scene 2 and
#       echoed in scene 5)
#   "Wringing: dry, thin or thick?" (countdown quiz – rejected: Reel 89 used it on 22 Dec 09:00)
#   "How do you wring gauge blocks?" (interview question – rejected: Reel 91, the slot before, uses it; kept as scene 4)
#   The source gives no film thickness or oil type for wringing, so none is claimed. Reel 57 (stack selection,
#   wring as a step) and Reel 87 (burr check, 21 Dec 09:00) are other angles; Reels 88–91 sit between 87 and this one.
# Source (verified 21 Dec 2026; same PDF, text extracted):
#   Mitutoyo E12024 Rectangular Gauge Blocks, printed p.22 (PDF p.26):
#     During Use 2 "To wring two gauge blocks together, apply thin grease or oil to the measuring surfaces and wipe off
#       the excess leaving only a very thin layer adhering. Note that if there is insufficient oil or grease then
#       wringing may be ineffective and block wear accelerated over time."
#     During Use 1 "Handle gauge blocks with great care to avoid damage to the measuring surfaces due to impact with each
#       other or by being dropped (Fig. 1). Damage, such as burrs, will adversely affect the accuracy ..."
#     Before Use 2 "Clean the measuring faces of all gauge blocks in use ... (Cleaning paper : Order No.600006)."
def gblock(x, y, w=200, h=70, lab=""):
    return (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="4" fill="#B9C7D3" stroke="{LINE}" stroke-width="3"/>'
            f'<text x="{x + w/2:.0f}" y="{y + h/2 + 9:.0f}" text-anchor="middle" style="font:700 24px Inter" fill="{PANEL}">{esc(lab)}</text>')


H92 = dict(hook="Wring them bone dry? ✗", hsize=58, hook2="Dry faces – சரியா?", h2size=40, s=0, e=4.2, flash_t=0.9, svg=f'''
<text class="fig" x="24" y="44">GAUGE BLOCKS · WRINGING</text><text class="fig" x="754" y="44" text-anchor="end" style="fill:{OR}">SCHEMATIC</text>
{gblock(90, 300, lab="BLOCK 1")}
<g class="move" data-t="0" data-d="1.0" data-dx="0" data-dy="70"><g transform="translate(0 -70)">{gblock(90, 226, lab="BLOCK 2")}</g></g>
<g class="a shake" data-t="0.9"><rect x="400" y="150" width="338" height="120" rx="16" fill="#3A1A1A" stroke="{RED}" stroke-width="3"/>
<text x="569" y="200" text-anchor="middle" style="font:800 30px Inter" fill="{RED}">DRY FACES ✗</text>
<text x="569" y="244" text-anchor="middle" style="font:700 19px Inter" fill="{RED}">MAY NOT WRING · MORE WEAR</text></g>
<g class="a" data-t="2.2"><rect x="400" y="300" width="338" height="120" rx="16" fill="#12361F" stroke="{GRN}" stroke-width="3"/>
<text x="569" y="350" text-anchor="middle" style="font:800 28px Inter" fill="{GRN}">THIN OIL FILM ✓</text>
<text x="569" y="392" text-anchor="middle" style="font:700 22px Inter" fill="{GRN}">WIPE OFF THE EXCESS</text></g>
<g class="a" data-t="2.2"><rect x="90" y="296" width="200" height="6" fill="{GRN}"/>
<text x="190" y="420" text-anchor="middle" style="font:700 20px Inter" fill="{OR}">FILM: EXAGGERATED</text>
<text x="190" y="446" text-anchor="middle" style="font:700 20px Inter" fill="{OR}">FOR VISIBILITY</text></g>
<g class="a" data-t="2.8"><text x="389" y="620" text-anchor="middle" style="font:700 30px Inter" fill="#E6F0F7">VERY THIN LAYER, THEN WRING</text>
<text x="389" y="664" text-anchor="middle" style="font:700 24px Inter" fill="{LAB}">MITUTOYO E12024 p.22</text></g>''')

R92 = dict(id="92", slug="Gauge_Block_Wringing_Thin_Oil", scenes=[
 H92,
 dict(s=4.2, e=11.2, tag="RIGHT WAY  /  02", title="Thin film", tsize=84, sub="Oil or grease, wipe excess", ssize=46,
      svg=fig("DURING USE 2", "MITUTOYO E12024 p.22", orange=True) + code(40, 70, [
          [("APPLY ", "#E6F0F7"), ("THIN GREASE OR OIL", GRN)],
          [("  TO THE MEASURING FACES", "#E6F0F7")],
          [("WIPE OFF THE ", "#E6F0F7"), ("EXCESS", OR)],
          [("  → ", "#E6F0F7"), ("VERY THIN LAYER", GRN), (" → WRING", "#E6F0F7")]], t0=0.2, dt=0.5, size=27, lh=62, w=698)
          + '<text class="m a" data-t="2.2" x="389" y="400" text-anchor="middle" style="font-size:26px">NO THICKNESS OR OIL TYPE GIVEN</text>',
      body="மெல்லிய oil தடவி, அதிகப்படியானதைத் துடைத்து wring செய்யுங்கள்.", body_t=2.4),
 dict(s=11.2, e=17.0, tag="CHECK  /  03", title="Also check", tsize=84, sub="Mitutoyo E12024 p.22", ssize=48,
      svg=fig("BEFORE / DURING USE", "CHECKS", orange=True) + f'''
{checkrow(100, 1, "Clean the measuring faces", "Cleaning paper-ஆல் சுத்தம்", 0.2)}
{checkrow(230, 2, "No knocks, no drops", "Burr வந்தால் accuracy குறையும்", 0.7)}
{checkrow(360, 3, "Too little oil = wear", "Wringing பிடிக்காமல் போகலாம்", 1.2)}''',
      body="Oil போதவில்லை என்றால் block தேய்மானம் வேகமாகும்.", body_t=2.0),
 dict(s=17.0, e=22.8, tag="INTERVIEW  /  04", title="Why thin oil?", tsize=80, sub="Say it in one line", ssize=50,
      svg=fig("INTERVIEW ANSWER", "MITUTOYO E12024 p.22", orange=True) + code(40, 70, [
          [("Q: ", OR), ("HOW DO YOU WRING", "#E6F0F7")],
          [("   ", OR), ("GAUGE BLOCKS?", "#E6F0F7")],
          [("A: ", GRN), ("THIN OIL, WIPE EXCESS; DRY =", "#E6F0F7")],
          [("   ", GRN), ("MAY NOT WRING, MORE WEAR", "#E6F0F7")]], t0=0.2, dt=0.5, size=27, lh=60, w=698)
          + '<text class="m a" data-t="2.4" x="389" y="400" text-anchor="middle" style="font-size:26px">BURR CHECK: REEL 87 · STACK: REEL 57</text>',
      body="Interview-ல்: \"Very thin oil layer, excess துடைத்து.\"", body_t=2.4),
 dict(s=22.8, e=28.2, tag="REMEMBER  /  05", title="Not bone dry", tsize=84, sub="Very thin layer, then wring", ssize=48,
      svg=fig("GAUGE BLOCKS") + chip(40, 66, 214, "DRY ✗", 0.1, RED, RED) + chip(282, 66, 214, "THIN OIL ✓", 0.2, GRN, GRN)
          + chip(524, 66, 214, "WIPE EXCESS", 0.3, OR, OR) + '''
<text class="w a" data-t="0.6" x="40" y="230" style="font-size:30px">"Measuring faces-ல் மெல்லிய oil,</text>
<text class="w a" data-t="0.6" x="40" y="276" style="font-size:30px"> அதிகப்படியானதைத் துடைத்து,</text>
<text class="w a" data-t="0.6" x="40" y="322" style="font-size:30px"> பிறகு wring செய்யுங்கள்."</text>
<text class="m a" data-t="1.0" x="40" y="450" style="font-size:26px">MITUTOYO E12024 p.22 · SCHEMATIC</text>''',
      cta=True, cta_t=1.6, cta_icon="send", cta_text="நண்பருக்கு அனுப்புங்கள்."),
])

REELS = [R91, R92]
