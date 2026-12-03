from gen import *

SEND = "நண்பருக்கு அனுப்புங்கள்."


def box(x, y, w, h, stroke=LINE, sw=2, fill="#123A57", rx=12):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"/>'


def chip(x, y, w, lab, t, col="#fff", stroke=LINE):
    return (f'<g class="a" data-t="{t:.2f}">{box(x, y, w, 64, stroke, 3 if stroke != LINE else 2)}'
            f'<text x="{x + w/2:.0f}" y="{y + 43}" text-anchor="middle" style="font:700 26px Inter" fill="{col}">{esc(lab)}</text></g>')


# =====================================================================================================
# REEL 52: Vise setup – tap the part down until the parallels cannot be moved by hand. Target ~28 s. CTA: SEND.
# Hook format: (1) cold-open demo. Options considered:
#   "Parallel நகர்கிறதா?" (cold-open: part clamped on two parallels, the left parallel still wobbles and a gap shows
#       under the part from frame 1; chosen: shows the mistake happening, answered in scene 2 and echoed in scene 5)
#   "Tap எப்போது நிறுத்துவது? 3-2-1" (countdown quiz) / "Part seat ஆனது எப்படித் தெரியும்?" (interview question)
# Sources (read 1 Dec 2026):
#   US Army Ordnance course OD1644 "Milling Machine Operations", Lesson 1 / Task 1, pp.19–20 (armyordnance.tpub.com/od16448/
#     od164480025.htm and od164480026.htm): "(e) When it is necessary to position a workpiece above the vise jaws, parallels of the
#     same size and of the proper height should be used ... These parallels should only be high enough to allow the required cut,
#     as excessive raising reduces the holding ability of the jaws. When holding a workpiece on parallels, a soft lead hammer
#     should be used to tap the top surface of the piece after the vise jaws have been tightened. This tapping should be
#     continued until the parallels cannot be moved by hand. After once set, additional tightening has a tendency to raise the
#     work off the parallels." (g) clamp in the centre of the vise jaws whenever possible.
#   Kurt vise operating instructions (3600V-series, D688, HD690 manuals, docs.travers.com 61-421-180/-170/-172), p.5 and p.7:
#     "Most jobs require a tight contact between the workpiece and the parallels." "place the part in the center of the jaws";
#     "When using parallels ... select a size that keeps the bottom of the clamped part at or below the top of the movable and
#     stationary jaws." "handle extensions, air impact wrenches, breaker bars or hammer strikes are not recommended" (on the handle).
#   Rev 2 (2 Dec 2026, reviewer CHANGE-52): Kurt D688 manual (kurtworkholding.com online_D688.pdf) p.4 secure vise mounting and
#     p.5 suitable clamping torque are separate pre-start checks, so seating is shown as one check, not 'ready to cut';
#     hand test labelled machine stopped, before cycle start.
#   Drawing is schematic; the gap under the part is EXAGGERATED FOR VISIBILITY.
def vise(dx=0):
    """End section of a machine vise (schematic): bed, fixed jaw left, movable jaw right (offset dx)."""
    return (f'<rect x="110" y="560" width="560" height="60" fill="#2E5878" stroke="{LINE}" stroke-width="2.5"/>'
            f'<rect x="110" y="300" width="90" height="260" fill="#6C93B4" stroke="{LINE}" stroke-width="2.5"/>'
            f'<rect x="{580 + dx}" y="300" width="90" height="260" fill="#6C93B4" stroke="{LINE}" stroke-width="2.5"/>')


H52 = dict(hook="Parallel நகர்கிறதா?", hsize=68, hook2="Part seat ஆகவில்லை!", h2size=56, s=0, e=4.2, flash_t=1.6, svg=f'''
<text class="fig" x="24" y="44">VISE · END SECTION · SCHEMATIC</text><text class="fig" x="754" y="44" text-anchor="end" style="fill:{OR}">OD1644 · KURT</text>
<text x="389" y="130" text-anchor="middle" style="font:800 34px Inter" fill="{RED}">WRONG: LEFT PARALLEL MOVES</text>
{vise()}
<g class="rock" data-cx="230" data-cy="560" data-per="0.5" data-amp="5" data-stop="2.0"><rect x="205" y="432" width="50" height="128" fill="#9DB9D0" stroke="{RED}" stroke-width="3"/></g>
<rect x="525" y="432" width="50" height="128" fill="#9DB9D0" stroke="{LINE}" stroke-width="2.5"/>
<path d="M200 318L580 330V432H200Z" fill="{STEEL}" stroke="{LINE}" stroke-width="2.5"/>
<rect class="a" data-t="1.6" x="196" y="410" width="70" height="30" rx="4" fill="none" stroke="{RED}" stroke-width="4" stroke-dasharray="8 6"/>
<text class="a" data-t="1.7" x="389" y="380" text-anchor="middle" style="font:700 26px Inter" fill="#fff">PART</text>
<text class="a" data-t="1.8" x="389" y="270" text-anchor="middle" style="font:700 24px Plex" fill="{RED}">GAP UNDER PART</text>
<g class="a" data-t="2.4"><rect x="89" y="650" width="600" height="80" rx="14" fill="{PANEL}" stroke="{GRN}" stroke-width="4"/>
<text x="389" y="703" text-anchor="middle" style="font:800 32px Inter" fill="{GRN}">TAP UNTIL PARALLELS LOCK</text></g>
<text x="24" y="742" style="font:400 18px Plex" fill="#7FA6C4">GAP EXAGGERATED FOR VISIBILITY</text>''')

