from gen import *

SEND = "நண்பருக்கு அனுப்புங்கள்."


def box(x, y, w, h, stroke=LINE, sw=2, fill="#123A57", rx=12):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"/>'


def chip(x, y, w, lab, t, col="#fff", stroke=LINE):
    return (f'<g class="a" data-t="{t:.2f}">{box(x, y, w, 64, stroke, 3 if stroke != LINE else 2)}'
            f'<text x="{x + w/2:.0f}" y="{y + 43}" text-anchor="middle" style="font:700 24px Inter" fill="{col}">{esc(lab)}</text></g>')


# =====================================================================================================
# REEL 60: Screw pitch gauge – find the leaf whose teeth sit in the thread with no gap; read the pitch on the leaf.
# Target ~28 s. CTA: SAVE. Hook format: (1) cold-open demo. Options considered:
#   "Gap = wrong pitch" (cold-open; chosen: a 1.5 leaf rests on an M8 thread at frame 1 with light showing through the
#       gaps, answered in scene 2 (4.2 s, before halfway: 1.25 leaf, no gap) and echoed in scene 5)
#   "M8: 1.5 or 1.25? 3-2-1" (countdown quiz – rejected: Reel 61 the same day is the countdown)
#   "20 TPI on an M8?" (wrong vs right – kept as the scene 3 worked example)
# Sources (verified 5 Dec 2026):
#   Starrett, Screw pitch gages (starrett.com, product page and Catalog 33 p.332): "a number of folding leaves …, each leaf
#     having teeth corresponding to a specific pitch, marked on each leaf"; "English threads are described in threads per
#     inch and metric threads by the distance from one crest to the next"; Unified/American National 60°, Whitworth 55°,
#     International Metric 60°; narrow leaves also check internal threads (nuts).
#   Mitutoyo 188-122 metric screw pitch gauge, 60°, 21 leaves: 0.4 … 1, 1.25, 1.5, 1.75 … 7 mm (Mitutoyo product data).
#   M8 coarse pitch 1.25 mm (ISO 261/262; Unbrako metric socket head cap screw table, printed p.38: M8 pitch 1.25).
#   Inch conversion: 1 in = 25.4 mm exactly (Reel 28) → 20 TPI = 25.4 ÷ 20 = 1.27 mm; 1.27 − 1.25 = 0.02 mm per pitch,
#     × 10 pitches = 0.2 mm (geometry).
#   Thread profiles drawn as sharp 60° V (height 0.866 P), 48 px/mm, schematic.
import math


def profile(x0, n, P, s, base, up=True):
    """Sharp 60° V profile; returns list of (x, y) points. up=True: crests above base (bolt); False: tips below base (leaf)."""
    p, h = P*s, 0.866*P*s
    pts = []
    for k in range(n):
        x = x0 + k*p
        pts += [(x, base), (x + p/2, base - h if up else base + h)]
    pts.append((x0 + n*p, base))
    return pts


def B(x, x0, P, s):
    """bolt flank height above root at x (sharp V, crest at mid-pitch)."""
    p, h = P*s, 0.866*P*s
    u = ((x - x0) % p)/p
    return h*(1 - abs(2*u - 1))


def leaf_lift(xb, Pb, xl, Pl, n, s):
    """lowest leaf position (lift above full-depth seating) that does not cut into the bolt thread."""
    p, hl = Pl*s, 0.866*Pl*s
    d = 0.0
    for i in range(int(n*p) + 1):
        x = xl + i
        u = ((x - xl) % p)/p
        L = hl*(1 - abs(2*u - 1))     # leaf edge height above its tips: 0 at tips (u = 0), hl mid-way between tips
        d = max(d, B(x, xb, Pb, s) - L)
    return d


