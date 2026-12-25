from gen import *


def box(x, y, w, h, stroke=LINE, sw=2, fill="#123A57", rx=12):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"/>'


def chip(x, y, w, lab, t, col="#fff", stroke=LINE):
    return (f'<g class="a" data-t="{t:.2f}">{box(x, y, w, 64, stroke, 3 if stroke != LINE else 2)}'
            f'<text x="{x + w/2:.0f}" y="{y + 43}" text-anchor="middle" style="font:700 24px Inter" fill="{col}">{esc(lab)}</text></g>')


# =====================================================================================================
# REEL 81: Bore gauge (small holes) – if contamination is suspected inside the measuring section: remove the contact
# point with the special spanner, clean it by dipping into an alcohol solution, dry completely, apply a thin layer of
# micrometer oil (Order No. 207000) to the contact point.
# Target 28.2 s. CTA: SAVE. Hook format: (1) cold-open demo. Options considered:
#   "Dirt inside: just wipe it?" (cold-open demo; chosen: a cloth already wiping the outside of the gauge head at
#       frame 1 while particles stay visible inside the measuring section (exaggerated), red "WIPE ONLY?" at 1.0 s;
#       answered in scene 2 at 4.2 s – remove with the special spanner, alcohol dip, dry, thin oil; echoed in scene 5)
#   "Spanner, alcohol, oil: order? 3-2-1" (countdown quiz – rejected: Reel 82 the next slot is the countdown)
#   "Dirt inside the gauge – what now?" (interview question – rejected: Reel 79 used it on 17 Dec; kept as scene 4)
#   The source gives no solution strength, soak time or oil amount beyond "thin layer", so none is claimed.
# Source (verified 16 Dec 2026; PDF downloaded through the Composio workbench, 3490721 bytes, SHA-256
#   f1c5acf6fd2aa33f76423fc23b812ae7469df8f3427524ed7354fcf9034e0ced, text extracted):
#   Mitutoyo E12024 "Check Points for Measuring Instruments" (mitutoyo.com/Images/E12024_Check_Points_for_Measuring_
#     Instruments.pdf), printed p.7 (PDF p.11) Bore Gages (Small Holes):
#     After Use 2 "If it is suspected that contamination is present inside the measuring section, remove the contact
#       point using the special spanner, and clean the contact point by dipping into an alcohol solution. After
#       cleaning, dry completely and apply a thin layer of micrometer oil (Order No.207000) to the contact point. (Fig. 2)"
#     During Use 1 "When replacing the contact point, use the special spanner. (Fig. 2)"
#     During Use 2 "Perform initial setting with a ring gage or master part before starting measurement."
#     During Use 3 "When replacing the contact point, hold the screw end so that the contact point does not close. (Photo 1)"
#   Not next to Reel 77 (small-hole condensation, 16 Dec): Reels 78–80 sit between. Schematic; particles exaggerated.
def small_gauge(x, y, dirt_t=None, cp=True):
    """Schematic small-hole bore gauge, horizontal: grip, stem, measuring head (section), contact point on the right.
    Optional particles inside the measuring section from dirt_t; cp=False leaves the contact point off."""
    dirt = ""
    if dirt_t is not None:
        pts = [(222, -10), (240, 8), (258, -4), (276, 10), (232, 14), (266, -14)]
        dirt = (f'<g class="a" data-t="{dirt_t}">'
                + "".join(f'<circle cx="{x + dx}" cy="{y + dy}" r="5" fill="#B07A3A" stroke="#F5D0A0" stroke-width="1.5"/>' for dx, dy in pts)
                + '</g>')
    point = (f'<rect x="{x + 290}" y="{y - 8}" width="40" height="16" fill="{OR}" stroke="{LINE}" stroke-width="2"/>'
             f'<circle cx="{x + 336}" cy="{y}" r="12" fill="{GRN}" stroke="{LINE}" stroke-width="2"/>') if cp else ""
    return f'''<rect x="{x - 150}" y="{y - 22}" width="120" height="44" rx="10" fill="#5F7E96" stroke="{LINE}" stroke-width="2"/>
<rect x="{x - 30}" y="{y - 9}" width="230" height="18" fill="#8FA6B8" stroke="{LINE}" stroke-width="2"/>
<rect x="{x + 200}" y="{y - 26}" width="90" height="52" rx="8" fill="#C9D6E0" stroke="{LINE}" stroke-width="2"/>
<rect x="{x + 210}" y="{y - 18}" width="72" height="36" rx="4" fill="#0A2236" stroke="#2E5878" stroke-width="2"/>{dirt}{point}'''


