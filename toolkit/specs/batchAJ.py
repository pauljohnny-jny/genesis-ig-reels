from gen import *


def box(x, y, w, h, stroke=LINE, sw=2, fill="#123A57", rx=12):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"/>'


def chip(x, y, w, lab, t, col="#fff", stroke=LINE):
    return (f'<g class="a" data-t="{t:.2f}">{box(x, y, w, 64, stroke, 3 if stroke != LINE else 2)}'
            f'<text x="{x + w/2:.0f}" y="{y + 43}" text-anchor="middle" style="font:700 24px Inter" fill="{col}">{esc(lab)}</text></g>')


# =====================================================================================================
# REEL 85: Dial indicator before use – if the pointer and the revolution counter are significantly out of position at
# the rest point (spindle fully extended), the spindle or the works may be damaged: contact Mitutoyo for repair
# without trying to disassemble any part of the works yourself.
# Target 28.2 s. CTA: SAVE. Hook format: (1) cold-open demo. Options considered:
#   "Pointer way off at rest" (cold-open demo; chosen: the spindle drops to its rest point at frame 1 and the pointer
#       and the revolution counter settle well away from their usual rest position; red "WAY OFF" with shake at 1.0 s;
#       answered in scene 2 at 4.2 s – spindle or works may be damaged, send for repair, do not open it; echoed in scene 5)
#   "Use it or repair? 3-2-1" (countdown quiz – rejected: Reel 86, the next slot, uses the countdown)
#   "Pointer off at rest: what now?" (interview question – rejected: Reel 83 used it on 19 Dec 09:00; kept as scene 4)
#   The source gives no angle or count that defines "significantly", so none is claimed; the drawing is schematic.
# Source (verified 18 Dec 2026; PDF fetched through the Composio workbench, 3490721 bytes, SHA-256
#   f1c5acf6fd2aa33f76423fc23b812ae7469df8f3427524ed7354fcf9034e0ced, same file as 14–17 Dec, text extracted):
#   Mitutoyo E12024 "Check Points for Measuring Instruments", Dial Indicators, printed p.19 (PDF p.23):
#     Before Use 1 "Use a dry cloth or a cloth moistened with alcohol to clean the spindle without lubrication. (Fig. 1)"
#     Before Use 2 "Make sure that the pointer and the spindle move smoothly."
#     Before Use 3 "If the pointer and revolution counter are significantly out of position at the rest point (where the
#       spindle is fully extended) (see Fig. 2), the spindle or works may be damaged. Contact Mitutoyo for repair without
#       trying to disassemble any part of the works yourself. (Fig. 3)"
#     After Use 2 "Do not lubricate the spindle."
#   Different item from Reel 69 (stem mounting, E11003) and Reel 84 (DTI stylus). Schematic.
def dial_ind(cx, cy, off=140, coff=110, rock=None, drop=None):
    """Schematic plunger dial indicator: dial face centred at (cx, cy), revolution counter, stem and spindle below.
    off / coff = pointer / counter angles (deg, 0 = 12 o'clock). rock=(per, amp, stop) wobbles the pointer.
    drop=(t, d, dy) animates the spindle down to its rest point."""
    ticks = "".join(
        f'<path d="M{cx} {cy - 118}v{14 if k % 5 else 24}" stroke="{PANEL}" stroke-width="{2 if k % 5 else 3}" transform="rotate({k * 7.2} {cx} {cy})"/>'
        for k in range(50))
    rk = (f' class="rock" data-cx="{cx}" data-cy="{cy}" data-per="{rock[0]}" data-amp="{rock[1]}" data-off="{off}" data-stop="{rock[2]}"'
          if rock else f' transform="rotate({off} {cx} {cy})"')
    mv = f' class="move" data-t="{drop[0]}" data-d="{drop[1]}" data-dy="{drop[2]}"' if drop else ""
    return f'''<g{mv}><rect x="{cx - 9}" y="{cy + 196}" width="18" height="70" fill="#E6F0F7" stroke="{LINE}" stroke-width="2"/>
<circle cx="{cx}" cy="{cy + 272}" r="12" fill="{GRN}" stroke="{LINE}" stroke-width="2"/></g>
<rect x="{cx - 20}" y="{cy + 136}" width="40" height="70" fill="#8FA6B8" stroke="{LINE}" stroke-width="2"/>
<rect x="{cx - 14}" y="{cy - 190}" width="28" height="44" rx="6" fill="#8FA6B8" stroke="{LINE}" stroke-width="2"/>
<circle cx="{cx}" cy="{cy}" r="146" fill="#5F7E96" stroke="{LINE}" stroke-width="3"/>
<circle cx="{cx}" cy="{cy}" r="126" fill="#F3F7FA" stroke="{LINE}" stroke-width="2"/>{ticks}
<text x="{cx}" y="{cy - 74}" text-anchor="middle" style="font:700 22px Inter" fill="{PANEL}">0</text>
<circle cx="{cx}" cy="{cy + 52}" r="30" fill="#E6F0F7" stroke="{PANEL}" stroke-width="2"/>
<path d="M{cx} {cy + 52}v-24" stroke="{OR}" stroke-width="4" stroke-linecap="round" transform="rotate({coff} {cx} {cy + 52})"/>
<g{rk}><path d="M{cx} {cy + 18}V{cy - 110}" stroke="{RED}" stroke-width="5" stroke-linecap="round"/></g>
<circle cx="{cx}" cy="{cy}" r="9" fill="{PANEL}"/>'''


