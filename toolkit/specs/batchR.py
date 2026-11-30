from gen import *

SEND = "நண்பருக்கு அனுப்புங்கள்."


def box(x, y, w, h, stroke=LINE, sw=2, fill="#123A57", rx=12):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"/>'


def chip(x, y, w, lab, t, col="#fff", stroke=LINE):
    return (f'<g class="a" data-t="{t:.2f}">{box(x, y, w, 64, stroke, 3 if stroke != LINE else 2)}'
            f'<text x="{x + w/2:.0f}" y="{y + 43}" text-anchor="middle" style="font:700 26px Inter" fill="{col}">{esc(lab)}</text></g>')


def rule_row(y, sym, verdict, rule, col, t):
    return (f'<g class="a" data-t="{t:.2f}">{box(40, y, 698, 100, col, 3)}'
            f'<text x="80" y="{y + 68}" text-anchor="middle" style="font:800 52px Inter" fill="{col}">{sym}</text>'
            f'<text x="150" y="{y + 46}" style="font:800 30px Inter" fill="#fff">{esc(verdict)}</text>'
            f'<text x="150" y="{y + 82}" style="font:600 22px Plex" fill="#BFD6E8">{esc(rule)}</text></g>')


# =====================================================================================================
# REEL 50: ER collet – insert the shank at least 2/3 of the collet bore length. Target ~28 s. CTA: SEND.
# Hook format: (1) cold-open demo. Options considered:
#   "Shank 1/3 உள்ளே?" (cold-open: a shank slides only a third into the collet bore and the empty rest of the bore is flagged, from frame 1;
#       chosen: shows the mistake with a specific fraction, answered in scene 2 and echoed in scene 5)
#   "2/3 or full?" (countdown quiz) / "Collet-ல் shank எவ்வளவு?" (interview question)
# Sources (read 30 Nov 2026):
#   REGO-FIX ER catalogue COL1125 01/2015 p.3 "Collets ER and ER-UP Assembling Instructions": "Insert groove of collet into
#     eccentric ring of the clamping nut at the mark on the bottom of the nut. Push collet in the direction of the arrow until it
#     clicks in place. Screw nut with collet onto toolholder. We recommend tightening the clamping nuts with a torque wrench."
#     "Never clamp oversized tool shanks! Example: Never use a Ø 12–11 mm collet to clamp a Ø 12.2 mm shank. Rather, use the next
#     bigger collet (Ø 12.5–11.5 mm or 13–12 mm collet). Insert tool to the full length of the collet for best results if
#     possible. However, never insert the tool less than 2/3 of the collet bore length. Improper tool insertion can permanently
#     deform the collet and will result in poor runout."
#   REGO-FIX US ER collet page (us.rego-fix.com/en/products/collets/standard?system=ER), "Expert advice": same 2/3 rule and the
#     same Ø12.2 / 12–11 example.
#   The 30 mm bore length is an EXAMPLE for the arithmetic, not a catalogue value: check the bore length of your collet size.
#   Hook drawing is schematic, not to scale; it marks the empty bore as a deformation risk (REGO-FIX wording: 'permanently deform').
def collet(x, y, L=420, h=150):
    """Side section of a collet bore (schematic): two jaws with slits, bore length L from x to x+L."""
    return (f'<path d="M{x} {y}L{x + L} {y + 14}V{y + 44}L{x} {y + 50}Z" fill="#6C93B4" stroke="{LINE}" stroke-width="2.5"/>'
            f'<path d="M{x} {y + h}L{x + L} {y + h - 14}V{y + h - 44}L{x} {y + h - 50}Z" fill="#6C93B4" stroke="{LINE}" stroke-width="2.5"/>'
            + "".join(f'<path d="M{x + k} {y + 6}V{y + 40}M{x + k} {y + h - 6}V{y + h - 40}" stroke="{PANEL}" stroke-width="3"/>'
                      for k in (90, 190, 290)))