def demo(y_root, Pb, Pl, nb, nl, s=48, xb=30, xl=None, col=OR, t_drop=0.0, label=None, lab_col="#fff"):
    """Side view: bolt thread (pitch Pb) with a pitch-gauge leaf (pitch Pl) dropped onto it; yellow light shows through gaps."""
    xl = xb + Pb*s if xl is None else xl
    hb = 0.866*Pb*s
    lift = leaf_lift(xb, Pb, xl, Pl, nl, s) if Pl != Pb else 0.0
    bolt = profile(xb, nb, Pb, s, y_root)
    bolt_d = "M" + " L".join(f"{x:.1f} {y:.1f}" for x, y in bolt) + f" L{xb + nb*Pb*s:.1f} {y_root + 70} L{xb} {y_root + 70}Z"
    tips = profile(xl, nl, Pl, s, y_root - lift, up=False)
    # leaf lower edge: tips at y_root - lift (pointing down), valleys 0.866 Pl s above
    hl = 0.866*Pl*s
    # tips (even points, x = xl + k·p) sit in the bolt roots; valleys (odd points, mid-pitch) clear the crests
    edge = [(x, (y_root - lift) if i % 2 == 0 else (y_root - lift - hl)) for i, (x, y) in enumerate(tips)]
    top = y_root - lift - hl - 70
    leaf_d = (f"M{xl:.1f} {top:.1f} " + " ".join(f"L{x:.1f} {y:.1f}" for x, y in edge)
              + f" L{xl + nl*Pl*s:.1f} {top:.1f}Z")
    light = f'<rect class="pulse" data-t="{t_drop + 0.6:.2f}" x="{xl}" y="{y_root - lift - 0.866*Pl*s - 2:.0f}" width="{nl*Pl*s:.0f}" height="{lift + 0.866*Pl*s + 4:.0f}" fill="#FFE27A"/>' if Pl != Pb else ""
    out = [light,
           f'<path d="{bolt_d}" fill="#8FA9BF" stroke="#E6F0F7" stroke-width="2"/>',
           f'<g class="move" data-t="{t_drop}" data-d="0.7" data-dy="120"><g transform="translate(0 -120)">'
           f'<path d="{leaf_d}" fill="{col}" fill-opacity="0.92" stroke="#fff" stroke-width="2"/>'
           f'<text x="{xl + 18:.0f}" y="{top + 46:.0f}" style="font:800 34px Inter" fill="#0F2D44">{Pl:g} mm LEAF</text></g></g>']
    if label:
        out.append(f'<text class="a" data-t="{t_drop + 0.8:.2f}" x="389" y="{y_root + 125}" text-anchor="middle" style="font:800 30px Inter" fill="{lab_col}">{esc(label)}</text>')
    return "".join(out)


H60 = dict(hook="Gap = wrong pitch", hsize=88, hook2="M8-ல் 1.5 leaf: ஒளி தெரிகிறது", h2size=44, s=0, e=4.2, svg=f'''
<text class="fig" x="24" y="44">SIDE VIEW · M8 BOLT THREAD</text><text class="fig" x="754" y="44" text-anchor="end" style="fill:{OR}">SCHEMATIC · 60° V</text>
{demo(420, 1.25, 1.5, 12, 8, col=OR, t_drop=0.0, label="LIGHT IN THE GAPS → NOT 1.5", lab_col=RED)}
{cross(700, 120, 1.0)}
<text class="pulse" data-t="1.6" x="389" y="680" text-anchor="middle" style="font:800 40px Inter" fill="{OR}">WHICH LEAF FITS?</text>''')