H85 = dict(hook="Pointer way off at rest", hsize=58, hook2="இதை வைத்து அளக்கலாமா?", h2size=40, s=0, e=4.2, flash_t=1.0, svg=f'''
<text class="fig" x="24" y="44">DIAL INDICATOR · BEFORE USE</text><text class="fig" x="754" y="44" text-anchor="end" style="fill:{OR}">SCHEMATIC</text>
{dial_ind(250, 250, off=140, coff=110, rock=(0.5, 14, 1.0), drop=(0, 0.9, 40))}
<g class="a" data-t="0.3"><text x="440" y="150" style="font:700 24px Inter" fill="{LAB}">REST POINT:</text>
<text x="440" y="182" style="font:700 24px Inter" fill="{LAB}">SPINDLE FULLY</text>
<text x="440" y="214" style="font:700 24px Inter" fill="{LAB}">EXTENDED</text></g>
<g class="a" data-t="0.6"><text x="440" y="300" style="font:700 24px Inter" fill="{RED}">POINTER ✗</text>
<text x="440" y="336" style="font:700 24px Inter" fill="{OR}">COUNTER ✗</text></g>
<g class="a shake" data-t="1.0"><rect x="40" y="590" width="698" height="96" rx="16" fill="#3A1A1A" stroke="{RED}" stroke-width="3"/>
<text x="389" y="654" text-anchor="middle" style="font:800 40px Inter" fill="{RED}">BOTH WAY OFF AT REST ✗</text></g>
<g class="a blink" data-t="1.6"><text x="690" y="470" text-anchor="middle" style="font:800 80px Inter" fill="{OR}">?</text></g>''')

