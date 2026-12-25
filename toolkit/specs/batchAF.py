from gen import *

SEND = "நண்பருக்கு அனுப்புங்கள்."


def box(x, y, w, h, stroke=LINE, sw=2, fill="#123A57", rx=12):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"/>'


def chip(x, y, w, lab, t, col="#fff", stroke=LINE):
    return (f'<g class="a" data-t="{t:.2f}">{box(x, y, w, 64, stroke, 3 if stroke != LINE else 2)}'
            f'<text x="{x + w/2:.0f}" y="{y + 43}" text-anchor="middle" style="font:700 24px Inter" fill="{col}">{esc(lab)}</text></g>')


# =====================================================================================================
# REEL 77: Bore gauge (small holes) – avoid large temperature changes, e.g. moving the instrument from outside a room to
# inside or vice versa; otherwise condensation may form and corrode the contact point and/or measuring pin, which may
# result in malfunction.
# Target 28.2 s. CTA: SEND. Hook format: (1) cold-open demo. Options considered:
#   "Outside → in: what forms?" (cold-open demo; chosen: the gauge already moving from the OUTSIDE zone through the
#       door into the room at frame 1, temperature bar jumping, droplets appearing on the contact point at 1.0 s with
#       a red flash; answered in scene 2 at 4.2 s; echoed in scene 5)
#   "What corrodes the pin? 3-2-1" (countdown quiz – rejected: Reel 78 the next slot is the countdown)
#   "Why avoid big temperature changes?" (interview question – rejected: Reel 76 the slot before is the interview
#       question; kept as scene 4)
#   The source gives no temperature values, so none are shown; the hook carries the situation itself.
# Source (verified 14 Dec 2026; PDF downloaded through the Composio workbench and text-extracted):
#   Mitutoyo E12024 "Check Points for Measuring Instruments" (mitutoyo.com/Images/E12024_Check_Points_for_Measuring_
#     Instruments.pdf), printed p.7 (PDF p.11) Bore Gages (Small Holes), Before Use:
#     1 "Clean the contact point with a dry cloth."
#     2 "Avoid large temperature changes such as may occur when transferring the instrument from outside a room to
#       inside, or vice versa. Otherwise condensation may form and corrode the contact point and/or measuring pin,
#       which may result in malfunction."
#   After Use 3 "Store the instrument in a room free of excessive heat and moisture, also dust and oil mist."
#   Schematic; droplets exaggerated for visibility. Not next to Reel 75 (bore gauge zero): Reel 76 sits between.
def small_gauge(x, y, wet_t=None):
    """Schematic small-hole bore gauge, horizontal: grip on the left, stem, measuring head with contact point and
    measuring pin on the right. Optional droplets fading in at wet_t."""
    drops = ""
    if wet_t is not None:
        pts = [(268, -30), (292, -18), (310, 26), (282, 30), (330, -6), (250, 22)]
        drops = (f'<g class="a" data-t="{wet_t}">'
                 + "".join(f'<ellipse cx="{x + dx}" cy="{y + dy}" rx="7" ry="10" fill="#9FD8FF" stroke="#E6F0F7" stroke-width="2"/>' for dx, dy in pts)
                 + '</g>')
    return f'''<rect x="{x - 150}" y="{y - 22}" width="120" height="44" rx="10" fill="#5F7E96" stroke="{LINE}" stroke-width="2"/>
<rect x="{x - 30}" y="{y - 9}" width="230" height="18" fill="#8FA6B8" stroke="{LINE}" stroke-width="2"/>
<rect x="{x + 200}" y="{y - 26}" width="90" height="52" rx="8" fill="#C9D6E0" stroke="{LINE}" stroke-width="2"/>
<rect x="{x + 290}" y="{y - 8}" width="40" height="16" fill="{OR}" stroke="{LINE}" stroke-width="2"/>
<circle cx="{x + 336}" cy="{y}" r="12" fill="{GRN}" stroke="{LINE}" stroke-width="2"/>{drops}'''