R60 = dict(id="60", slug="Screw_Pitch_Gauge_No_Gap", scenes=[
 H60,
 dict(s=4.2, e=11.2, tag="ANSWER  /  02", title="1.25 leaf: no gap", tsize=74, sub="M8 = 1.25 mm pitch", ssize=50,
      svg=fig("SIDE VIEW · M8 × 1.25", "STARRETT · MITUTOYO 188", orange=True)
          + demo(300, 1.25, 1.25, 12, 9, col=GRN, t_drop=0.2, label="TEETH SIT FULLY · NO LIGHT", lab_col=GRN)
          + tick(700, 110, 1.0)
          + '<text class="m a" data-t="1.2" x="389" y="490" text-anchor="middle" style="font-size:20px">PITCH IS STAMPED ON EACH LEAF</text>',
      body="எல்லா teeth-ம் இடைவெளி இல்லாமல் அமரும் leaf தான் சரி; அதில் உள்ள எண்ணே pitch.", body_t=1.6),
 dict(s=11.2, e=17.0, tag="CHECK  /  03", title="20 TPI ≈ 1.27 mm", tsize=74, sub="மிக அருகில் – ஏமாற்றும்", ssize=50,
      svg=fig("INCH LEAF vs METRIC THREAD", "25.4 mm = 1 in", orange=True) + code(40, 70, [
          [("20 TPI    = 25.4 ÷ 20 = ", "#E6F0F7"), ("1.27", OR)],
          [("M8 pitch  = ", "#E6F0F7"), ("1.25", GRN)],
          [("per pitch = ", "#E6F0F7"), ("0.02 mm", OR)],
          [("10 pitch  = 10 × 0.02 = ", "#E6F0F7"), ("0.2 mm", RED)]], t0=0.2, dt=0.4, size=30, lh=56, w=698)
          + f'<text class="a" data-t="1.8" x="389" y="390" text-anchor="middle" style="font:800 30px Inter" fill="{OR}">CHECK OVER THE FULL LEAF LENGTH</text>'
          + '<text class="m a" data-t="2.0" x="389" y="450" text-anchor="middle" style="font-size:20px">METRIC SET FOR METRIC THREADS · mm CREST TO CREST</text>',
      body="Inch leaf = threads per inch; metric leaf = pitch mm. 2–3 threads-ல் மட்டும் பார்க்காதீர்கள்.", body_t=2.2),
 dict(s=17.0, e=22.8, tag="INTERVIEW  /  04", title="How to answer", tsize=78, sub="3 points", ssize=50,
      svg=fig("SCREW PITCH GAUGE") + '<path d="M30 190H748M30 330H748" stroke="#2E5878" stroke-width="2"/>'
          + checkrow(115, 1, "METRIC OR INCH SET", "mm pitch அல்லது TPI", 0.2)
          + checkrow(255, 2, "NO GAP, FULL LENGTH", "ஒளியில் பார்த்து உறுதி", 0.7)
          + checkrow(395, 3, "READ THE LEAF", "M8 → 1.25 mm", 1.2),
      body="Pitch gauge pitch-ஐ அடையாளம் காட்டும்; thread accept செய்ய GO / NOT GO gauge.", body_t=1.7),
 dict(s=22.8, e=28.2, tag="REMEMBER  /  05", title="Gap = wrong pitch", tsize=76, sub="No gap → read the leaf", ssize=50,
      svg=fig("HOW TO ANSWER") + chip(40, 66, 214, "NO GAP", 0.1, OR, OR) + chip(282, 66, 214, "FULL LENGTH", 0.2, OR, OR)
          + chip(524, 66, 214, "M8 = 1.25", 0.3, OR, OR) + '''
<text class="w a" data-t="0.6" x="40" y="230" style="font-size:30px">"இடைவெளி இல்லாமல் அமரும் leaf-ல்</text>
<text class="w a" data-t="0.6" x="40" y="276" style="font-size:30px"> உள்ள எண்ணே pitch."</text>
<text class="m a" data-t="1.0" x="40" y="450" style="font-size:22px">STARRETT · MITUTOYO 188-122 · SCHEMATIC</text>''',
      cta=True, cta_t=1.6),
])