H81 = dict(hook="Dirt inside: just wipe it?", hsize=58, hook2="Small-hole bore gauge – பாருங்கள்", h2size=40, s=0, e=4.2, flash_t=1.0, svg=f'''
<text class="fig" x="24" y="44">BORE GAUGE (SMALL HOLES)</text><text class="fig" x="754" y="44" text-anchor="end" style="fill:{OR}">EXAGGERATED</text>
<g transform="translate(-20 -110) scale(1.4)">{small_gauge(200, 260, dirt_t=0)}
<g class="move" data-t="0" data-d="1.6" data-dx="90"><rect x="330" y="180" width="110" height="54" rx="14" fill="#E6F0F7" opacity="0.85"/>
<text x="385" y="214" text-anchor="middle" style="font:700 20px Inter" fill="#0F2D44">CLOTH</text></g></g>
<text x="389" y="380" text-anchor="middle" style="font:700 24px Inter" fill="{LAB}">INSIDE THE MEASURING SECTION</text>
<g class="a shake" data-t="1.0"><rect x="60" y="440" width="658" height="96" rx="16" fill="#3A1A1A" stroke="{RED}" stroke-width="3"/>
<text x="389" y="504" text-anchor="middle" style="font:800 44px Inter" fill="{RED}">OUTSIDE WIPE ONLY?</text></g>
<text class="a" data-t="1.4" x="389" y="610" text-anchor="middle" style="font:700 26px Inter" fill="{LAB}">DIRT STAYS INSIDE</text>
<g class="a blink" data-t="1.6"><text x="700" y="700" text-anchor="middle" style="font:800 96px Inter" fill="{OR}">?</text></g>''')