H77 = dict(hook="Outside → in: what forms?", hsize=56, hook2="Small-hole bore gauge – பாருங்கள்", h2size=40, s=0, e=4.2, flash_t=1.0, svg=f'''
<text class="fig" x="24" y="44">BORE GAUGE (SMALL HOLES)</text><text class="fig" x="754" y="44" text-anchor="end" style="fill:{OR}">EXAGGERATED</text>
<rect x="30" y="80" width="300" height="420" rx="14" fill="#0A2236" stroke="#2E5878" stroke-width="2"/>
<text x="180" y="124" text-anchor="middle" style="font:700 26px Inter" fill="{LAB}">OUTSIDE</text>
<rect x="400" y="80" width="348" height="420" rx="14" fill="#123A57" stroke="{LINE}" stroke-width="2"/>
<text x="574" y="124" text-anchor="middle" style="font:700 26px Inter" fill="{LAB}">INSIDE THE ROOM</text>
<rect x="346" y="200" width="38" height="300" fill="#2E5878"/><text x="365" y="186" text-anchor="middle" style="font:700 18px Inter" fill="{LAB}">DOOR</text>
<g class="move" data-t="0" data-d="1.0" data-dx="300">{small_gauge(-10, 300, wet_t=1.0)}</g>
<rect x="60" y="560" width="660" height="22" rx="11" fill="#0A2236" stroke="#2E5878" stroke-width="2"/>
<rect class="grow" data-t="0" data-d="1.0" data-w="560" x="60" y="560" width="100" height="22" rx="11" fill="{OR}"/>
<text x="60" y="618" style="font:700 22px Inter" fill="{LAB}">LARGE TEMPERATURE CHANGE</text>
<g class="a shake" data-t="1.0"><text x="40" y="690" style="font:800 40px Inter" fill="{RED}">DROPLETS ON THE HEAD</text></g>
<g class="a blink" data-t="1.6"><text x="700" y="700" text-anchor="middle" style="font:800 96px Inter" fill="{OR}">?</text></g>''')