# =====================================================================================================
# REEL 61: Counterbore for an M8 socket head cap screw – Ø14.25, not Ø13 (= head Ø max). Target ~28 s. CTA: SAVE.
# Hook format: (2) countdown quiz. Options considered:
#   "M8 counterbore Ø = ?" (countdown with 13 / 14.25 / 8.4; chosen: specific numbers, 3-2-1 ring from
#       frame 1, answered in scene 2 (4.2 s) and echoed in scene 5)
#   "Ø13 counterbore for M8?" (wrong vs right – Reel 59 the day before is wrong vs right)
#   "Head sits proud – why?" (cold-open – kept as the depth point in scene 3)
# Source (verified 5 Dec 2026): Unbrako socket screw catalogue / engineering guide (copy at
#   wp.optics.arizona.edu/optomech/…/UnBrako-fasteners.pdf, read through the Composio workbench):
#   printed p.83 "Drill and counterbore sizes for metric socket head cap screws": M8 – close fit drill 8.40, normal fit 8.80,
#     counterbore diameter 14.25, countersink diameter 9.2.
#   printed p.38 "Metric socket head cap screws – dimensions": M8 × 1.25 – head diameter A max 13.0, head height H max 8.0.
#   Depth: a counterbore shallower than the head height leaves the head standing above the surface (geometry); the
#   drawing's depth governs. Ø13 = head Ø max → no clearance. Drawings schematic.
# Rev 2 (reviewer GENESIS-20261205-REVIEW-61-ceb32e87, changes required): A 13.0 and H 8.0 are MAXIMUM values, so
#   "Ø13 = no clearance" and "depth < 8.0 → head proud" hold only for a max-size head. Now: Ø13 = no GUARANTEED clearance;
#   head projects if the actual seated head height exceeds the actual counterbore depth; design depth for H max +
#   machining tolerance and seating / under-head radius clearance; drawing governs. 5 / 8.5 mm kept as a max-size example.
H61 = dict(hook="M8 counterbore Ø = ?", hsize=76, hook2="3 வினாடியில் பதில்? (Unbrako)", h2size=46, s=0, e=4.2, svg=f'''
<text class="fig" x="24" y="44">M8 SOCKET HEAD CAP SCREW</text><text class="fig" x="754" y="44" text-anchor="end" style="fill:{OR}">HEAD Ø13 MAX</text>
<circle class="until" data-end="3.0" cx="389" cy="250" r="140" fill="none" stroke="#2E5878" stroke-width="18"/>
<circle class="draw" data-t="0" data-d="3.0" data-lin="1" data-hide="1" pathLength="1" cx="389" cy="250" r="140" fill="none" stroke="{OR}" stroke-width="18" transform="rotate(-90 389 250)"/>
<text class="count" data-t="0" data-n="3" x="389" y="295" text-anchor="middle" style="font:800 130px Inter" fill="#fff">3</text>
<g style="font:700 50px Inter" fill="#fff">
<rect x="40" y="470" width="210" height="130" rx="18" fill="#123A57" stroke="{LINE}" stroke-width="3"/><text x="145" y="553" text-anchor="middle">13</text>
<rect x="284" y="470" width="210" height="130" rx="18" fill="#123A57" stroke="{LINE}" stroke-width="3"/><text x="389" y="553" text-anchor="middle">14.25</text>
<rect x="528" y="470" width="210" height="130" rx="18" fill="#123A57" stroke="{LINE}" stroke-width="3"/><text x="633" y="553" text-anchor="middle">8.4</text></g>
<text x="389" y="660" text-anchor="middle" style="font:600 28px Inter" fill="#9FC3DD">mm · ANSWER IN THIS REEL</text>
<text class="a" data-t="3.1" x="389" y="250" text-anchor="middle" style="font:800 44px Inter" fill="{OR}">TIME'S UP</text>''')


def cbore(cx, y0, s, cb, depth, col, head_lab, t=0.2):
    """Section: plate with counterbore Ø cb, depth `depth`, through hole Ø8.4; M8 head Ø13 × 8 seated. s px/mm."""
    top = y0
    r_cb, r_h, r_hd = cb/2*s, 8.4/2*s, 13/2*s
    d = depth*s; bot = top + 22*s
    L = cx - 170; R = cx + 170
    plate = (f'<path d="M{L} {top}H{cx - r_cb:.0f}V{top + d:.0f}H{cx - r_h:.0f}V{bot:.0f}H{L}Z" fill="#4D7DA3" stroke="{LINE}" stroke-width="2"/>'
             f'<path d="M{R} {top}H{cx + r_cb:.0f}V{top + d:.0f}H{cx + r_h:.0f}V{bot:.0f}H{R}Z" fill="#4D7DA3" stroke="{LINE}" stroke-width="2"/>')
    head_top = top + d - 8*s
    head = (f'<rect x="{cx - r_hd:.0f}" y="{head_top:.0f}" width="{2*r_hd:.0f}" height="{8*s:.0f}" fill="#C9D6E0" stroke="#fff" stroke-width="2"/>'
            f'<rect x="{cx - 4*s:.0f}" y="{top + d:.0f}" width="{8*s:.0f}" height="{bot - top - d + 10:.0f}" fill="#C9D6E0" stroke="#fff" stroke-width="2"/>')
    return (f'<g class="a" data-t="{t}">{plate}{head}'
            f'<text x="{cx}" y="{bot + 40:.0f}" text-anchor="middle" style="font:800 26px Inter" fill="{col}">{esc(head_lab)}</text></g>')