R81 = dict(id="81", slug="Small_Hole_Gauge_Contact_Point_Cleaning", scenes=[
 H81,
 dict(s=4.2, e=11.2, tag="ANSWER  /  02", title="Remove, then clean", tsize=70, sub="Special spanner first", ssize=52,
      svg=fig("SMALL HOLES · AFTER USE 2", "MITUTOYO E12024 p.7", orange=True) + code(40, 70, [
          [("DIRT INSIDE? ", OR), ("(SUSPECTED)", "#E6F0F7")],
          [("1. CONTACT POINT OFF: ", "#E6F0F7"), ("SPANNER", GRN)],
          [("2. DIP-CLEAN IN ", "#E6F0F7"), ("ALCOHOL", GRN)],
          [("3. DRY ", "#E6F0F7"), ("COMPLETELY", GRN)],
          [("4. ", "#E6F0F7"), ("THIN", GRN), (" MIC OIL No.207000", "#E6F0F7")]], t0=0.2, dt=0.45, size=27, lh=58, w=698)
          + '<text class="m a" data-t="2.4" x="389" y="440" text-anchor="middle" style="font-size:24px">NO SOAK TIME GIVEN · FOLLOW YOUR MANUAL</text>',
      body="Spanner-ஆல் கழற்றி, alcohol-ல் கழுவி, உலர்த்தி, லேசாக oil.", body_t=2.6),
 dict(s=11.2, e=17.0, tag="CHECK  /  03", title="Refit it right", tsize=78, sub="Mitutoyo E12024 p.7", ssize=48,
      svg=fig("DURING USE 1–3", "CHECKS", orange=True) + f'''
{checkrow(100, 1, "Replacing: special spanner", "Special spanner மட்டும்", 0.2)}
{checkrow(230, 2, "Hold the screw end", "Photo 1-ல் உள்ளபடி பிடியுங்கள்", 0.7)}
{checkrow(360, 3, "Initial setting: ring/master", "அளக்கும் முன் setting", 1.2)}''',
      body="அளக்கும் முன் ring அல்லது master-ல் setting.", body_t=2.0),
 dict(s=17.0, e=22.8, tag="INTERVIEW  /  04", title="Dirt inside?", tsize=84, sub="Say the four steps", ssize=50,
      svg=fig("INTERVIEW ANSWER", "MITUTOYO E12024 p.7", orange=True) + code(40, 70, [
          [("Q: ", OR), ("DIRT INSIDE A SMALL-HOLE", "#E6F0F7")],
          [("   ", OR), ("BORE GAUGE – WHAT DO YOU DO?", "#E6F0F7")],
          [("A: ", GRN), ("SPANNER OFF, ALCOHOL DIP", "#E6F0F7")],
          [("   ", GRN), ("DRY FULLY, THIN MIC OIL", "#E6F0F7")]], t0=0.2, dt=0.5, size=27, lh=60, w=698),
      body="Interview-ல்: \"கழற்றி, கழுவி, உலர்த்தி, oil.\"", body_t=2.4),
 dict(s=22.8, e=28.2, tag="REMEMBER  /  05", title="Not just a wipe", tsize=80, sub="Inside dirt: take it apart", ssize=46,
      svg=fig("BORE GAUGE (SMALL HOLES)") + chip(40, 66, 214, "SPANNER", 0.1, OR, OR) + chip(282, 66, 214, "ALCOHOL", 0.2, GRN, GRN)
          + chip(524, 66, 214, "DRY + THIN OIL", 0.3, GRN, GRN) + '''
<text class="w a" data-t="0.6" x="40" y="230" style="font-size:30px">"உள்ளே dirt இருந்தால் வெளியே</text>
<text class="w a" data-t="0.6" x="40" y="276" style="font-size:30px"> துடைப்பது போதாது – contact</text>
<text class="w a" data-t="0.6" x="40" y="322" style="font-size:30px"> point-ஐக் கழற்றிச் சுத்தம்."</text>
<text class="m a" data-t="1.0" x="40" y="450" style="font-size:24px">MITUTOYO E12024 p.7 · SCHEMATIC</text>''',
      cta=True, cta_t=1.6),
])