R77 = dict(id="77", slug="Small_Hole_Bore_Gauge_Condensation", scenes=[
 H77,
 dict(s=4.2, e=11.2, tag="ANSWER  /  02", title="Condensation forms", tsize=66, sub="Then corrosion", ssize=52,
      svg=fig("SMALL HOLES · BEFORE USE 2", "MITUTOYO E12024 p.7", orange=True) + code(40, 70, [
          [("LARGE TEMP. CHANGE ", "#E6F0F7"), ("OUTSIDE ↔ INSIDE", OR)],
          [("→ ", "#E6F0F7"), ("CONDENSATION", RED), (" MAY FORM", "#E6F0F7")],
          [("→ ", "#E6F0F7"), ("CORRODES", RED), (" CONTACT POINT / PIN", "#E6F0F7")],
          [("→ MAY RESULT IN ", "#E6F0F7"), ("MALFUNCTION", RED)]], t0=0.2, dt=0.5, size=27, lh=62, w=698)
          + '<text class="m a" data-t="2.2" x="389" y="390" text-anchor="middle" style="font-size:20px">NO TEMPERATURE VALUES GIVEN · FOLLOW YOUR MODEL\'S MANUAL</text>',
      body="அறைக்கு வெளியே ↔ உள்ளே: condensation, பிறகு corrosion.", body_t=2.4),
 dict(s=11.2, e=17.0, tag="CHECK  /  03", title="Keep it clean and dry", tsize=64, sub="Mitutoyo E12024 p.7", ssize=48,
      svg=fig("BEFORE USE 1–2 · AFTER USE 3", "CHECKS", orange=True) + f'''
{checkrow(100, 1, "Contact point: dry cloth", "Dry cloth-ஆல் துடையுங்கள்", 0.2)}
{checkrow(230, 2, "No big temperature changes", "வெளியே ↔ உள்ளே மாற்றம் தவிர்க்கவும்", 0.7)}
{checkrow(360, 3, "Store: no heat, moisture", "Dust, oil mist இல்லாத அறை", 1.2)}''',
      body="சுத்தமாக, உலர்வாக வையுங்கள்.", body_t=2.0),
 dict(s=17.0, e=22.8, tag="INTERVIEW  /  04", title="Why avoid it?", tsize=80, sub="Say the reason", ssize=50,
      svg=fig("INTERVIEW ANSWER", "MITUTOYO E12024 p.7", orange=True) + code(40, 70, [
          [("Q: ", OR), ("WHY AVOID BIG TEMP. CHANGES?", "#E6F0F7")],
          [("A: ", GRN), ("CONDENSATION MAY FORM", "#E6F0F7")],
          [("   ", GRN), ("IT CAN CORRODE THE PIN", "#E6F0F7")],
          [("   ", GRN), ("→ MALFUNCTION", "#E6F0F7")]], t0=0.2, dt=0.5, size=27, lh=60, w=698),
      body="Interview-ல்: \"Condensation வந்து pin corrode ஆகலாம்.\"", body_t=2.4),
 dict(s=22.8, e=28.2, tag="REMEMBER  /  05", title="No droplets on it", tsize=76, sub="Avoid big temperature swings", ssize=44,
      svg=fig("BORE GAUGE (SMALL HOLES)") + chip(40, 66, 214, "NO BIG TEMP Δ", 0.1, OR, OR) + chip(282, 66, 214, "NO DROPLETS", 0.2, GRN, GRN)
          + chip(524, 66, 214, "CLEAN & DRY", 0.3, GRN, GRN) + '''
<text class="w a" data-t="0.6" x="40" y="230" style="font-size:30px">"பெரிய temperature மாற்றம் வேண்டாம் –</text>
<text class="w a" data-t="0.6" x="40" y="276" style="font-size:30px"> condensation contact point,</text>
<text class="w a" data-t="0.6" x="40" y="322" style="font-size:30px"> measuring pin-ஐ corrode செய்யலாம்."</text>
<text class="m a" data-t="1.0" x="40" y="450" style="font-size:22px">MITUTOYO E12024 p.7 · SCHEMATIC</text>''',
      cta=True, cta_t=1.6, cta_icon="send", cta_text=SEND),
])