R52 = dict(id="52", slug="Vise_Parallels_Seat_the_Part", scenes=[
 H52,
 dict(s=4.2, e=11.2, tag="METHOD  /  02", title="Tighten, then tap", tsize=76, sub="Parallels நகராத வரை.", ssize=50,
      svg=fig("SEATING THE PART · SCHEMATIC", "SOFT HAMMER", orange=True) + f'''
<g transform="translate(0 -230)">{vise(-6)}
<rect x="205" y="432" width="50" height="128" fill="#9DB9D0" stroke="{LINE}" stroke-width="2.5"/>
<rect x="525" y="432" width="50" height="128" fill="#9DB9D0" stroke="{LINE}" stroke-width="2.5"/>
<g class="move" data-t="0.9" data-d="0.6" data-dx="0" data-dy="8"><path d="M200 324L574 324V424H200Z" fill="{STEEL}" stroke="{LINE}" stroke-width="2.5"/></g>
<g class="move" data-t="0.3" data-d="0.6" data-dx="0" data-dy="40"><rect x="350" y="236" width="80" height="44" rx="8" fill="#C9A26B" stroke="{LINE}" stroke-width="2"/>
<rect x="384" y="190" width="12" height="46" fill="#C9A26B"/></g></g>
<g class="a" data-t="1.4">{box(40, 410, 214, 84, LINE, 2)}<text x="147" y="447" text-anchor="middle" style="font:700 24px Inter" fill="#fff">1 TIGHTEN</text>
<text x="147" y="480" text-anchor="middle" style="font:600 20px Plex" fill="#BFD6E8">VISE JAWS</text></g>
<g class="a" data-t="1.6">{box(282, 410, 214, 84, OR, 3)}<text x="389" y="447" text-anchor="middle" style="font:700 24px Inter" fill="{OR}">2 TAP TOP</text>
<text x="389" y="480" text-anchor="middle" style="font:600 20px Plex" fill="#BFD6E8">OF THE PART</text></g>
<g class="a" data-t="1.8">{box(524, 410, 214, 84, GRN, 3)}<text x="631" y="447" text-anchor="middle" style="font:700 24px Inter" fill="{GRN}">3 TRY BY HAND</text>
<text x="631" y="480" text-anchor="middle" style="font:600 20px Plex" fill="#BFD6E8">MACHINE STOPPED</text></g>''',
      body="Jaws-ஐ இறுக்கிய பின், soft hammer-ஆல் part மேல் தட்டுங்கள் – parallels கையால் நகராத வரை.", body_t=2.0),
 dict(s=11.2, e=17.0, tag="CHECK  /  03", title="Try both parallels", tsize=76, sub="ஒன்று நகர்ந்தாலும் தவறு.", ssize=50,
      svg=fig("MACHINE STOPPED · BEFORE CYCLE START", "OD1644", orange=True) + f'''
<g class="a" data-t="0.2">{box(40, 70, 338, 200, RED, 3)}<text x="209" y="118" text-anchor="middle" style="font:800 28px Inter" fill="{RED}">ONE MOVES</text>
<text x="209" y="166" text-anchor="middle" style="font:600 22px Plex" fill="#BFD6E8">PART NOT SEATED</text>
<text x="209" y="206" text-anchor="middle" style="font:600 22px Plex" fill="#BFD6E8">→ TAP AGAIN</text></g>{cross(330, 240, 0.4)}
<g class="a" data-t="0.7">{box(400, 70, 338, 200, GRN, 3)}<text x="569" y="118" text-anchor="middle" style="font:800 28px Inter" fill="{GRN}">BOTH LOCKED</text>
<text x="569" y="166" text-anchor="middle" style="font:600 22px Plex" fill="#BFD6E8">PART SEATED</text>
<text x="569" y="206" text-anchor="middle" style="font:600 22px Plex" fill="#BFD6E8">→ SEATING CHECK PASSED</text></g>{tick(690, 240, 0.9)}
<g class="a" data-t="1.2">{box(40, 300, 698, 120, OR, 3)}<text x="389" y="350" text-anchor="middle" style="font:800 28px Inter" fill="{OR}">AFTER IT IS SET:</text>
<text x="389" y="394" text-anchor="middle" style="font:600 24px Plex" fill="#fff">MORE TIGHTENING CAN LIFT THE PART</text></g>
<text class="a" data-t="1.4" x="389" y="455" text-anchor="middle" style="font:700 21px Plex" fill="{OR}">SEATING = ONE CHECK · CLAMP FORCE + SETUP CHECKS TOO</text>
<text class="m a" data-t="1.4" x="389" y="495" text-anchor="middle" style="font-size:20px">US ARMY OD1644 · KURT D688 MANUAL p.4–5</text>''',
      body="Seat ஆன பின் மேலும் இறுக்கினால் part parallels-ல் இருந்து மேலே எழலாம்.", body_t=1.6),
 dict(s=17.0, e=22.8, tag="SETUP  /  04", title="Three setup rules", tsize=76, sub="Kurt + OD1644", ssize=50,
      svg=fig("BEFORE YOU CLAMP") + '<path d="M30 190H748M30 330H748" stroke="#2E5878" stroke-width="2"/>'
          + checkrow(115, 1, "SAME-SIZE PAIR", "இரண்டு parallels ஒரே அளவு", 0.2)
          + checkrow(255, 2, "ONLY AS HIGH AS NEEDED", "Part அடி ≤ jaw top (Kurt)", 0.7)
          + checkrow(395, 3, "PART IN THE CENTRE", "Jaws-ன் நடுவில் வையுங்கள்", 1.2),
      body="அதிக உயரமான parallels jaw-ன் பிடிப்பைக் குறைக்கும் (OD1644).", body_t=1.7),
 dict(s=22.8, e=28.2, tag="REMEMBER  /  05", title="Interview answer", tsize=72, sub="நகர்ந்தால் தவறு · lock = சரி", ssize=48,
      svg=fig("HOW TO ANSWER") + chip(40, 66, 214, "TIGHTEN", 0.1, "#fff") + chip(282, 66, 214, "TAP", 0.2, OR, OR)
          + chip(524, 66, 214, "TRY BY HAND", 0.3, GRN, GRN) + '''
<text class="w a" data-t="0.6" x="40" y="230" style="font-size:30px">"Parallels கையால் நகரவில்லை</text>
<text class="w a" data-t="0.6" x="40" y="276" style="font-size:30px"> என்றால்தான் part seat ஆனது."</text>
<text class="m a" data-t="1.0" x="40" y="450" style="font-size:22px">US ARMY OD1644 · KURT VISE MANUAL · SCHEMATIC</text>''',
      cta=True, cta_t=1.6, cta_icon="send", cta_text=SEND),
])