# =====================================================================================================
# REEL 82: Dial caliper before use – wipe the reference surface of the beam with a small amount of micrometer oil
# (Order No. 207000); move the slider all the way along the beam (smooth, no jamming); close the cleaned faces and check
# the zero point.
# Target 28.2 s. CTA: SAVE. Hook format: (2) countdown quiz. Options considered:
#   "Caliper beam: oil it or not?" (countdown quiz; chosen: 3-2-1 timer running and the slider moving along the beam at
#       frame 1, options A "dry beam, no oil" and B "a little micrometer oil" visible; answered in scene 2 at 4.2 s;
#       echoed in scene 5; specific item: Order No. 207000)
#   "Dry beam = good caliper ✗" (wrong vs right – rejected: Reel 80 used it on 17 Dec)
#   "What do you check before use?" (interview question – rejected: kept as scene 4)
#   The source gives no oil quantity beyond "small amount", so none is claimed. Light check of the faces is Reel 80;
#   only mentioned here, not taught again.
# Source (verified 16 Dec 2026; same PDF, text extracted):
#   Mitutoyo E12024 printed p.10 (PDF p.14) Dial Calipers, Before Use:
#     1 "Use a small amount of Micrometer oil (Order No.207000) to wipe the reference surface of the beam."
#     2 "Move the slider all the way along the main beam to check whether the slider moves smoothly without jamming."
#     3 "Close the measuring faces after cleaning, and check the following: [...] • Check the zero point. (Fig. 3)"
#   During Use 1 "Read the graduations from directly above the dial to avoid parallax error. (Fig. 4)"
#   Vernier calipers (printed p.11) carry the same Before Use 1–3. Not next to Reel 80 (caliper light check, 17 Dec
#   19:30): Reel 81 sits between. Schematic.
def dial_caliper(x, y, slide=None):
    """Schematic dial caliper, beam horizontal with the reference surface (top edge) highlighted; slider with dial."""
    mv = f' class="move" data-t="{slide[0]}" data-d="{slide[1]}" data-dx="{slide[2]}"' if slide else ""
    return f'''<rect x="{x}" y="{y - 20}" width="560" height="40" rx="6" fill="#8FA6B8" stroke="{LINE}" stroke-width="2"/>
<rect x="{x}" y="{y - 24}" width="560" height="8" rx="3" fill="{OR}"/>
<path d="M{x} {y + 20}h44v130l-44 -30z" fill="#C9D6E0" stroke="{LINE}" stroke-width="2"/>
<g{mv}><rect x="{x + 50}" y="{y - 36}" width="150" height="72" rx="8" fill="#5F7E96" stroke="{LINE}" stroke-width="2"/>
<circle cx="{x + 125}" cy="{y - 70}" r="46" fill="#E6F0F7" stroke="{LINE}" stroke-width="3"/>
<path d="M{x + 125} {y - 70}l0 -36" stroke="{RED}" stroke-width="4" stroke-linecap="round"/>
<path d="M{x + 50} {y + 36}h40v98l-40 26z" fill="#C9D6E0" stroke="{LINE}" stroke-width="2"/></g>'''


H82 = dict(hook="Caliper beam: oil it or not?", hsize=56, hook2="3 வினாடியில் பதில்?", h2size=40, s=0, e=4.2, svg=f'''
<text class="fig" x="24" y="44">DIAL CALIPER · BEFORE USE</text><text class="fig" x="754" y="44" text-anchor="end" style="fill:{OR}">SCHEMATIC</text>
<circle class="until" data-end="3.0" cx="110" cy="150" r="62" fill="none" stroke="#2E5878" stroke-width="12"/>
<circle class="draw" data-t="0" data-d="3.0" data-lin="1" data-hide="1" pathLength="1" cx="110" cy="150" r="62" fill="none" stroke="{OR}" stroke-width="12" transform="rotate(-90 110 150)"/>
<text class="count" data-t="0" data-n="3" x="110" y="174" text-anchor="middle" style="font:800 64px Inter" fill="#fff">3</text>
<text class="a" data-t="3.1" x="110" y="162" text-anchor="middle" style="font:800 30px Inter" fill="{OR}">TIME</text>
{dial_caliper(200, 330, slide=(0, 2.6, 300))}
<text x="389" y="535" text-anchor="middle" style="font:700 24px Inter" fill="{OR}">ORANGE EDGE = BEAM REFERENCE SURFACE</text>
<g style="font:700 30px Inter" fill="#fff">
<rect x="40" y="560" width="330" height="150" rx="18" fill="#123A57" stroke="{LINE}" stroke-width="3"/><text x="205" y="612" text-anchor="middle">A  DRY BEAM</text>
<text x="205" y="660" text-anchor="middle" style="font:600 24px Inter" fill="#9FC3DD">NO OIL AT ALL</text>
<rect x="408" y="560" width="330" height="150" rx="18" fill="#123A57" stroke="{LINE}" stroke-width="3"/><text x="573" y="612" text-anchor="middle">B  A LITTLE OIL</text>
<text x="573" y="660" text-anchor="middle" style="font:600 24px Inter" fill="#9FC3DD">MICROMETER OIL</text></g>''')

