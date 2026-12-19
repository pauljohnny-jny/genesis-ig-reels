from gen import *


def box(x, y, w, h, stroke=LINE, sw=2, fill="#123A57", rx=12):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"/>'


def chip(x, y, w, lab, t, col="#fff", stroke=LINE):
    return (f'<g class="a" data-t="{t:.2f}">{box(x, y, w, 64, stroke, 3 if stroke != LINE else 2)}'
            f'<text x="{x + w/2:.0f}" y="{y + 43}" text-anchor="middle" style="font:700 24px Inter" fill="{col}">{esc(lab)}</text></g>')


# =====================================================================================================
# REEL 87: Gauge blocks before use – check the measuring faces for burrs with an optical flat (Order No.158-118);
# if burrs exist, remove them with a Ceraston (Order No.601645) or an Arkansas stone.
# Target 28.2 s. CTA: SAVE. Hook format: (4) verbatim interview question. Options considered:
#   "Gauge block burr: how to check?" (interview question; chosen: an optical flat is lowered onto a gauge block
#       whose measuring face carries a red burr at frame 1; "BURR?" pulses; answered in scene 2 at 4.2 s – optical flat
#       No.158-118, then Ceraston No.601645 or Arkansas stone; echoed in scene 5)
#   "Block knocked – still good?" (cold-open demo – rejected: Reel 85 used the cold-open on 20 Dec 09:00)
#   "Burr? Just use it ✗" (wrong vs right – rejected: Reel 88, the next slot, uses wrong vs right)
#   The source does not explain how the optical flat shows the burr (no fringe pattern is claimed) and gives no
#   burr size; the drawing is schematic. Reel 57 (block stacking) only mentions a burr check; this reel is how.
# Source (verified 19 Dec 2026; PDF fetched through the Composio workbench, 3490721 bytes, SHA-256
#   f1c5acf6fd2aa33f76423fc23b812ae7469df8f3427524ed7354fcf9034e0ced, same file as 14–18 Dec, text extracted):
#   Mitutoyo E12024 "Check Points for Measuring Instruments", Rectangular Gauge Blocks, printed p.22 (PDF p.26):
#     Before Use 2 "Clean the measuring faces of all gauge blocks in use ... (Cleaning paper : Order No.600006)."
#     Before Use 3 "Check if there are burrs on the measuring faces using an optical flat (Order No.158-118). (Photo 1)"
#     Before Use 4 "If burrs exist, remove them using a Ceraston (Order No.601645) or Arkansas stone. (Photo 2)"
#     During Use 1 "Handle gauge blocks with great care to avoid damage to the measuring surfaces due to impact with
#       each other or by being dropped (Fig. 1). Damage, such as burrs, will adversely affect the accuracy ..."
#     After Use 1 "Check for damage to the blocks and, if found, recondition them by the method described above.
#       If this is ineffective, arrange for replacement."
#     After Use 2 "After using steel gauge blocks, ... clean and then apply rust prevention treatment using a cloth
#       moistened with anti-corrosion oil (Order No.600001)."
def gblock(x, y, w=300, h=150, burr=True):
    """Schematic rectangular gauge block (side view) with the top measuring face; optional burr on the face."""
    b = (f'<path class="pulse" data-t="0.2" d="M{x + w*0.62:.0f} {y}l12 -22 12 22z" fill="{RED}" stroke="{RED}" stroke-width="2"/>'
         if burr else "")
    return f'''<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="6" fill="#B9C7D3" stroke="{LINE}" stroke-width="3"/>
<rect x="{x}" y="{y}" width="{w}" height="10" fill="#E6F0F7"/>
<text x="{x + w/2:.0f}" y="{y + h/2 + 14:.0f}" text-anchor="middle" style="font:700 34px Inter" fill="{PANEL}">25 mm</text>{b}'''