R85 = dict(id="85", slug="Dial_Indicator_Rest_Point_Check", scenes=[
 H85,
 dict(s=4.2, e=11.2, tag="ANSWER  /  02", title="May be damaged", tsize=74, sub="Send for repair – don't open it", ssize=44,
      svg=fig("BEFORE USE 3", "MITUTOYO E12024 p.19", orange=True) + code(40, 70, [
          [("POINTER + COUNTER ", "#E6F0F7"), ("WELL OFF", RED)],
          [("AT REST (SPINDLE FULLY OUT)", "#E6F0F7")],
          [("→ SPINDLE OR WORKS ", "#E6F0F7"), ("MAY BE", OR)],
          [("  DAMAGED → ", OR), ("MAKER REPAIR", GRN)]], t0=0.2, dt=0.5, size=27, lh=62, w=698)
          + '<text class="m a" data-t="2.2" x="389" y="400" text-anchor="middle" style="font-size:26px">DO NOT DISASSEMBLE THE WORKS YOURSELF</text>',
      body="Rest point-ல் pointer, counter விலகி இருந்தால் repair.", body_t=2.4),
 dict(s=11.2, e=17.0, tag="CHECK  /  03", title="Also check", tsize=84, sub="Mitutoyo E12024 p.19", ssize=48,
      svg=fig("BEFORE / AFTER USE", "CHECKS", orange=True) + f'''
{checkrow(100, 1, "Clean spindle, no oil", "Dry / alcohol cloth மட்டும்", 0.2)}
{checkrow(230, 2, "Pointer moves smoothly", "Pointer, spindle சீராக நகர வேண்டும்", 0.7)}
{checkrow(360, 3, "Never lubricate spindle", "After Use 2: spindle-க்கு oil இல்லை", 1.2)}''',
      body="Spindle-ஐ oil இல்லாமல் சுத்தம் செய்யுங்கள்.", body_t=2.0),
 dict(s=17.0, e=22.8, tag="INTERVIEW  /  04", title="Off at rest?", tsize=84, sub="Say it in one line", ssize=50,
      svg=fig("INTERVIEW ANSWER", "MITUTOYO E12024 p.19", orange=True) + code(40, 70, [
          [("Q: ", OR), ("POINTER WELL OFF AT REST –", "#E6F0F7")],
          [("   ", OR), ("WHAT DO YOU DO?", "#E6F0F7")],
          [("A: ", GRN), ("MAY BE DAMAGED – SEND FOR", "#E6F0F7")],
          [("   ", GRN), ("MAKER REPAIR, DON'T OPEN IT", "#E6F0F7")]], t0=0.2, dt=0.5, size=27, lh=60, w=698),
      body="Interview-ல்: \"Damaged ஆகலாம் – repair-க்கு அனுப்பு.\"", body_t=2.4),
 dict(s=22.8, e=28.2, tag="REMEMBER  /  05", title="Way off at rest?", tsize=78, sub="Repair, not reuse", ssize=50,
      svg=fig("DIAL INDICATOR") + chip(40, 66, 214, "CHECK AT REST", 0.1, OR, OR) + chip(282, 66, 214, "WAY OFF ✗", 0.2, RED, RED)
          + chip(524, 66, 214, "REPAIR ✓", 0.3, GRN, GRN) + '''
<text class="w a" data-t="0.6" x="40" y="230" style="font-size:30px">"Rest point-ல் pointer, counter</text>
<text class="w a" data-t="0.6" x="40" y="276" style="font-size:30px"> அதிகம் விலகினால் – நீங்களே</text>
<text class="w a" data-t="0.6" x="40" y="322" style="font-size:30px"> திறக்காமல் repair-க்கு அனுப்புங்கள்."</text>
<text class="m a" data-t="1.0" x="40" y="450" style="font-size:26px">MITUTOYO E12024 p.19 · SCHEMATIC</text>''',
      cta=True, cta_t=1.6),
])