R82 = dict(id="82", slug="Dial_Caliper_Beam_Oil_Zero_Check", scenes=[
 H82,
 dict(s=4.2, e=11.2, tag="ANSWER  /  02", title="B: a little oil", tsize=76, sub="Wipe the beam reference surface", ssize=44,
      svg=fig("BEFORE USE 1", "MITUTOYO E12024 p.10", orange=True) + code(40, 70, [
          [("WIPE THE BEAM ", "#E6F0F7"), ("REFERENCE SURFACE", OR)],
          [("WITH A ", "#E6F0F7"), ("SMALL AMOUNT", GRN), (" OF", "#E6F0F7")],
          [("MICROMETER OIL ", "#E6F0F7"), ("No.207000", GRN)],
          [("NO AMOUNT IN mL GIVEN", "#E6F0F7")]], t0=0.2, dt=0.5, size=27, lh=62, w=698)
          + '<text class="m a" data-t="2.2" x="389" y="390" text-anchor="middle" style="font-size:24px">SAME STEP FOR VERNIER CALIPERS (p.11)</text>',
      body="Beam-ஐ கொஞ்சம் micrometer oil-ஆல் துடையுங்கள்.", body_t=2.4),
 dict(s=11.2, e=17.0, tag="CHECK  /  03", title="Then check", tsize=84, sub="Mitutoyo E12024 p.10", ssize=48,
      svg=fig("BEFORE USE 2–3", "CHECKS", orange=True) + f'''
{checkrow(100, 1, "Slide the full beam length", "Jamming இல்லாமல் சீராக", 0.2)}
{checkrow(230, 2, "Clean, close the faces", "Light check: Reel 80", 0.7)}
{checkrow(360, 3, "Check the zero point", "Faces மூடியதும் dial zero", 1.2)}''',
      body="Slider சீராக நகர்கிறதா, zero சரியா – பாருங்கள்.", body_t=2.0),
 dict(s=17.0, e=22.8, tag="INTERVIEW  /  04", title="Before use?", tsize=84, sub="Say oil, slide, zero", ssize=50,
      svg=fig("INTERVIEW ANSWER", "MITUTOYO E12024 p.10", orange=True) + code(40, 70, [
          [("Q: ", OR), ("DIAL CALIPER – BEFORE USE?", "#E6F0F7")],
          [("A: ", GRN), ("BEAM: A LITTLE MIC OIL", "#E6F0F7")],
          [("   ", GRN), ("SLIDE FULL LENGTH, NO JAM", "#E6F0F7")],
          [("   ", GRN), ("CLEAN, CLOSE, CHECK ZERO", "#E6F0F7")]], t0=0.2, dt=0.5, size=27, lh=60, w=698),
      body="Interview-ல்: \"Oil, slide, zero – மூன்றும்.\"", body_t=2.4),
 dict(s=22.8, e=28.2, tag="REMEMBER  /  05", title="A little oil: B", tsize=80, sub="Then slide and zero", ssize=50,
      svg=fig("DIAL CALIPER") + chip(40, 66, 214, "LITTLE OIL", 0.1, GRN, GRN) + chip(282, 66, 214, "SMOOTH SLIDE", 0.2, GRN, GRN)
          + chip(524, 66, 214, "ZERO ✓", 0.3, GRN, GRN) + '''
<text class="w a" data-t="0.6" x="40" y="230" style="font-size:30px">"Beam reference surface-ஐ</text>
<text class="w a" data-t="0.6" x="40" y="276" style="font-size:30px"> கொஞ்சம் micrometer oil-ஆல்</text>
<text class="w a" data-t="0.6" x="40" y="322" style="font-size:30px"> துடைத்து, zero பாருங்கள்."</text>
<text class="m a" data-t="1.0" x="40" y="450" style="font-size:24px">MITUTOYO E12024 p.10 · SCHEMATIC</text>''',
      cta=True, cta_t=1.6),
])

REELS = [R81, R82]