def oflat(x, y, w=360):
    """Schematic optical flat (thick glass disc, side view)."""
    return f'''<rect x="{x}" y="{y}" width="{w}" height="46" rx="10" fill="#9FD3F0" fill-opacity="0.55" stroke="#DFF3FF" stroke-width="3"/>
<text x="{x + w/2:.0f}" y="{y + 32}" text-anchor="middle" style="font:700 22px Inter" fill="{PANEL}">OPTICAL FLAT</text>'''


H87 = dict(hook="Gauge block burr: how to check?", hsize=50, hook2="Interview கேள்வி – பதில்?", h2size=40, s=0, e=4.2, svg=f'''
<text class="fig" x="24" y="44">GAUGE BLOCK · BEFORE USE</text><text class="fig" x="754" y="44" text-anchor="end" style="fill:{OR}">SCHEMATIC</text>
<g class="move" data-t="0" data-d="1.4" data-dy="150">{oflat(180, 160)}</g>
{gblock(210, 380)}
<g class="a" data-t="0.4"><text x="560" y="372" style="font:800 34px Inter" fill="{RED}">BURR?</text>
<path d="M556 360L420 372" stroke="{RED}" stroke-width="3" marker-end="url(#ar)"/></g>
<g class="a" data-t="1.0"><rect x="40" y="590" width="698" height="96" rx="16" fill="#123A57" stroke="{OR}" stroke-width="3"/>
<text x="389" y="652" text-anchor="middle" style="font:800 36px Inter" fill="{OR}">FIND IT? REMOVE IT?</text></g>
<g class="a blink" data-t="1.8"><text x="700" y="250" text-anchor="middle" style="font:800 80px Inter" fill="{OR}">?</text></g>''')

R87 = dict(id="87", slug="Gauge_Block_Burr_Optical_Flat", scenes=[
 H87,
 dict(s=4.2, e=11.2, tag="ANSWER  /  02", title="Optical flat", tsize=80, sub="Burr found → stone it off", ssize=46,
      svg=fig("BEFORE USE 3–4", "MITUTOYO E12024 p.22", orange=True) + code(40, 70, [
          [("1 CLEAN THE MEASURING FACES", "#E6F0F7")],
          [("2 CHECK: ", "#E6F0F7"), ("OPTICAL FLAT", GRN)],
          [("  (ORDER No.158-118)", "#9FC3DD")],
          [("3 BURR → ", OR), ("CERASTON / ARKANSAS", GRN)],
          [("  STONE (CERASTON No.601645)", "#9FC3DD")]], t0=0.2, dt=0.45, size=27, lh=56, w=698)
          + '<text class="m a" data-t="2.4" x="389" y="430" text-anchor="middle" style="font-size:26px">STILL DAMAGED AFTER RECONDITIONING → REPLACE</text>',
      body="Optical flat-ஆல் burr பாருங்கள்; இருந்தால் stone-ஆல் நீக்குங்கள்.", body_t=2.4),
 dict(s=11.2, e=17.0, tag="CHECK  /  03", title="Also check", tsize=84, sub="Mitutoyo E12024 p.22", ssize=48,
      svg=fig("DURING / AFTER USE", "CHECKS", orange=True) + f'''
{checkrow(100, 1, "No knocks, no drops", "மோதல், விழுதல் → burr வரலாம்", 0.2)}
{checkrow(230, 2, "Burr hurts accuracy", "Burr இருந்தால் அளவு தவறும்", 0.7)}
{checkrow(360, 3, "Steel block: anti-rust oil", "பயன்படுத்திய பின் சுத்தம் + oil", 1.2)}''',
      body="Block-களை ஒன்றோடொன்று மோத விடாதீர்கள்.", body_t=2.0),
 dict(s=17.0, e=22.8, tag="INTERVIEW  /  04", title="Burr on a block?", tsize=78, sub="Say it in one line", ssize=50,
      svg=fig("INTERVIEW ANSWER", "MITUTOYO E12024 p.22", orange=True) + code(40, 70, [
          [("Q: ", OR), ("HOW DO YOU CHECK A GAUGE", "#E6F0F7")],
          [("   ", OR), ("BLOCK FACE FOR BURRS?", "#E6F0F7")],
          [("A: ", GRN), ("OPTICAL FLAT; BURR → REMOVE", "#E6F0F7")],
          [("   ", GRN), ("WITH CERASTON / ARKANSAS STONE", "#E6F0F7")]], t0=0.2, dt=0.5, size=27, lh=60, w=698)
          + '<text class="m a" data-t="2.4" x="389" y="400" text-anchor="middle" style="font-size:26px">STACKING THE BLOCKS: REEL 57</text>',
      body="Interview-ல்: \"Optical flat-ஆல் check; burr-ஐ stone-ஆல் நீக்கு.\"", body_t=2.4),
 dict(s=22.8, e=28.2, tag="REMEMBER  /  05", title="Burr check?", tsize=84, sub="Optical flat, then stone", ssize=48,
      svg=fig("GAUGE BLOCKS") + chip(40, 66, 214, "OPTICAL FLAT", 0.1, OR, OR) + chip(282, 66, 214, "BURR ✗", 0.2, RED, RED)
          + chip(524, 66, 214, "STONE ✓", 0.3, GRN, GRN) + '''
<text class="w a" data-t="0.6" x="40" y="230" style="font-size:30px">"Measuring face-ல் burr உள்ளதா என</text>
<text class="w a" data-t="0.6" x="40" y="276" style="font-size:30px"> optical flat-ஆல் பாருங்கள்; இருந்தால்</text>
<text class="w a" data-t="0.6" x="40" y="322" style="font-size:30px"> Ceraston / Arkansas stone-ஆல் நீக்குங்கள்."</text>
<text class="m a" data-t="1.0" x="40" y="450" style="font-size:26px">MITUTOYO E12024 p.22 · SCHEMATIC</text>''',
      cta=True, cta_t=1.6),
])