# =====================================================================================================
# REEL 86: Digimatic indicator – the letter "E" appearing temporarily at the end of the display while the spindle is
# moving is normal; if it is displayed continuously when the spindle is at rest, repair is necessary.
# Target 28.2 s. CTA: SEND. Hook format: (2) countdown quiz. Options considered:
#   "\"E\" on display: when to repair?" (countdown quiz; chosen: 3-2-1 timer running while the spindle moves and the
#       "E" flickers at frame 1; options A "E WHILE MOVING" / B "E STAYS AT REST"; answered in scene 2 at 4.2 s – B;
#       echoed in scene 5)
#   "\"E\" shown = broken ✗" (wrong vs right – rejected: Reel 84 used it on 19 Dec 19:30)
#   "What does \"E\" mean here?" (interview question – rejected: Reel 83; kept as scene 4)
#   The source does not say what "E" stands for, so no meaning is claimed. 0.2 mm lift before zero setting is Reel 71.
# Source (verified 18 Dec 2026; same PDF, text extracted):
#   Mitutoyo E12024 printed p.18 (PDF p.22) Digimatic Indicators:
#     During Use 4 "The letter \"E\" appearing temporarily at the end of the display while the spindle is moving is
#       normal. However, if it is displayed continuously when the spindle is at rest then repair is necessary. (Fig. 4)"
#     During Use 1 "Do not move the spindle rapidly nor apply force in the transverse direction, otherwise operation
#       and accuracy may be adversely affected. (Fig. 2)"
#     Before Use 1 "Use a dry cloth or a cloth moistened with alcohol to clean the spindle without lubrication."
#     Before Use 3 "Use an SR44 battery (Order No.938882)."
#   Not next to Reel 71 (13 Dec). Schematic.
def digi_ind(x, y, e_cls="pulse", e_t=0.0, move=None):
    """Schematic Digimatic indicator: body with LCD, stem and spindle below. move=(per) bobs the spindle."""
    mv = f' class="move" data-t="{move[0]}" data-d="{move[1]}" data-dy="{move[2]}"' if move else ""
    return f'''<rect x="{x}" y="{y}" width="300" height="250" rx="34" fill="#5F7E96" stroke="{LINE}" stroke-width="3"/>
<rect x="{x + 30}" y="{y + 40}" width="240" height="96" rx="10" fill="#C9D8C2" stroke="{PANEL}" stroke-width="3"/>
<text x="{x + 196}" y="{y + 108}" text-anchor="end" style="font:700 52px Inter" fill="{PANEL}">0.512</text>
<text class="{e_cls}" data-t="{e_t}" x="{x + 236}" y="{y + 108}" text-anchor="middle" style="font:800 52px Inter" fill="{RED}">E</text>
<circle cx="{x + 90}" cy="{y + 190}" r="20" fill="#8FA6B8" stroke="{LINE}" stroke-width="2"/>
<circle cx="{x + 210}" cy="{y + 190}" r="20" fill="#8FA6B8" stroke="{LINE}" stroke-width="2"/>
<rect x="{x + 130}" y="{y + 250}" width="40" height="66" fill="#8FA6B8" stroke="{LINE}" stroke-width="2"/>
<g{mv}><rect x="{x + 141}" y="{y + 312}" width="18" height="60" fill="#E6F0F7" stroke="{LINE}" stroke-width="2"/>
<circle cx="{x + 150}" cy="{y + 378}" r="12" fill="{GRN}" stroke="{LINE}" stroke-width="2"/></g>'''


H86 = dict(hook="\"E\" on display: when to repair?", hsize=52, hook2="3 வினாடியில் பதில்?", h2size=40, s=0, e=4.2, svg=f'''
<text class="fig" x="24" y="44">DIGIMATIC INDICATOR</text><text class="fig" x="754" y="44" text-anchor="end" style="fill:{OR}">SCHEMATIC</text>
<circle class="until" data-end="3.0" cx="110" cy="150" r="62" fill="none" stroke="#2E5878" stroke-width="12"/>
<circle class="draw" data-t="0" data-d="3.0" data-lin="1" data-hide="1" pathLength="1" cx="110" cy="150" r="62" fill="none" stroke="{OR}" stroke-width="12" transform="rotate(-90 110 150)"/>
<text class="count" data-t="0" data-n="3" x="110" y="174" text-anchor="middle" style="font:800 64px Inter" fill="#fff">3</text>
<text class="a" data-t="3.1" x="110" y="162" text-anchor="middle" style="font:800 30px Inter" fill="{OR}">TIME</text>
{digi_ind(300, 90, e_cls="pulse", e_t=0.0, move=(0, 2.6, -40))}
<text class="a" data-t="0.3" x="700" y="440" text-anchor="end" style="font:700 22px Inter" fill="{LAB}">SPINDLE MOVING</text>
<g style="font:700 30px Inter" fill="#fff">
<rect x="40" y="560" width="330" height="150" rx="18" fill="#123A57" stroke="{LINE}" stroke-width="3"/><text x="205" y="612" text-anchor="middle">A  "E" BRIEFLY</text>
<text x="205" y="660" text-anchor="middle" style="font:600 24px Inter" fill="#9FC3DD">WHILE SPINDLE MOVES</text>
<rect x="408" y="560" width="330" height="150" rx="18" fill="#123A57" stroke="{LINE}" stroke-width="3"/><text x="573" y="612" text-anchor="middle">B  "E" STAYS</text>
<text x="573" y="660" text-anchor="middle" style="font:600 24px Inter" fill="#9FC3DD">SPINDLE AT REST</text></g>''')