# =====================================================================================================
# REEL 53: Position tolerance frame ⌖ Ø0.1 | A | B | C. Target ~28 s. CTA: SAVE.
# Hook format: (2) countdown quiz. Options considered:
#   "Ø0.1 = ±0.1?" (countdown quiz: 3-2-1 with three offsets 0.1 / 0.05 / 0.2; chosen: specific value, answered in scene 2,
#       echoed in scene 5)
#   "±0.05 box = Ø0.1?" (wrong vs right) / "Position frame-ஐப் படியுங்கள்" (interview question)
# Sources (read 1 Dec 2026):
#   Carl Zeiss IMT poster "Form and position tolerances ISO 1101" (qualityforum.zeiss.com/migration/images/
#     4532_bd432b9cef60c6e9be29e9e650cb09b6.pdf): "If the Ø symbol precedes the tolerance value, it means that the tolerance zone
#     is a cylinder. Without the Ø symbol, the tolerance only applies in the direction of the leader arrow." "If the order of two or
#     more datums is important, these datum letters must be placed in different boxes where the order from left to right
#     identifies the hierarchy and must be adhered to during the measurement. (See ISO 5459)" TEDs: "tolerance-less dimensions ...
#     identified through a squared frame." Position example: "The extracted median line shall be within a cylinder of diameter
#     0.05 mm whose axis is located at the theoretically exact position with respect to datum planes B and C and perpendicular to
#     datum plane A."
#   Zeiss GPS poster (qualityforum.zeiss.com/migration/images/164_b7bebd63b9157b13a3346b47708107dd.pdf): position with Ø sign:
#     zone limited by a cylinder of diameter t. ISO 1101:2017 preview §4.4: zone can be "the space within a cylinder".
#   Arithmetic: a Ø0.1 zone centred on the true position allows a radial offset of 0.1 / 2 = 0.05 in any direction, so
#     2 × √(ΔX² + ΔY²) ≤ 0.1. Example values are illustrative; the check is simplified to one cross-section (the requirement applies
#     along the whole extracted axis). No MMC modifier. Offsets EXAGGERATED FOR VISIBILITY in the drawings.
def fcf(x, y, cells, t=0.0, h=70):
    """Feature control frame: cells = list of (text, width, colour)."""
    out, cx = [], x
    for txt, w, col in cells:
        out.append(f'<rect x="{cx}" y="{y}" width="{w}" height="{h}" fill="{PANEL}" stroke="{LINE}" stroke-width="3"/>'
                   f'<text x="{cx + w/2:.0f}" y="{y + h*0.68:.0f}" text-anchor="middle" style="font:800 36px Inter" fill="{col}">{esc(txt)}</text>')
        cx += w
    return f'<g class="a" data-t="{t:.2f}">' + "".join(out) + '</g>'