H50 = dict(hook="Shank 1/3 உள்ளே?", hsize=80, hook2="Collet deform ஆகலாம்!", h2size=56, s=0, e=4.2, flash_t=1.6, svg=f'''
<text class="fig" x="24" y="44">ER COLLET · SECTION · SCHEMATIC</text><text class="fig" x="754" y="44" text-anchor="end" style="fill:{OR}">REGO-FIX</text>
<text x="389" y="150" text-anchor="middle" style="font:800 34px Inter" fill="{RED}">WRONG: ONLY 1/3 INSIDE</text>
<g class="shake" data-t="1.6">
{collet(200, 230)}
<g class="move" data-t="0" data-d="1.5" data-dx="160"><rect x="-20" y="282" width="200" height="46" fill="#9DB9D0" stroke="{LINE}" stroke-width="2.5"/></g>
</g>
<rect class="a" data-t="1.7" x="344" y="278" width="270" height="54" rx="6" fill="none" stroke="{RED}" stroke-width="4" stroke-dasharray="10 8"/>
<text class="a" data-t="1.8" x="479" y="200" text-anchor="middle" style="font:700 24px Plex" fill="{RED}">EMPTY BORE: DEFORM RISK</text>
<path d="M200 470H620" stroke="{OR}" stroke-width="3" marker-start="url(#ao)" marker-end="url(#ao)"/>
<text x="410" y="510" text-anchor="middle" style="font:600 24px Plex" fill="#BFD6E8">COLLET BORE LENGTH</text>
<path class="a" data-t="1.5" d="M200 440H340" stroke="{RED}" stroke-width="8"/>
<text class="a" data-t="1.5" x="270" y="425" text-anchor="middle" style="font:800 26px Inter" fill="{RED}">1/3</text>
<g class="a" data-t="2.4"><rect x="139" y="560" width="500" height="96" rx="14" fill="{PANEL}" stroke="{GRN}" stroke-width="4"/>
<text x="389" y="622" text-anchor="middle" style="font:800 38px Inter" fill="{GRN}">MIN 2/3 · FULL = BEST</text></g>
<text x="24" y="742" style="font:400 18px Plex" fill="#7FA6C4">SCHEMATIC · NOT TO SCALE</text>''')