# =====================================================================================================
# REEL 88: Thickness gauge storage – to prevent a flat contact point from wringing to the anvil, insert a piece of
# oiled paper between them before storage; do not lubricate the spindle.
# Target 28.2 s. CTA: SEND. Hook format: (3) wrong vs right. Options considered:
#   "Point resting on anvil ✗" (wrong vs right; chosen: the flat contact point lowers onto the anvil at frame 1,
#       red "MAY WRING (STICK) ✗" at 1.0 s, then the green oiled-paper fix "OILED PAPER BETWEEN ✓" at 2.2 s;
#       answered in the hook and scene 2; echoed in scene 5)
#   "Storing it: A or B?" (countdown quiz – rejected: Reel 86 used it on 20 Dec 19:30; Reel 78 used A/B storage)
#   "How do you store it?" (interview question – rejected: Reel 87, the slot before; kept as scene 4)
#   Different instrument from Reel 68 (micrometer storage, faces open). No paper size or oil type is given by the
#   source, so none is claimed. Schematic.
# Source (verified 19 Dec 2026; same PDF, text extracted):
#   Mitutoyo E12024 Thickness Gages, printed p.21 (PDF p.25):
#     After Use 3 "To prevent a flat contact point from wringing to the anvil, insert a piece of oiled paper between
#       them before storage. (Photo 2)"
#     After Use 2 "Do not lubricate the spindle."
#     After Use 1 "Check for damage to the indicator and, if found, arrange for repair or replacement. Clean the instrument."
#     After Use 4 "Store the instrument in a room free of excessive heat and moisture, also dust and oil mist."
#     Before Use 5 "Check that zero is indicated when the contact point and the anvil are in contact."
def tgauge(x, y, paper=False):
    """Schematic dial thickness gauge: dial on top, spindle down to a flat contact point over the anvil, C-frame."""
    pp = (f'<g class="a" data-t="2.2"><rect x="{x + 70}" y="{y + 404}" width="180" height="12" fill="#F2E3B3" stroke="{OR}" stroke-width="2"/></g>'
          if paper else "")
    return f'''<path d="M{x + 210} {y + 120}H{x + 330}V{y + 470}H{x + 230}" fill="none" stroke="#5F7E96" stroke-width="26" stroke-linejoin="round"/>
<circle cx="{x + 160}" cy="{y + 120}" r="104" fill="#5F7E96" stroke="{LINE}" stroke-width="3"/>
<circle cx="{x + 160}" cy="{y + 120}" r="86" fill="#F3F7FA" stroke="{LINE}" stroke-width="2"/>
<path d="M{x + 160} {y + 132}V{y + 52}" stroke="{RED}" stroke-width="5" stroke-linecap="round"/><circle cx="{x + 160}" cy="{y + 120}" r="8" fill="{PANEL}"/>
<rect x="{x + 145}" y="{y + 224}" width="30" height="70" fill="#8FA6B8" stroke="{LINE}" stroke-width="2"/>
<g class="move" data-t="0" data-d="0.9" data-dy="54"><rect x="{x + 152}" y="{y + 290}" width="16" height="60" fill="#E6F0F7" stroke="{LINE}" stroke-width="2"/>
<rect x="{x + 110}" y="{y + 344}" width="100" height="20" rx="3" fill="{GRN}" stroke="{LINE}" stroke-width="2"/></g>
{pp}<rect x="{x + 100}" y="{y + 418}" width="140" height="52" rx="4" fill="#B9C7D3" stroke="{LINE}" stroke-width="2"/>
<text x="{x + 170}" y="{y + 452}" text-anchor="middle" style="font:700 22px Inter" fill="{PANEL}">ANVIL</text>'''