R86 = dict(id="86", slug="Digimatic_Indicator_E_Display", scenes=[
 H86,
 dict(s=4.2, e=11.2, tag="ANSWER  /  02", title="B: \"E\" at rest", tsize=76, sub="Continuous \"E\" → repair", ssize=46,
      svg=fig("DURING USE 4", "MITUTOYO E12024 p.18", orange=True) + code(40, 70, [
          [("\"E\" BRIEFLY, SPINDLE ", "#E6F0F7"), ("MOVING", "#E6F0F7")],
          [("  → ", "#E6F0F7"), ("NORMAL", GRN)],
          [("\"E\" CONTINUOUS, SPINDLE ", "#E6F0F7"), ("AT REST", OR)],
          [("  → ", "#E6F0F7"), ("REPAIR NECESSARY", RED)]], t0=0.2, dt=0.5, size=27, lh=62, w=698)
          + '<text class="m a" data-t="2.2" x="389" y="400" text-anchor="middle" style="font-size:26px">"E" APPEARS AT THE END OF THE DISPLAY</text>',
      body="Spindle நின்றும் \"E\" இருந்தால் – repair.", body_t=2.4),
 dict(s=11.2, e=17.0, tag="CHECK  /  03", title="Also check", tsize=84, sub="Mitutoyo E12024 p.18", ssize=48,
      svg=fig("BEFORE / DURING USE", "CHECKS", orange=True) + f'''
{checkrow(100, 1, "No rapid or side force", "Spindle-ஐ வேகமாகத் தள்ளாதீர்கள்", 0.2)}
{checkrow(230, 2, "Clean spindle, no oil", "Dry / alcohol cloth மட்டும்", 0.7)}
{checkrow(360, 3, "Battery: SR44", "Order No.938882", 1.2)}''',
      body="Spindle-க்குப் பக்கவாட்டில் force கொடுக்காதீர்கள்.", body_t=2.0),
 dict(s=17.0, e=22.8, tag="INTERVIEW  /  04", title="\"E\" on screen?", tsize=80, sub="Moving or at rest?", ssize=50,
      svg=fig("INTERVIEW ANSWER", "MITUTOYO E12024 p.18", orange=True) + code(40, 70, [
          [("Q: ", OR), ("DIGIMATIC SHOWS \"E\" –", "#E6F0F7")],
          [("   ", OR), ("FAULTY?", "#E6F0F7")],
          [("A: ", GRN), ("BRIEFLY WHILE MOVING: NORMAL", "#E6F0F7")],
          [("   ", GRN), ("STAYS AT REST: SEND FOR REPAIR", "#E6F0F7")]], t0=0.2, dt=0.5, size=27, lh=60, w=698)
          + '<text class="m a" data-t="2.4" x="389" y="400" text-anchor="middle" style="font-size:26px">0.2 mm LIFT BEFORE ZERO: REEL 71</text>',
      body="Interview-ல்: \"நகரும்போது normal; நின்றால் repair.\"", body_t=2.4),
 dict(s=22.8, e=28.2, tag="REMEMBER  /  05", title="Repair: B", tsize=84, sub="\"E\" stays at rest", ssize=50,
      svg=fig("DIGIMATIC INDICATOR") + chip(40, 66, 214, "MOVING: OK ✓", 0.1, GRN, GRN) + chip(282, 66, 214, "AT REST: ✗", 0.2, RED, RED)
          + chip(524, 66, 214, "REPAIR", 0.3, OR, OR) + '''
<text class="w a" data-t="0.6" x="40" y="230" style="font-size:30px">"Spindle நகரும்போது "E" சிறிது</text>
<text class="w a" data-t="0.6" x="40" y="276" style="font-size:30px"> நேரம் வந்தால் normal; நின்ற</text>
<text class="w a" data-t="0.6" x="40" y="322" style="font-size:30px"> பிறகும் இருந்தால் repair."</text>
<text class="m a" data-t="1.0" x="40" y="450" style="font-size:26px">MITUTOYO E12024 p.18 · SCHEMATIC</text>''',
      cta=True, cta_t=1.6, cta_icon="send", cta_text="நண்பருக்கு அனுப்புங்கள்."),
])

REELS = [R85, R86]