# =====================================================================================================
# REEL 78: Caliper storage – open the outside measuring jaws by approximately 0.2 to 2 mm, leave the locking screw
# untightened, then store; remove the battery for long storage (Mitutoyo ABSOLUTE Coolant Proof caliper).
# Target 28.2 s. CTA: SAVE. Hook format: (2) countdown quiz. Options considered:
#   "Caliper storage: A or B?" (countdown quiz; chosen: 3-2-1 timer running and the jaws closing at frame 1, options
#       A "jaws closed, screw locked" and B "open 0.2–2 mm, screw loose" visible; answered in scene 2 at 4.2 s;
#       echoed in scene 5; specific numbers 0.2–2 mm)
#   "Caliper stored shut & locked?" (wrong vs right – rejected: Reel 75 used it on 15 Dec)
#   "How do you store a caliper?" (interview question – rejected: Reel 76 two slots before; kept as scene 4)
# Source (verified 14 Dec 2026; PDF downloaded through the Composio workbench and text-extracted):
#   Mitutoyo E12024 "Check Points for Measuring Instruments", printed p.8 (PDF p.12) ABSOLUTE Coolant Proof Calipers,
#   After Use:
#     1 "Check for damage to the caliper and, if found, arrange for repair or replacement. Clean the instrument. If the
#       instrument is used at a place where soluble cutting oil or the like is used, be sure to perform rust prevention
#       treatment after cleaning."
#     2 "Open the outside measuring jaws by approximately 0.2 to 2 mm, leave the locking screw untightened, and then
#       store the instrument. (Fig. 7)"
#     3 "Store the instrument in a room free of excessive heat and moisture, also dust and oil mist."
#     4 "When storing the instrument for a long time, be sure to remove the battery."
#   The source gives no reason for the gap, so none is claimed. Different instrument from Reel 68 (micrometer storage,
#   E11003 ≈ 0.1–1 mm / E12024 ≈ 0.2–2 mm). Schematic; gap exaggerated for visibility.
def caliper(x, y, gap_px=0, slide=None):
    """Schematic caliper, beam horizontal, fixed jaw at x, sliding jaw (slider) at x + 34 + gap_px, jaws pointing down.
    slide=(t, d, dx) animates only the slider."""
    sx = x + 34 + gap_px
    mv = f' class="move" data-t="{slide[0]}" data-d="{slide[1]}" data-dx="{slide[2]}"' if slide else ""
    return f'''<rect x="{x - 10}" y="{y - 20}" width="500" height="40" rx="6" fill="#8FA6B8" stroke="{LINE}" stroke-width="2"/>
<path d="M{x - 10} {y + 20}h44v150l-44 -30z" fill="#C9D6E0" stroke="{LINE}" stroke-width="2"/>
<g{mv}><rect x="{sx}" y="{y - 32}" width="130" height="64" rx="8" fill="#5F7E96" stroke="{LINE}" stroke-width="2"/>
<path d="M{sx} {y + 32}h40v108l-40 30z" fill="#C9D6E0" stroke="{LINE}" stroke-width="2"/>
<circle cx="{sx + 92}" cy="{y - 46}" r="14" fill="{OR}" stroke="{LINE}" stroke-width="2"/></g>'''


H78 = dict(hook="Caliper storage: A or B?", hsize=60, hook2="3 வினாடியில் பதில்?", h2size=40, s=0, e=4.2, svg=f'''
<text class="fig" x="24" y="44">CALIPER · AFTER USE</text><text class="fig" x="754" y="44" text-anchor="end" style="fill:{OR}">SCHEMATIC</text>
<circle class="until" data-end="3.0" cx="110" cy="150" r="62" fill="none" stroke="#2E5878" stroke-width="12"/>
<circle class="draw" data-t="0" data-d="3.0" data-lin="1" data-hide="1" pathLength="1" cx="110" cy="150" r="62" fill="none" stroke="{OR}" stroke-width="12" transform="rotate(-90 110 150)"/>
<text class="count" data-t="0" data-n="3" x="110" y="174" text-anchor="middle" style="font:800 64px Inter" fill="#fff">3</text>
<text class="a" data-t="3.1" x="110" y="162" text-anchor="middle" style="font:800 30px Inter" fill="{OR}">TIME</text>
{caliper(230, 300, gap_px=80, slide=(0, 2.4, -80))}
<text x="420" y="500" text-anchor="middle" style="font:700 22px Inter" fill="{LAB}">OUTSIDE JAWS · LOCKING SCREW</text>
<g style="font:700 30px Inter" fill="#fff">
<rect x="40" y="560" width="330" height="150" rx="18" fill="#123A57" stroke="{LINE}" stroke-width="3"/><text x="205" y="612" text-anchor="middle">A  JAWS CLOSED</text>
<text x="205" y="660" text-anchor="middle" style="font:600 24px Inter" fill="#9FC3DD">SCREW LOCKED</text>
<rect x="408" y="560" width="330" height="150" rx="18" fill="#123A57" stroke="{LINE}" stroke-width="3"/><text x="573" y="612" text-anchor="middle">B  OPEN 0.2–2 mm</text>
<text x="573" y="660" text-anchor="middle" style="font:600 24px Inter" fill="#9FC3DD">SCREW LOOSE</text></g>''')