H88 = dict(hook="Point resting on anvil ✗", hsize=58, hook2="இப்படியே store செய்யலாமா?", h2size=40, s=0, e=4.2, flash_t=1.0, svg=f'''
<text class="fig" x="24" y="44">THICKNESS GAUGE · STORAGE</text><text class="fig" x="754" y="44" text-anchor="end" style="fill:{OR}">SCHEMATIC</text>
{tgauge(20, 70)}
<g class="a" data-t="0.3"><text x="420" y="170" style="font:700 26px Inter" fill="{LAB}">FLAT CONTACT</text>
<text x="420" y="204" style="font:700 26px Inter" fill="{LAB}">POINT ON ANVIL</text></g>
<g class="a shake" data-t="1.0"><rect x="400" y="236" width="338" height="110" rx="16" fill="#3A1A1A" stroke="{RED}" stroke-width="3"/>
<text x="569" y="284" text-anchor="middle" style="font:800 32px Inter" fill="{RED}">MAY WRING</text>
<text x="569" y="326" text-anchor="middle" style="font:800 28px Inter" fill="{RED}">(STICK) ✗</text></g>
<g class="a" data-t="2.2"><rect x="400" y="380" width="338" height="110" rx="16" fill="#12361F" stroke="{GRN}" stroke-width="3"/>
<text x="569" y="428" text-anchor="middle" style="font:800 30px Inter" fill="{GRN}">OILED PAPER</text>
<text x="569" y="470" text-anchor="middle" style="font:800 28px Inter" fill="{GRN}">BETWEEN ✓</text></g>
<g class="a" data-t="2.6"><text x="389" y="640" text-anchor="middle" style="font:700 30px Inter" fill="#E6F0F7">STORE WITH OILED PAPER BETWEEN</text>
<text x="389" y="686" text-anchor="middle" style="font:700 30px Inter" fill="#E6F0F7">THE CONTACT POINT AND THE ANVIL</text></g>''')