R50 = dict(id="50", slug="ER_Collet_Two_Thirds_Insertion", scenes=[
 H50,
 dict(s=4.2, e=11.2, tag="RULE  /  02", title="Min 2/3 of bore", tsize=80, sub="முடிந்தால் முழு நீளம்.", ssize=50,
      svg=fig("ER COLLET · SCHEMATIC", "REGO-FIX CATALOGUE", orange=True) + f'''
<g transform="translate(-60 -60)">{collet(160, 160, 520, 150)}</g>
<rect x="100" y="152" width="520" height="46" fill="#2E5878" opacity="0.6"/>
<rect class="grow" data-t="0.3" data-d="1.6" data-w="520" x="100" y="152" width="0" height="46" fill="#9DB9D0" stroke="{LINE}" stroke-width="2"/>
<path d="M100 290H620" stroke="#BFD6E8" stroke-width="3" marker-start="url(#aw)" marker-end="url(#aw)"/>
<text x="360" y="330" text-anchor="middle" style="font:600 22px Plex" fill="#BFD6E8">BORE LENGTH = 1</text>
<path d="M447 270V310" stroke="{OR}" stroke-width="4"/><text x="447" y="262" text-anchor="middle" style="font:800 24px Inter" fill="{OR}">2/3</text>
<g class="a" data-t="1.2">{box(40, 370, 330, 110, GRN, 3)}<text x="205" y="418" text-anchor="middle" style="font:800 30px Inter" fill="{GRN}">FULL LENGTH</text>
<text x="205" y="456" text-anchor="middle" style="font:600 22px Plex" fill="#BFD6E8">BEST RESULT</text></g>
<g class="a" data-t="1.6">{box(408, 370, 330, 110, OR, 3)}<text x="573" y="418" text-anchor="middle" style="font:800 30px Inter" fill="{OR}">NEVER &lt; 2/3</text>
<text x="573" y="456" text-anchor="middle" style="font:600 22px Plex" fill="#BFD6E8">OF BORE LENGTH</text></g>''',
      body="REGO-FIX: shank-ஐ collet முழு நீளம் நுழைப்பது சிறந்தது; 2/3-க்குக் குறைவு கூடாது.", body_t=1.9),
 dict(s=11.2, e=17.0, tag="EXAMPLE  /  03", title="30 × 2/3 = 20", tsize=80, sub="Bore 30 mm (example)", ssize=50,
      svg=fig("WORKED EXAMPLE · mm", "CHECK YOUR COLLET", orange=True) + f'''
<g class="a" data-t="0.2">{box(40, 70, 698, 84)}<text x="66" y="124" style="font:600 26px Plex" fill="#BFD6E8">BORE LENGTH (EXAMPLE)</text>
<text x="712" y="126" text-anchor="end" style="font:800 36px Inter" fill="#fff">30</text></g>
<g class="a" data-t="0.6">{box(40, 172, 698, 84, OR, 3)}<text x="66" y="226" style="font:600 26px Plex" fill="#BFD6E8">MIN = 30 × 2/3</text>
<text x="712" y="228" text-anchor="end" style="font:800 36px Inter" fill="{OR}">20</text></g>
<g class="a" data-t="1.0">{box(40, 276, 338, 96, GRN, 3)}<text x="66" y="336" style="font:700 28px Inter" fill="#fff">SHANK IN 26</text></g>
{tick(330, 324, 1.1)}
<g class="a" data-t="1.3">{box(400, 276, 338, 96, RED, 3)}<text x="426" y="336" style="font:700 28px Inter" fill="#fff">SHANK IN 10</text></g>
{cross(690, 324, 1.4)}
<text class="m a" data-t="1.6" x="389" y="430" text-anchor="middle" style="font-size:20px">LESS THAN 2/3: COLLET CAN DEFORM PERMANENTLY</text>
<text class="m a" data-t="1.6" x="389" y="462" text-anchor="middle" style="font-size:20px">→ POOR RUNOUT (REGO-FIX)</text>''',
      body="குறைவாக நுழைத்தால் collet நிரந்தரமாக deform ஆகி, runout மோசமாகும்.", body_t=1.8),
 dict(s=17.0, e=22.8, tag="CHECK  /  04", title="Three checks", tsize=80, sub="REGO-FIX assembly-படி.", ssize=50,
      svg=fig("BEFORE YOU TIGHTEN") + '<path d="M30 190H748M30 330H748" stroke="#2E5878" stroke-width="2"/>'
          + checkrow(115, 1, "COLLET CLICKS INTO NUT", "முதலில் nut-ல் click ஆகும் வரை", 0.2)
          + checkrow(255, 2, "THEN NUT ON HOLDER", "பிறகு holder-ல் screw செய்யுங்கள்", 0.7)
          + checkrow(395, 3, "NO OVERSIZE SHANK", "Ø12.2-க்கு 12–11 collet வேண்டாம்", 1.2),
      body="Nut-ஐ torque wrench-ஆல் இறுக்க REGO-FIX பரிந்துரைக்கிறது.", body_t=1.7),
 dict(s=22.8, e=28.2, tag="REMEMBER  /  05", title="Interview answer", tsize=72, sub="1/3 தவறு · 2/3+ சரி", ssize=50,
      svg=fig("HOW TO ANSWER") + chip(40, 66, 330, "MIN 2/3 BORE", 0.1, OR, OR) + chip(408, 66, 330, "FULL = BEST", 0.3, GRN, GRN) + '''
<text class="w a" data-t="0.6" x="40" y="230" style="font-size:30px">"Shank-ஐ முடிந்தவரை முழுதாக,</text>
<text class="w a" data-t="0.6" x="40" y="276" style="font-size:30px"> குறைந்தது bore-ன் 2/3 நுழைப்பேன்."</text>
<text class="mo a" data-t="1.0" x="40" y="370" style="font-size:30px">30 mm × 2/3 = 20 mm (example)</text>
<text class="m a" data-t="1.2" x="40" y="450" style="font-size:22px">REGO-FIX ER CATALOGUE · SCHEMATIC</text>''',
      cta=True, cta_t=1.6, cta_icon="send", cta_text=SEND),
])