FRAME = [("⌖", 90, "#fff"), ("Ø0.1", 170, OR), ("A", 80, "#fff"), ("B", 80, "#fff"), ("C", 80, "#fff")]

H53 = dict(hook="Ø0.1 = ±0.1?", hsize=100, hook2="3…2…1 · எவ்வளவு நகரலாம்?", h2size=50, s=0, e=4.2, svg=f'''
<text class="fig" x="24" y="44">POSITION · QUICK CHECK</text><text class="fig" x="754" y="44" text-anchor="end" style="fill:{OR}">ISO 1101</text>
{fcf(139, 80, FRAME)}
<circle class="until" data-end="3.0" cx="389" cy="320" r="80" fill="none" stroke="#2E5878" stroke-width="14"/>
<circle class="draw" data-t="0" data-d="3.0" data-lin="1" data-hide="1" pathLength="1" cx="389" cy="320" r="80" fill="none" stroke="{OR}" stroke-width="14" transform="rotate(-90 389 320)"/>
<text class="count" data-t="0" data-n="3" x="389" y="352" text-anchor="middle" style="font:800 88px Inter" fill="#fff">3</text>
<text x="389" y="470" text-anchor="middle" style="font:600 28px Inter" fill="#9FC3DD">MAX AXIS OFFSET FROM TRUE POSITION</text>
<g style="font:700 44px Inter" fill="#fff">
<rect x="40" y="500" width="210" height="120" rx="18" fill="#123A57" stroke="{LINE}" stroke-width="3"/><text x="145" y="576" text-anchor="middle">0.1</text>
<rect x="284" y="500" width="210" height="120" rx="18" fill="#123A57" stroke="{LINE}" stroke-width="3"/><text x="389" y="576" text-anchor="middle">0.05</text>
<rect x="528" y="500" width="210" height="120" rx="18" fill="#123A57" stroke="{LINE}" stroke-width="3"/><text x="633" y="576" text-anchor="middle">0.2</text></g>
<text x="389" y="700" text-anchor="middle" style="font:600 30px Inter" fill="#9FC3DD">mm · ANSWER IN THIS REEL</text>''')