R88 = dict(id="88", slug="Thickness_Gauge_Oiled_Paper_Storage", scenes=[
 H88,
 dict(s=4.2, e=11.2, tag="RIGHT WAY  /  02", title="Oiled paper", tsize=84, sub="Between point and anvil", ssize=48,
      svg=fig("AFTER USE 3", "MITUTOYO E12024 p.21", orange=True) + code(40, 70, [
          [("FLAT CONTACT POINT ON ANVIL", "#E6F0F7")],
          [("  → MAY ", "#E6F0F7"), ("WRING (STICK) ✗", RED)],
          [("BEFORE STORAGE: ", "#E6F0F7"), ("OILED PAPER", GRN)],
          [("  BETWEEN THEM ✓", GRN)]], t0=0.2, dt=0.5, size=27, lh=62, w=698)
          + '<text class="m a" data-t="2.2" x="389" y="400" text-anchor="middle" style="font-size:26px">PAPER SIZE / OIL TYPE: NOT GIVEN IN SOURCE</text>',
      body="Store செய்யும் முன் இடையில் oiled paper வையுங்கள்.", body_t=2.4),
 dict(s=11.2, e=17.0, tag="CHECK  /  03", title="Also check", tsize=84, sub="Mitutoyo E12024 p.21", ssize=48,
      svg=fig("AFTER USE", "CHECKS", orange=True) + f'''
{checkrow(100, 1, "Do not oil the spindle", "Spindle-க்கு oil போடக்கூடாது", 0.2)}
{checkrow(230, 2, "Check damage, clean", "Damage இருந்தால் repair / replace", 0.7)}
{checkrow(360, 3, "Dry, clean room", "வெப்பம், ஈரம், dust, oil mist இல்லை", 1.2)}''',
      body="Paper-க்கு மட்டும் oil; spindle-க்கு oil இல்லை.", body_t=2.0),
 dict(s=17.0, e=22.8, tag="INTERVIEW  /  04", title="Storing it?", tsize=84, sub="Say it in one line", ssize=50,
      svg=fig("INTERVIEW ANSWER", "MITUTOYO E12024 p.21", orange=True) + code(40, 70, [
          [("Q: ", OR), ("HOW DO YOU STORE A", "#E6F0F7")],
          [("   ", OR), ("THICKNESS GAUGE?", "#E6F0F7")],
          [("A: ", GRN), ("OILED PAPER BETWEEN THE FLAT", "#E6F0F7")],
          [("   ", GRN), ("POINT AND ANVIL – NO WRINGING", "#E6F0F7")]], t0=0.2, dt=0.5, size=27, lh=60, w=698)
          + '<text class="m a" data-t="2.4" x="389" y="400" text-anchor="middle" style="font-size:26px">MICROMETER STORAGE: REEL 68</text>',
      body="Interview-ல்: \"இடையில் oiled paper – ஒட்டிக்கொள்ளாது.\"", body_t=2.4),
 dict(s=22.8, e=28.2, tag="REMEMBER  /  05", title="Wrong vs right", tsize=80, sub="Paper between, not touching", ssize=46,
      svg=fig("THICKNESS GAUGE") + chip(40, 66, 214, "ON ANVIL ✗", 0.1, RED, RED) + chip(282, 66, 214, "OILED PAPER ✓", 0.2, GRN, GRN)
          + chip(524, 66, 214, "NO SPINDLE OIL", 0.3, OR, OR) + '''
<text class="w a" data-t="0.6" x="40" y="230" style="font-size:30px">"Flat contact point anvil-ல்</text>
<text class="w a" data-t="0.6" x="40" y="276" style="font-size:30px"> ஒட்டிக்கொள்ளாமல் இருக்க, store செய்யும்</text>
<text class="w a" data-t="0.6" x="40" y="322" style="font-size:30px"> முன் இடையில் oiled paper வையுங்கள்."</text>
<text class="m a" data-t="1.0" x="40" y="450" style="font-size:26px">MITUTOYO E12024 p.21 · SCHEMATIC</text>''',
      cta=True, cta_t=1.6, cta_icon="send", cta_text="நண்பருக்கு அனுப்புங்கள்."),
])

REELS = [R87, R88]