# =====================================================================================================
# REEL 51: ISO 13715 edge symbol: + passing permitted, − undercut required, ± only with a size. Target ~28 s. CTA: SAVE.
# Hook format: (3) wrong vs right. Options considered:
#   "−0.3 = burr OK?" (wrong vs right: the wrong reading – a burr left on a −0.3 edge – shown first, then the right one;
#       chosen: specific code, answered in scene 3 and echoed in scene 5)
#   "+, − or ±?" (countdown quiz) / "Edge symbol −0.3 என்றால்?" (interview question)
# Source (read 30 Nov 2026): ISO 13715:2017 (third edition) preview, sis.se copy via qualityforum.zeiss.com:
#   3.2 undercut: "deviation inside the ideal geometrical shape of an edge"; 3.3 passing: "deviation outside the ideal geometrical
#   shape of an edge"; Note 2: "A burr or a flash ... can be considered to be a special case of external passing."
#   4.2: "The symbol element + (plus) indicates permitted excess material, i.e. passing. The symbol element – (minus) indicates
#   required material removal, i.e. undercut. The symbol element ± ... an undercut or a passing. This can only be used with an
#   indication of size." Table 1: + passing permitted / undercut not permitted; − passing not permitted / undercut required (both
#   external and internal edges); ± both permitted, only with a size.
#   4.3: "When a single limit for the size of an edge is specified with a positive value, the second limit deviation is the value
#   zero; undercut is not permitted." "... with a negative value, the second limit deviation is the value zero; passing is not
#   permitted."
#   The edge symbol itself is drawn schematically (boxed sign + value); edge sizes are EXAGGERATED FOR VISIBILITY.
def edge(x, y, col=STEEL):
    """External edge of a block (top-right corner at x, y), schematic."""
    return f'<path d="M{x - 230} {y}H{x}V{y + 230}H{x - 230}Z" fill="{col}" stroke="{LINE}" stroke-width="2.5"/>'


def sym(x, y, s, col=OR, w=150):
    return (f'<rect x="{x}" y="{y}" width="{w}" height="64" rx="8" fill="{PANEL}" stroke="{col}" stroke-width="3"/>'
            f'<text x="{x + w/2:.0f}" y="{y + 45}" text-anchor="middle" style="font:800 34px Inter" fill="{col}">{esc(s)}</text>')


H51 = dict(hook="−0.3 = burr OK?", hsize=96, hook2="இல்லை – burr கூடாது!", h2size=56, s=0, e=4.2, svg=f'''
<text class="fig" x="24" y="44">EXTERNAL EDGE · SCHEMATIC</text><text class="fig" x="754" y="44" text-anchor="end" style="fill:{OR}">ISO 13715</text>
<text x="200" y="110" text-anchor="middle" style="font:800 34px Inter" fill="{RED}">WRONG</text>
<text x="580" y="110" text-anchor="middle" style="font:800 34px Inter" fill="{GRN}">RIGHT</text>
<path d="M389 80V640" stroke="#2E5878" stroke-width="2"/>
{sym(100, 140, "EDGE −0.3", OR, 200)}{sym(465, 140, "EDGE −0.3", OR, 200)}
{edge(300, 300)}
<path class="draw" data-t="0" data-d="1.2" pathLength="1" d="M300 300L332 264L338 296L366 282L300 334" fill="#9DB9D0" stroke="{RED}" stroke-width="4"/>
<text class="a" data-t="1.2" x="200" y="580" text-anchor="middle" style="font:700 26px Inter" fill="{RED}">BURR LEFT ON</text>
{cross(330, 232, 1.3)}
<path d="M450 300H650L680 330V530H450Z" fill="{STEEL}" stroke="{LINE}" stroke-width="2.5"/>
<path class="a" data-t="1.8" d="M650 300H680V330" stroke="{OR}" stroke-width="3" stroke-dasharray="6 6" fill="none"/>
<text class="a" data-t="2.2" x="565" y="580" text-anchor="middle" style="font:700 26px Inter" fill="{GRN}">UNDERCUT 0…0.3</text>
{tick(720, 250, 2.3)}
<text class="a" data-t="2.6" x="389" y="680" text-anchor="middle" style="font:700 28px Inter" fill="#fff">− = MATERIAL REMOVED</text>
<text x="24" y="742" style="font:400 18px Plex" fill="#7FA6C4">EDGE SIZE EXAGGERATED FOR VISIBILITY</text>''')