R61 = dict(id="61", slug="Counterbore_M8_Socket_Head_Cap_Screw", scenes=[
 H61,
 dict(s=4.2, e=11.2, tag="ANSWER  /  02", title="Ø14.25 mm", tsize=84, sub="Head Ø13 max + clearance", ssize=50,
      svg=fig("M8 · UNBRAKO TABLE", "CATALOGUE p.83", orange=True) + f'''
<g class="a" data-t="0.2">{box(40, 70, 698, 110, GRN, 3)}<text x="66" y="118" style="font:700 30px Inter" fill="#fff">COUNTERBORE Ø</text>
<text x="66" y="160" class="mo" style="font-size:30px;fill:{GRN}">14.25 mm</text></g>{tick(690, 125, 0.6)}
<g class="a" data-t="0.9">{box(40, 210, 698, 110, RED, 3)}<text x="66" y="258" style="font:700 30px Inter" fill="#fff">Ø13 = HEAD Ø MAX</text>
<text x="66" y="300" style="font:600 24px Plex" fill="#BFD6E8">NO GUARANTEED CLEARANCE FOR THE HEAD</text></g>{cross(690, 265, 1.1)}
<g class="a" data-t="1.4">{box(40, 350, 698, 110, LINE, 2)}<text x="66" y="398" style="font:700 30px Inter" fill="#fff">8.4 = DRILL (CLOSE FIT)</text>
<text x="66" y="440" style="font:600 24px Plex" fill="#BFD6E8">NORMAL FIT 8.80 · UNBRAKO</text></g>''',
      body="Head Ø அதிகபட்சம் 13 mm; Unbrako counterbore Ø 14.25 mm.", body_t=1.8),
 dict(s=11.2, e=17.0, tag="CHECK  /  03", title="Depth ≥ actual H", tsize=76, sub="Design: H max 8.0 + tol.", ssize=50,
      svg=fig("H max = 8.0 mm", "MAX-SIZE EXAMPLE", orange=True)
          + cbore(200, 120, 12, 14.25, 5, RED, "DEPTH 5 → HEAD PROUD", 0.2)
          + cbore(585, 120, 12, 14.25, 8.5, GRN, "DEPTH 8.5 → BELOW", 0.9)
          + cross(330, 80, 0.5) + tick(715, 80, 1.1)
          + '<text class="m a" data-t="1.4" x="389" y="500" text-anchor="middle" style="font-size:18px">5 AND 8.5 mm: MAX-SIZE HEAD EXAMPLE · DRAWING RULES</text>',
      body="Seated head height depth-ஐ விட அதிகம் என்றால் head மேலே நீட்டும்.", body_t=1.7),
 dict(s=17.0, e=22.8, tag="INTERVIEW  /  04", title="How to answer", tsize=78, sub="4 values", ssize=50,
      svg=fig("M8 SOCKET HEAD CAP SCREW", "UNBRAKO", orange=True) + code(40, 70, [
          [("HEAD Ø (A max)     ", "#E6F0F7"), ("13.0", OR)],
          [("HEAD HEIGHT H max  ", "#E6F0F7"), ("8.0", OR)],
          [("COUNTERBORE Ø      ", "#E6F0F7"), ("14.25", GRN)],
          [("DRILL close/normal ", "#E6F0F7"), ("8.40/8.80", OR)]], t0=0.2, dt=0.4, size=30, lh=56, w=698)
          + '<text class="m a" data-t="1.8" x="389" y="390" text-anchor="middle" style="font-size:22px">OTHER MAKERS AND DRAWINGS MAY DIFFER</text>'
          + '<text class="m a" data-t="2.0" x="389" y="440" text-anchor="middle" style="font-size:20px">UNBRAKO CATALOGUE pp.38, 83</text>',
      body="Drawing-ல் counterbore Ø, depth கொடுத்திருந்தால் அதுவே final.", body_t=2.2),
 dict(s=22.8, e=28.2, tag="REMEMBER  /  05", title="14.25, 13 அல்ல", tsize=80, sub="Ø13: no guaranteed clearance", ssize=50,
      svg=fig("HOW TO ANSWER") + chip(40, 66, 214, "Ø14.25", 0.1, OR, OR) + chip(282, 66, 214, "DEPTH ≥ H", 0.2, OR, OR)
          + chip(524, 66, 214, "DRILL 8.4", 0.3, OR, OR) + '''
<text class="w a" data-t="0.6" x="40" y="230" style="font-size:30px">"Head Ø 13; clearance-க்காக Unbrako</text>
<text class="w a" data-t="0.6" x="40" y="276" style="font-size:30px"> counterbore Ø 14.25 mm."</text>
<text class="m a" data-t="1.0" x="40" y="450" style="font-size:22px">UNBRAKO CATALOGUE · SCHEMATIC</text>''',
      cta=True, cta_t=1.6),
])

REELS = [R60, R61]