R53 = dict(id="53", slug="Position_Tolerance_Frame", scenes=[
 H53,
 dict(s=4.2, e=11.2, tag="ANSWER  /  02", title="0.05 any direction", tsize=72, sub="Ø0.1 = cylinder zone", ssize=50,
      svg=fig("TOP VIEW · SCHEMATIC", "ZONE EXAGGERATED", orange=True) + f'''
{fcf(139, 66, FRAME, 0.1, 60)}
<text class="a" data-t="0.3" x="184" y="160" text-anchor="middle" style="font:600 18px Plex" fill="#BFD6E8">POSITION</text>
<text class="a" data-t="0.3" x="314" y="160" text-anchor="middle" style="font:600 18px Plex" fill="{OR}">Ø ZONE</text>
<text class="a" data-t="0.3" x="519" y="160" text-anchor="middle" style="font:600 18px Plex" fill="#BFD6E8">DATUMS 1st → 3rd</text>
<circle class="a" data-t="0.6" cx="389" cy="320" r="110" fill="#123A57" stroke="{OR}" stroke-width="4"/>
<path class="a" data-t="0.6" d="M369 320H409M389 300V340" stroke="#fff" stroke-width="3"/>
<path class="draw" data-t="1.0" data-d="0.6" pathLength="1" d="M389 320L467 242" stroke="{OR}" stroke-width="4" marker-end="url(#ao)"/>
<text class="a" data-t="1.2" x="520" y="250" style="font:800 30px Inter" fill="{OR}">r = 0.05</text>
<text class="a" data-t="1.3" x="389" y="470" text-anchor="middle" style="font:600 22px Plex" fill="#BFD6E8">TRUE POSITION = BOXED TEDs FROM A, B, C</text>''',
      body="Ø இருந்தால் zone ஒரு cylinder; hole axis அதற்குள் இருக்க வேண்டும்: 0.1 ÷ 2 = 0.05.", body_t=1.7),
 dict(s=11.2, e=17.0, tag="CHECK  /  03", title="±0.05 box ≠ Ø0.1", tsize=72, sub="X, Y சேர்த்துப் பாருங்கள்.", ssize=50,
      svg=fig("WORKED CHECK · mm", "EXAMPLE VALUES", orange=True) + f'''
<g class="a" data-t="0.1">{box(40, 66, 698, 70)}<text x="389" y="112" text-anchor="middle" class="mo" style="font-size:28px;fill:#fff">2 × √(ΔX² + ΔY²) ≤ 0.1</text></g>
<g class="a" data-t="0.5">{box(40, 160, 698, 120, GRN, 3)}<text x="66" y="206" style="font:700 26px Inter" fill="#fff">ΔX 0.03 · ΔY 0.03</text>
<text x="66" y="252" style="font:600 24px Plex" fill="#BFD6E8">2 × √(0.03² + 0.03²) ≈ 0.085</text></g>{tick(690, 220, 0.8)}
<g class="a" data-t="1.0">{box(40, 300, 698, 120, RED, 3)}<text x="66" y="346" style="font:700 26px Inter" fill="#fff">ΔX 0.04 · ΔY 0.04</text>
<text x="66" y="392" style="font:600 24px Plex" fill="#BFD6E8">2 × √(0.04² + 0.04²) ≈ 0.113</text></g>{cross(690, 360, 1.3)}
<text class="m a" data-t="1.5" x="389" y="470" text-anchor="middle" style="font-size:20px">EACH ≤ 0.05, BUT OUTSIDE THE Ø0.1 ZONE</text>''',
      body="ΔX, ΔY தனித்தனியாக 0.05-க்குள் இருந்தாலும் Ø0.1 zone-க்கு வெளியே போகலாம்.", body_t=1.7),
 dict(s=17.0, e=22.8, tag="READ  /  04", title="Read the frame", tsize=76, sub="மூன்று விதி.", ssize=50,
      svg=fig("ZEISS · ISO 1101 POSTER") + '<path d="M30 190H748M30 330H748" stroke="#2E5878" stroke-width="2"/>'
          + checkrow(115, 1, "A → B → C ORDER", "இடமிருந்து வலம் = முன்னுரிமை", 0.2)
          + checkrow(255, 2, "BOXED SIZE = TED", "Box அளவுக்கு tolerance இல்லை", 0.7)
          + checkrow(395, 3, "NO Ø = ARROW DIRECTION", "Ø இல்லை: leader திசையில் மட்டும்", 1.2),
      body="அளக்கும்போதும் datum வரிசையை அப்படியே பின்பற்ற வேண்டும்.", body_t=1.7),
 dict(s=22.8, e=28.2, tag="REMEMBER  /  05", title="Interview answer", tsize=72, sub="Ø0.1 ≠ ±0.1", ssize=50,
      svg=fig("HOW TO ANSWER") + chip(40, 66, 214, "Ø0.1 ZONE", 0.1, OR, OR) + chip(282, 66, 214, "r = 0.05", 0.2, GRN, GRN)
          + chip(524, 66, 214, "A → B → C", 0.3, "#fff") + '''
<text class="w a" data-t="0.6" x="40" y="230" style="font-size:30px">"Ø0.1: axis, true position-ல்</text>
<text class="w a" data-t="0.6" x="40" y="276" style="font-size:30px"> இருந்து 0.05 mm-க்குள்."</text>
<text class="m a" data-t="1.0" x="40" y="450" style="font-size:22px">ISO 1101 · ZEISS POSTER · SCHEMATIC</text>''',
      cta=True, cta_t=1.6),
])

REELS = [R52, R53]