R78 = dict(id="78", slug="Caliper_Storage_Jaws_Open", scenes=[
 H78,
 dict(s=4.2, e=11.2, tag="ANSWER  /  02", title="B: open 0.2–2 mm", tsize=72, sub="Locking screw left loose", ssize=50,
      svg=fig("CALIPERS · AFTER USE 2, 4", "MITUTOYO E12024 p.8", orange=True) + code(40, 70, [
          [("1. OUTSIDE JAWS OPEN ", "#E6F0F7"), ("≈ 0.2–2 mm", GRN)],
          [("2. LOCKING SCREW ", "#E6F0F7"), ("NOT TIGHTENED", GRN)],
          [("3. THEN STORE IT", "#E6F0F7")],
          [("4. LONG STORAGE → ", "#E6F0F7"), ("BATTERY OUT", OR)]], t0=0.2, dt=0.5, size=27, lh=62, w=698)
          + '<text class="m a" data-t="2.2" x="389" y="390" text-anchor="middle" style="font-size:20px">MITUTOYO ABSOLUTE CALIPER · FOLLOW YOUR MANUAL</text>',
      body="Jaws-ஐ 0.2–2 mm திறந்து, locking screw-ஐ இறுக்காமல் வையுங்கள்.", body_t=2.4),
 dict(s=11.2, e=17.0, tag="CHECK  /  03", title="Before you store it", tsize=68, sub="Mitutoyo E12024 p.8", ssize=48,
      svg=fig("AFTER USE 1, 3", "CHECKS", orange=True) + f'''
{checkrow(100, 1, "Check for damage, clean it", "Damage பாருங்கள், சுத்தம் செய்யுங்கள்", 0.2)}
{checkrow(230, 2, "Coolant shop? Rust-proof it", "Soluble oil இருந்தால் rust prevention", 0.7)}
{checkrow(360, 3, "Store: no heat, moisture", "Dust, oil mist இல்லாத அறை", 1.2)}''',
      body="சுத்தம், rust prevention, பிறகு store.", body_t=2.0),
 dict(s=17.0, e=22.8, tag="INTERVIEW  /  04", title="How do you store it?", tsize=70, sub="Say the gap and the screw", ssize=46,
      svg=fig("INTERVIEW ANSWER", "MITUTOYO E12024 p.8", orange=True) + code(40, 70, [
          [("Q: ", OR), ("HOW DO YOU STORE A CALIPER?", "#E6F0F7")],
          [("A: ", GRN), ("OUTSIDE JAWS OPEN ≈ 0.2–2 mm", "#E6F0F7")],
          [("   ", GRN), ("LOCKING SCREW LEFT LOOSE", "#E6F0F7")],
          [("   ", GRN), ("LONG STORAGE: BATTERY OUT", "#E6F0F7")]], t0=0.2, dt=0.5, size=26, lh=60, w=698),
      body="Interview-ல்: \"Jaws திறந்து, screw loose, battery வெளியே.\"", body_t=2.4),
 dict(s=22.8, e=28.2, tag="REMEMBER  /  05", title="Not closed & locked", tsize=72, sub="Open 0.2–2 mm, screw loose", ssize=46,
      svg=fig("CALIPER STORAGE") + chip(40, 66, 214, "OPEN 0.2–2 mm", 0.1, GRN, GRN) + chip(282, 66, 214, "SCREW LOOSE", 0.2, GRN, GRN)
          + chip(524, 66, 214, "BATTERY OUT", 0.3, OR, OR) + '''
<text class="w a" data-t="0.6" x="40" y="230" style="font-size:30px">"Caliper-ஐ jaws 0.2–2 mm திறந்து,</text>
<text class="w a" data-t="0.6" x="40" y="276" style="font-size:30px"> locking screw இறுக்காமல் store;</text>
<text class="w a" data-t="0.6" x="40" y="322" style="font-size:30px"> நீண்ட நாள் என்றால் battery வெளியே."</text>
<text class="m a" data-t="1.0" x="40" y="450" style="font-size:22px">MITUTOYO E12024 p.8 · SCHEMATIC</text>''',
      cta=True, cta_t=1.6),
])

REELS = [R77, R78]
