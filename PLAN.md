# Reel plan and status

Statuses: `live` · `approved` (publish time set) · `draft` (spec + caption committed, awaiting Johnny) · `queued`.
Number = reel ID used in file names. Update this file in the same commit as any status change.

## Published / approved
| ID | Topic | Status |
|---|---|---|
| 01 | Milling versus turning | live |
| 02 | Reading a drawing | live |
| 03 | Explain your setup | live |
| 04 | Types of offsets | live |
| 05 | G43 H-offset check | live |
| 06 | Spindle RPM formula | live |
| 07 | Feed rate formula | live |
| 08 | Climb vs conventional milling | live |
| 09 | G41 vs G42 | live |
| 10 | G81 / G83 / G73 drilling cycles | live |
| 11 | Rigid tapping feed | live |
| 12 | Caliper: resolution vs accuracy | live |
| 13 | G02/G03 I, J arc centre (Haas mill example) | live – 2 Nov 2026 |
| 14 | Toolholder runout (TIR) | live – 2 Nov 2026 |
| 15 | Reading a metric micrometer | live – 3 Nov 2026 |
| 16 | Thermal drift: morning vs afternoon part | live – 3 Nov 2026 |
| 17 | G90 vs G91 (Haas mill example) | live – 5 Nov 2026 13:05:05 IST · [permalink](https://www.instagram.com/reel/DfWgcDRAgn_/) · hook: cold-open demo · spec batchG.py |
| 18 | 0.01 mm = ? µm | live – 5 Nov 2026 19:31:43 IST · [permalink](https://www.instagram.com/reel/DfXMrK8DrTi/) · hook: countdown quiz · spec batchG.py |

## Batch 6–15 Nov recovery (all times IST)

Content approved in the 5 Nov audit; Johnny directly confirmed the recovery schedule on 14 Nov. The originals uploaded on 15 Nov are preserved under `files/` at commit `e146b933aba38c315f4fcdae73e656492cbf05d3`.

Recovery source base: `https://raw.githubusercontent.com/pauljohnny-jny/genesis-ig-reels/e146b933aba38c315f4fcdae73e656492cbf05d3/files/`. Use `reels/<file>.mp4` and `captions/<file>.txt` relative to this base. Verify exact bytes against `files/reels/SHA256SUMS_batch_19-38_approved.txt` (v2). Root-level media paths are not the source for this recovery batch. Hosting and all 46 package checksums verified on 15 Nov. All 20 confirmed live on @genesis.managementsolutions on 15 Nov (owner media ID, permalink, time and approved caption reconciled 16 Nov).
| ID | Topic | Status | Length | Hook | CTA | Spec |
|---|---|---|---|---|---|---|
| 22 | What Ra 1.6 means | live – 15 Nov 2026 06:01:57 IST · [permalink](https://www.instagram.com/reel/Dfvf9hwDSzq/) (recovery batch, approved caption matched) | 20 s | countdown quiz | SAVE | batchH.py |
| 19 | Reading a metric vernier caliper (0.02 mm) | live – 15 Nov 2026 06:20:14 IST · [permalink](https://www.instagram.com/reel/DfviAvVoBdu/) (recovery batch, approved caption matched) | 30 s | wrong vs right | SAVE | batchH.py |
| 29 | H7 in plain words (ISO 286) | live – 15 Nov 2026 06:38:20 IST · [permalink](https://www.instagram.com/reel/DfvkECJjZRO/) (recovery batch, approved caption matched) | 30 s | interview question | SAVE | batchJ.py |
| 20 | Reading a dial indicator (counter + pointer) | live – 15 Nov 2026 06:55:37 IST · [permalink](https://www.instagram.com/reel/DfvmEZFCvqz/) (recovery batch, approved caption matched) | 20 s | cold-open demo | SAVE | batchH.py |
| 28 | Inch ↔ mm (25.4 exactly; Haas G20/G21) | live – 15 Nov 2026 07:13:32 IST · [permalink](https://www.instagram.com/reel/DfvoHXvkSSD/) (recovery batch, approved caption matched) | 21 s | countdown quiz | SAVE | batchI.py |
| 24 | Tool wear: flank vs crater vs BUE | live – 15 Nov 2026 07:31:23 IST · [permalink](https://www.instagram.com/reel/DfvqKPdiLdz/) (recovery batch, approved caption matched) | 30 s | interview question | SAVE | batchI.py |
| 21 | GO / NO-GO plug gauge | live – 15 Nov 2026 07:50:29 IST · [permalink](https://www.instagram.com/reel/DfvsW9jFEFJ/) (recovery batch, approved caption matched) | 30 s | interview question | SEND | batchH.py |
| 30 | What M10 × 1.5 means | live – 15 Nov 2026 08:07:40 IST · [permalink](https://www.instagram.com/reel/DfvuVJYHIXD/) (recovery batch, approved caption matched) | 20 s | countdown quiz | SAVE | batchJ.py |
| 25 | Chatter and tool stick-out | live – 15 Nov 2026 08:25:51 IST · [permalink](https://www.instagram.com/reel/DfvwYeAjW9-/) (recovery batch, approved caption matched) | 20 s | cold-open demo | SEND | batchI.py |
| 23 | Height gauge: zero on the plate | live – 15 Nov 2026 08:43:34 IST · [permalink](https://www.instagram.com/reel/Dfvyaa0Epz1/) (recovery batch, approved caption matched) | 30 s | cold-open demo | SAVE | batchH.py |
| 31 | Tap drill size for a cut tap (D − P) | live – 15 Nov 2026 09:02:13 IST · [permalink](https://www.instagram.com/reel/Dfv0i2cDP9J/) (recovery batch, approved caption matched) | 30 s | wrong vs right | SEND | batchJ.py |
| 33 | Edge finder vs probe | live – 15 Nov 2026 09:20:44 IST · [permalink](https://www.instagram.com/reel/Dfv2thnAJvS/) (recovery batch, approved caption matched) | 20 s | interview question | SAVE | batchJ.py |
| 34 | Feed / rapid override check (Haas mill example) | live – 15 Nov 2026 09:37:37 IST · [permalink](https://www.instagram.com/reel/Dfv4lmrD0P5/) (recovery batch, approved caption matched) | 20 s | cold-open demo | SEND | batchK.py |
| 26 | Roughing vs finishing | live – 15 Nov 2026 09:56:01 IST · [permalink](https://www.instagram.com/reel/Dfv6sgKHALG/) (recovery batch, approved caption matched) | 30 s | wrong vs right | SAVE | batchI.py |
| 35 | G17 / G18 / G19 planes (Haas mill example) | live – 15 Nov 2026 10:14:06 IST · [permalink](https://www.instagram.com/reel/Dfv8wzQGQWS/) (recovery batch, approved caption matched) | 30 s | countdown quiz | SAVE | batchK.py |
| 27 | Coolant and chip evacuation | live – 15 Nov 2026 10:32:00 IST · [permalink](https://www.instagram.com/reel/Dfv-0CilLRU/) (recovery batch, approved caption matched) | 20 s | cold-open demo | SAVE | batchI.py |
| 38 | 5S on the shop floor | live – 15 Nov 2026 10:49:56 IST · [permalink](https://www.instagram.com/reel/DfwA7b0k885/) (recovery batch, approved caption matched) | 20 s | countdown quiz | SAVE | batchK.py |
| 32 | Tramming a vise with a dial indicator | live – 15 Nov 2026 11:08:18 IST · [permalink](https://www.instagram.com/reel/DfwC-lSk0sH/) (recovery batch, approved caption matched) | 30 s | cold-open demo | SAVE | batchJ.py |
| 36 | Haas safe-start line | live – 15 Nov 2026 11:25:57 IST · [permalink](https://www.instagram.com/reel/DfwE_PeiZx7/) (recovery batch, approved caption matched) | 30 s | wrong vs right | SAVE | batchK.py |
| 37 | "Tell me about your machine" | live – 15 Nov 2026 19:32:41 IST · [permalink](https://www.instagram.com/reel/Dfw8rxoCMdS/) (recovery batch, approved caption matched) | 30 s | interview question | SEND | batchK.py |

## Approved: live or scheduled (vidIQ native schedule is pending, not live, until reconciled)
| ID | Topic | Status | Length | Hook | CTA | Spec |
|---|---|---|---|---|---|---|
| 39 | Proving out a new program (Haas mill example) | live – 19 Nov 2026 09:00:27 IST · [permalink](https://www.instagram.com/reel/Df6Hk2BitOI/) (approved caption matched) | 28.6 s | cold-open demo | SAVE | batchL.py |
| 40 | Running an outdated program: drawing rev vs program rev | live – 19 Nov 2026 19:30:34 IST · [permalink](https://www.instagram.com/reel/Df7Pr_SEgQJ/) (approved caption matched) | 28.2 s | countdown quiz | SEND | batchL.py |
| 41 | Clearance hole for an M8 bolt (ISO 273: 8.4 / 9 / 10 mm) | live – 20 Nov 2026 09:00:33 IST · [permalink](https://www.instagram.com/reel/Df8sX3Ygs02/) (approved caption matched) · MP4 in reels/ | 28.2 s | wrong vs right | SAVE | batchM.py |
| 42 | Dial test indicator cosine error (30° → × 0.87, Mitutoyo DTI manual) | live – 20 Nov 2026 19:31:31 IST · [permalink](https://www.instagram.com/reel/Df90kT9CbkV/) (approved caption matched) · MP4 in reels/ | 28.2 s | cold-open demo | SAVE | batchM.py |
| 43 | Reaming stock allowance: Ø10 reamer → Ø9.8 drill (Sandvik P1 table, 0.2 mm) | live – 22 Nov 2026 09:00:28 IST · [permalink](https://www.instagram.com/reel/DgB19d1DNvd/) (approved caption matched) · MP4 in reels/ | 28.2 s | wrong vs right | SAVE | batchN.py |
| 44 | Caliper: measure close to the beam (Abbe's principle, Mitutoyo 0.008 mm example) | live – 22 Nov 2026 19:31:48 IST · [permalink](https://www.instagram.com/reel/DgC-N0qlc0y/) (approved caption matched) · MP4 in reels/ | 28.2 s | cold-open demo | SAVE | batchN.py |
| 46 | Blind-hole tapping: drill ≥ thread + chamfer + 1 pitch (Kennametal Tech Tip #65; M8 × 1.25 → 17 mm) | live – 23 Nov 2026 19:31:33 IST · [permalink](https://www.instagram.com/reel/DgFi-exmfsb/) (approved caption matched) · MP4 in reels/ | 28.2 s | cold-open demo | SEND | batchO.py |
| 45 | Thread plug gauge GO / NOT GO: GO full length, NOT GO ≤ 2 turns at each accessible end, short-thread rule, minor Ø checked separately (ISO 1502:1996) | live – 1 Dec 2026 09:00:33 IST · [permalink](https://www.instagram.com/reel/DgZBHW8CE3_/) (approved caption matched) · MP4 in reels/ | 28.2 s | interview question | SAVE | batchO.py |
| 47 | ISO material groups P M K N S H and colour codes (ISO 513:2012; K = cast iron, red; K10 vs K30 within the K01–K40 range) | live – 1 Dec 2026 19:31:27 IST · [permalink](https://www.instagram.com/reel/DgaJUyFoGBc/) (approved caption matched) · MP4 in reels/ | 28.2 s | countdown quiz | SAVE | batchP.py |
| 48 | Bore gauge: zero in the setting ring at the deepest point; read at the widest clockwise swing; 60.00 + (−0.07) = Ø59.93 (Mitutoyo bore gage manual) | live – 30 Nov 2026 09:00:31 IST · [permalink](https://www.instagram.com/reel/DgWcU11Shcf/) (approved caption matched) · MP4 in reels/ | 28.2 s | cold-open demo | SAVE | batchQ.py |
| 49 | Spot drill angle > drill point angle (ISCAR: > proper, = acceptable, < improper; 118° drill → 120° spot as example) | live – 30 Nov 2026 19:32:16 IST · [permalink](https://www.instagram.com/reel/DgXkn1BhaRL/) (approved caption matched) · MP4 in reels/ | 28.2 s | countdown quiz | SAVE | batchQ.py |
| 50 | ER collet: insert the shank to full length if possible, never less than 2/3 of the collet bore length (REGO-FIX ER catalogue; 30 mm × 2/3 = 20 mm example) | live – 2 Dec 2026 09:01:29 IST · [permalink](https://www.instagram.com/reel/DgbmBHGzCbF/) (approved caption matched) · MP4 in reels/ | 28.2 s | cold-open demo | SEND | batchR.py |
| 51 | ISO 13715 edge symbol: + passing permitted, − undercut required, ± only with a size; −0.3 = undercut 0…0.3, no burr (ISO 13715:2017 §4.2–4.3) | live – 2 Dec 2026 19:31:28 IST · [permalink](https://www.instagram.com/reel/DgcuHuuB2id/) (approved caption matched) · MP4 in reels/ | 28.2 s | wrong vs right | SAVE | batchR.py |
| 53 | Position frame ⌖ Ø0.1 \| A \| B \| C: Ø = cylindrical zone, axis within 0.05 of true position; 2 × √(ΔX² + ΔY²) ≤ 0.1; datum order left → right (ISO 1101, Zeiss ISO 1101 poster) | live – 3 Dec 2026 19:32:37 IST · [permalink](https://www.instagram.com/reel/DgfTBDrPodD/) (approved caption matched) · MP4 in reels/ | 28.2 s | countdown quiz | SAVE | batchS.py |
| 52 | Vise setup: tighten, tap the part down with a soft hammer until both parallels cannot be moved by hand; same-size pair, only as high as needed (US Army OD1644; Kurt vise manual) | live – 3 Dec 2026 09:00:29 IST · [permalink](https://www.instagram.com/reel/DgeKtHtMqiJ/) (rev 2, approved caption matched) · MP4 in reels/ | 28.2 s | cold-open demo | SEND | batchS.py |
| 54 | Thread milling vs tapping: Sandvik first-choice cases (tough/long-chip material, near blind-hole bottom, costly or thin-walled part); one thread mill for several Ø of the same pitch; needs simultaneous X, Y, Z (Sandvik C-2920-031 pp.35–37, 70) | live – 4 Dec 2026 09:00:29 IST · [permalink](https://www.instagram.com/reel/DggvgGKNG_G/) (approved caption matched) · MP4 in reels/ | 28.2 s | interview question | SAVE | batchT.py |
| 55 | 25–50 mm micrometer: check on the 25 mm setting standard, reads 25.00 not 0.00; closing the faces is a 0–25 mm check only (Mitutoyo E12024 p.7, B-section catalogue, 99MAA031M) | live – 4 Dec 2026 19:32:18 IST · [permalink](https://www.instagram.com/reel/Dgh3zqYTm-v/) (approved caption matched) · MP4 in reels/ | 28.2 s | wrong vs right | SAVE | batchT.py |
| 57 | Gauge block stack: fewest blocks, thick blocks, start from the last digit; 41.125 = 1.005 + 1.12 + 14 + 25 (Mitutoyo Quick Guide p.E-33, Series 516 103-block set); clean, burr check, wring | live – 5 Dec 2026 19:33:05 IST · [permalink](https://www.instagram.com/reel/DgkcpnLv0Tv/) (approved caption matched) · MP4 in reels/ | 28.2 s | wrong vs right | SEND | batchU.py |
| 56 | Recap quiz: cut-tap drill D − P as a rule of thumb (M10 × 1.5 → 8.5), dial indicator counter 1 + pointer 35 → 1.35 mm, vernier 16 + 12 × 0.02 → 16.24 mm (sources of Reels 31, 20, 19) | live – 5 Dec 2026 09:01:31 IST · [permalink](https://www.instagram.com/reel/DgjUYrYy3EJ/) (rev 2, approved caption matched) · MP4 in reels/ | 28.2 s | countdown quiz | SAVE | batchU.py |
| 58 | Face milling cutter position: off-centre (thick entry, thin exit chip, down milling), not on the centre line (thick exit chip, vibration risk); Dc = 1.2–1.5 × ae, ae 80 → Ø100 (Sandvik Coromant "Cutter path and chip formation", "Face milling") | live – 6 Dec 2026 09:00:35 IST · [permalink](https://www.instagram.com/reel/Dgl5GFTiaqi/) (approved caption matched) · MP4 in reels/ | 28.2 s | interview question | SAVE | batchV.py |
| 59 | Countersink for ISO metric countersunk screws: ISO 10642 head 90°–92° (M2–M20) → 90° seat, not 82° (inch flat head, ASME B18.3); 82° seat touches only at the rim; Unbrako metric > M20 60°–62° (ISO 10642:1997 Fig. 1; Unbrako catalogue) | live – 6 Dec 2026 19:32:00 IST · [permalink](https://www.instagram.com/reel/DgnBXEVPet-/) (approved caption matched) · MP4 in reels/ | 28.2 s | wrong vs right | SEND | batchV.py |
| 60 | Screw pitch gauge: the leaf whose teeth sit with no gap (no light) gives the pitch; M8 → 1.25 leaf, not 1.5; metric leaf = mm crest to crest, inch leaf = TPI; 20 TPI = 25.4 ÷ 20 = 1.27 mm ≈ 1.25, 10 × 0.02 = 0.2 mm → check the full leaf length (Starrett screw pitch gages; Mitutoyo 188-122) | live – 7 Dec 2026 09:00:29 IST · [permalink](https://www.instagram.com/reel/Dgod4rcgaKE/) (approved caption matched) · MP4 in reels/ | 28.2 s | cold-open demo | SAVE | batchW.py |
| 61 | Counterbore for an M8 socket head cap screw: Ø14.25 (p.83); Ø13 = head Ø max → no guaranteed clearance; 8.4 = close-fit drill; head projects if actual seated head height > actual depth – design for H max 8.0 + tolerance, drawing governs (Unbrako catalogue pp.38, 83) | live – 7 Dec 2026 19:33:02 IST · [permalink](https://www.instagram.com/reel/DgpmRnjNDJz/) (rev 2, approved caption matched) · MP4 in reels/ | 28.2 s | countdown quiz | SAVE | batchW.py |
| 62 | Metal removal rate in milling: Q = ap × ae × vf ÷ 1000 (cm³/min); 2 × 20 × 500 = 20 000 mm³/min → 20 cm³/min, not 20 000; vf × 2 → Q × 2 (Sandvik Coromant milling formulas) | live – 8 Dec 2026 09:00:24 IST · [permalink](https://www.instagram.com/reel/DgrCrafRmxj/) (approved caption matched) · MP4 in reels/ | 28.2 s | wrong vs right | SEND | batchX.py |
| 63 | Caliper inside measurement: inside Ø → read the MAXIMUM (off-centre jaws measure a chord, L = 2√(R² − e²): Ø20, e 2 → 19.60, e 0 → 20.00); groove width and depth → read the MINIMUM (tilt reads more); insert jaws as deep as possible (Mitutoyo Quick Guide E11003 p.21) | live – 8 Dec 2026 19:32:31 IST · [permalink](https://www.instagram.com/reel/DgsLApzgho1/) (approved caption matched) · MP4 in reels/ | 28.2 s | interview question | SAVE | batchY.py |
| 64 | Micrometer parallax: look directly at the index line; an angled view reads the next thimble line (6.25 → 6.24, 0.01 mm off); same rule for vernier (JIS step ≤ 0.3 mm), dial calipers, height gauges (Mitutoyo E11003 pp.10, 21; E12024) | approved 7 Dec (ChatGPT exact-version approval under Johnny's delegation, Hard rule 1) – vidIQ schedule 9 Dec 2026 09:00 IST (pending, not live) · MP4 in reels/ | 28.2 s | cold-open demo | SEND | batchY.py |
| 66 | Face mill entering angle and chip thickness: 90° fz = hex; 45° fz = 1.4 × hex → hex 0.10 needs fz 0.14, fz 0.10 gives hex ≈ 0.07; factors 90° 1.0, 75° 1.0, 65° 1.1, 45° 1.4, 10° 5.8 (Sandvik Coromant "Entering angle and chip thickness in milling") | approved 8 Dec (ChatGPT exact-version approval under Johnny's delegation, Hard rule 1) – vidIQ schedule 10 Dec 2026 09:00 IST (pending, not live) · MP4 in reels/ | 28.2 s | wrong vs right | SEND | batchZ.py |

Open item: the approved MP4s for 39–40 are not yet in `reels/` (scheduled from the vidIQ-hosted copies). Add them unchanged when the bytes are available.

## Drafts awaiting approval (proposed slots IST)
| ID | Topic | Status | Length | Hook | CTA | Spec |
|---|---|---|---|---|---|---|
| 65 | Micrometer constant-force device: close with the ratchet / friction thimble, not hand force on the thimble (Mitutoyo E11003 p.10 items 6, 8); zero check: ratchet stop 1.5–2 turns, 3–5 times (Mitutoyo E12024 pp.6–7); ratchet stop / friction thimble / ratchet thimble (E11003 p.7) | draft – proposed 9 Dec 2026 19:30 IST (private vidIQ draft, not scheduled) | 28.2 s | countdown quiz | SAVE | batchZ.py |

## Queue – from 26 Nov 2026 (two a day, 09:00 and 19:30 IST)
Take topics in this order; IDs are assigned when produced (next is 67). Slot dates below are targets and now run about a day later than written (45 rev 3 and 47 rev 2 re-slotted to 25 Nov after the 23 Nov audit; 24 Nov slots unused). Each line: target slot · topic and angle · hook · CTA · source to verify against. The producer verifies every teaching point at production (Hard rule 4); if a point can't be verified, simplify it or take the next topic and say why. Order avoids two of the same hook or subject back to back.
- Added 8 Dec · Micrometer storage: faces open 0.1–1 mm, never stored clamped; out of direct sunlight, low humidity (not next to Reels 64–65) · wrong vs right · SAVE · Mitutoyo E11003 p.10 item 10
- Added 8 Dec · Face mill entry: reduce feed to 50 % until fully engaged, or roll into the cut (clockwise) to avoid a thick exit chip · cold-open demo · SEND · Sandvik Coromant "Cutter path and chip formation in milling"
- Added 8 Dec · Height gauge: lower the slider slowly until the scriber just touches; excessive downward force can lift the base off the plate · interview question · SAVE · Mitutoyo E11003 (height gages, general notes)
- Added 4 Dec · Spot-facing vs counterboring: what each is for on a drawing · interview question · SEND · ISO 129 / maker drawing guide (deferred 6 Dec: only secondary sources found for the spotface definition/symbol from the producer session; produce when an official standard or maker document can be read, and not next to Reel 61)
- Skipped 8 Dec: caliper moving-jaw tilt (0.01 in 50 mm, 40 mm jaw → 0.008 mm) – the same Mitutoyo example is already Reel 44.

Later: Reference temperature 20 °C (skipped 3 Dec as a near-duplicate of Reel 16, which already shows the 20 °C reference and the 100 mm × 10 °C steel example; produce only with a clearly different angle). G28 Z0 vs G91 G28 Z0 (deferred 30 Nov: Haas pages return 403 from the producer session, so the Haas text could not be read and verified here; produce when they can be). Setting Z with a gauge block – subtract the block height (Haas mill example) · wrong vs right · SAVE · Haas mill operator's manual + Setting 64 (deferred 22 Nov: Haas manual pages could not be read from the producer session, so the Haas-specific offset steps were not verified; produce when they can be). Probing a work offset in detail (cycle updates or only reports, by system – Renishaw / Haas probing docs); builder-specific M-codes (beyond common M-codes, check the manual).