R51 = dict(id="51", slug="ISO13715_Edge_Symbol", scenes=[
 H51,
 dict(s=4.2, e=11.2, tag="SYMBOLS  /  02", title="+  −  ±", tsize=88, sub="ISO 13715 Table 1", ssize=50,
      svg=fig("EDGES OF UNDEFINED SHAPE", "ISO 13715:2017", orange=True)
          + rule_row(70, "+", "PASSING PERMITTED", "UNDERCUT NOT PERMITTED", OR, 0.2)
          + rule_row(190, "−", "UNDERCUT REQUIRED", "PASSING NOT PERMITTED", GRN, 0.6)
          + rule_row(310, "±", "EITHER IS PERMITTED", "ONLY WITH A SIZE", "#9FC3DD", 1.0)
          + '<text class="m a" data-t="1.3" x="389" y="470" text-anchor="middle" style="font-size:20px">BURR = EXTERNAL PASSING</text>',
      body="+ = கூடுதல் material அனுமதி (passing); − = material நீக்கம் தேவை (undercut).", body_t=1.7),
 dict(s=11.2, e=17.0, tag="READ  /  03", title="−0.3 vs +0.3", tsize=80, sub="மறு limit = 0", ssize=50,
      svg=fig("SINGLE LIMIT · mm", "ISO 13715 §4.3", orange=True) + f'''
<g class="a" data-t="0.2">{box(40, 70, 698, 150, GRN, 3)}{sym(64, 98, "−0.3", GRN, 140)}
<text x="230" y="130" style="font:800 30px Inter" fill="#fff">UNDERCUT 0 TO 0.3</text>
<text x="230" y="176" style="font:600 22px Plex" fill="#BFD6E8">BURR / PASSING NOT PERMITTED</text></g>
<g class="a" data-t="0.8">{box(40, 244, 698, 150, OR, 3)}{sym(64, 272, "+0.3", OR, 140)}
<text x="230" y="304" style="font:800 30px Inter" fill="#fff">PASSING 0 TO 0.3</text>
<text x="230" y="350" style="font:600 22px Plex" fill="#BFD6E8">UNDERCUT NOT PERMITTED</text></g>
<text class="m a" data-t="1.3" x="389" y="450" text-anchor="middle" style="font-size:20px">EXTERNAL OR INTERNAL EDGE: SAME SIGN RULE</text>''',
      body="ஒரே value கொடுத்தால் மறு limit 0: −0.3-ல் burr அனுமதி இல்லை.", body_t=1.7),
 dict(s=17.0, e=22.8, tag="CHECK  /  04", title="Read the edge", tsize=80, sub="மூன்று check.", ssize=50,
      svg=fig("ON THE DRAWING") + '<path d="M30 190H748M30 330H748" stroke="#2E5878" stroke-width="2"/>'
          + checkrow(115, 1, "SIGN: + − ±", "Passing-ஆ, undercut-ஆ?", 0.2)
          + checkrow(255, 2, "SIZE IN mm", "Sign-க்குப் பிறகு உள்ள value", 0.7)
          + checkrow(395, 3, "WHICH EDGE?", "External அல்லது internal", 1.2),
      body="−0.3 edge-ல் burr-ஐ நீக்கி, undercut-ஐ 0.3 mm-க்குள் வையுங்கள்.", body_t=1.7),
 dict(s=22.8, e=28.2, tag="REMEMBER  /  05", title="Interview answer", tsize=72, sub="−0.3: burr கூடாது", ssize=50,
      svg=fig("HOW TO ANSWER") + chip(40, 66, 214, "+ PASSING", 0.1, OR, OR) + chip(282, 66, 214, "− UNDERCUT", 0.2, GRN, GRN)
          + chip(524, 66, 214, "± + SIZE", 0.3, "#9FC3DD", "#9FC3DD") + '''
<text class="w a" data-t="0.6" x="40" y="230" style="font-size:30px">"−0.3 என்றால் burr இல்லை;</text>
<text class="w a" data-t="0.6" x="40" y="276" style="font-size:30px"> undercut 0.3 mm வரை."</text>
<text class="m a" data-t="1.0" x="40" y="450" style="font-size:22px">ISO 13715:2017 · SCHEMATIC</text>''',
      cta=True, cta_t=1.6),
])

REELS = [R50, R51]
