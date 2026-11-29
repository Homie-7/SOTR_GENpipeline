# REGISTER — SOTR

Source of truth. If an asset isn't on this list and approved, it can't be used as a
reference or delivered.

**Naming:** `@loc_SOTR_<world>_<wall>_s9_v<N>` (e.g. `@loc_SOTR_salon_C_s9_v1`) ·
`@fig_SOTR_judge_s9_v<N>` · states and loops go before `_s9`: `_dark`, `_loop` (e.g.
`@loc_SOTR_salon_R_loop_s9_v1`). New versions never overwrite old ones.
**Files (Homie, 2026-09-24): renamed and filed the moment an asset is approved.** The file is
the tag **without the `@`**. The `@` is for prompts and the register, never a filename.
Unapproved takes sit in `03_TESTS_IN_PROGRESS/` as `<PROMPT-ID>_v<N>` (the prompt version that made them), and
rejected takes move to `04_REJECTED/` under the same name. A comp-ready render sits beside its
source as `<tag>_comp.mov`.

**Status:** `draft` → `testing` → `approved` → `retired`. A wall is only `approved` once
its three-wall seam check passes (`STAGE.md`).

---

## Prompts ready, nothing generated yet (2026-09-21)

Not assets. Nothing below can be used as a reference until it's generated, logged and
approved. Run in `PIPELINE.md` order; each row waits for the one it depends on.

| ID | Prompt | Tag it will get | Waits for |
|---|---|---|---|
| ~~S9-SAL-ROOM~~ | `prompts/S9-SAL-ROOM.txt` v2 | `@loc_SOTR_salon_room_s9_v1` | **approved 2026-09-22 — see Wall plates below** |
| ~~S9-SAL-R~~ | `prompts/S9-SAL-R.txt` v3, NBP reference-led | `@loc_SOTR_salon_R_s9_v1` | **approved 2026-09-23 — see Wall plates below** |
| ~~S9-SAL-L, S9-SAL-C~~ | retired | — | not needed — the salon is confirmed to a single wall (RIGHT). S9-SAL-L.txt was the same portrait-wall content, retagged; S9-SAL-C.txt (mirror wall) is unused |
| ~~S9-SAL-R-DARK~~ | `prompts/S9-SAL-DARK.txt` v2 (light direction fixed 2026-09-23), NBP edit | `@loc_SOTR_salon_R_dark_s9_v1` | **approved 2026-09-23 — see Wall plates below**. The template's other tags (`{C,L}`) stay unused — salon never shows those walls |
| ~~S9-STU-L~~ | `prompts/S9-STU-L.txt` v1, NBP reference-led, new composition | `@loc_SOTR_studio_L_s9_v1` | **approved 2026-09-23 — see Wall plates below** |
| ~~S9-STU-C, S9-STU-R~~ | retired | — | not needed — the studio is confirmed to a single wall (LEFT). The canvas (was C) is now that wall's whole content; the window wall (was R) is unused |
| ~~S9-CRT-FIG~~ | `prompts/S9-CRT-FIG.txt` v4 | `@fig_SOTR_judge_s9_v1` | Judge silhouette. Naval officer of 1817, frontal, bare featureless head, gavel raised, scroll. Black on bone-white, 9:16, 1536x2752 | **approved** 2026-09-22 | Asset v1, from prompt v4 (v1-v3 failed: wrong institution, then Napoleon, then faces). NBP, no reference. Variant 3 of 4, picked by Homie on head shape; others in `04_REJECTED/`. **Full-resolution check (2026-09-22):** head edge clean, no features; gavel clear of the head; epaulettes solid black on this variant, so the predicted fringe fix is not needed. **COMP FIX DONE 2026-09-22 (Homie): white V at the throat filled black, checked clean at full resolution.** The file in `SOTR_MEDIA` is the fixed version; the raw generation is in Higgsfield history only. Why it mattered: Black figure + long coat + bare head + white notch at the throat reads as a clerical collar; invisible at Q1, centre-wall at Q3. Fixed in the comp, not regenerated. No stress test: written for characters that must survive motion; this is a locked-camera two-tone silhouette (project files over `house-rules`, per `CLAUDE.md`). Next use: first frame of S9-CRT-STRIKE (VID) |

## Wall plates

| Tag | World | Wall | Seam check | Status | Notes |
|---|---|---|---|---|---|
| `@loc_SOTR_salon_room_s9_v1` | Salon | ROOM (reference only, never projected) | n/a | **approved** | Soul Cinema 21:9 2k, batch 4, var 3 of 4 picked. 2528x1088. No chandelier (cut — script only says "an ornate Louis XIV Salon"; the chandelier never lands on a wall and its mirror reflection was the hardest thing in the room to loop). Mirror reads as quiet old glass. Ivory-and-gold palette confirmed, not gold walls. Portrait wall carries the frame the real Gerard gets composited into — placeholder face reads generic/feminine, irrelevant once composited. Saved `SOTR_MEDIA/02_APPROVED_BUILDING_BLOCKS/stills/loc_SOTR_salon_room_s9_v1.png` |
| `@loc_SOTR_studio_room_s9_v2` *(retagged 2026-09-24, was filed as `_v1` under an `@` filename; the daylight version is the real v1)* | Studio | ROOM (reference only, never projected) | n/a | **approved 2026-09-23** | Soul Cinema 21:9 2k, batch 4, var 1 of 4 (regenerated from `prompts/S9-STU-ROOM.txt` v3, night/candlelight). 2528x1088. Full-res check clean: correct dark night sky + point of light through the window, single candle + red-stained rag on the sill, light dies to umber toward the far corner. Left wall: plaster cast hand and a clearly recognizable small wooden raft model. Right wall: pinned charcoal limb studies read as a legible grid. **Supersedes the 2026-09-22 daylight approval** (see LOG.md 2026-09-22 — a Gantt task in our own workstream and the sound brief both described the scene as "two in the morning" / "moonlit window", neither of which is in the script). Saved `SOTR_MEDIA/02_APPROVED_BUILDING_BLOCKS/stills/loc_SOTR_studio_room_s9_v2.png`; the superseded daylight generation is the true **v1**, kept as `loc_SOTR_studio_room_s9_v1.png` (now on the T9 only) for reference — do not use as a wall-prompt source. Canvas proportion note (~1.23:1 vs real 1.46:1) still applies to `S9-STU-L` |
| `@loc_SOTR_salon_R_s9_v1` | Salon | RIGHT (the salon's one active wall) | n/a — solo wall, no neighbour to match | **approved 2026-09-23** | NBP 4:3 2k, batch 4, var "four" picked (no floor visible, ornate dado, corner + full cornice in frame; vars "one"/"two" showed floor, var "three" had blank/plain dado throughout). 2400x1792. **Two-pass review:** first pass caught 3 of 4 below-dado panels rendered ornate against the room master's plain treatment — Homie's first touch-up went the wrong direction (made the 4th panel ornate to match); corrected on the second pass to plain, matching the room master. Portrait frame proportion ~1.52:1 vs the real Gérard's 1.443:1 — acceptable, it's a placeholder (see `S9-SAL-R-PORTRAIT`, not yet composited). Corner pilaster garland checked against the room master's own corner treatment — matches, and is continuous trim, not a discrete object, so the 300mm seam clearance doesn't apply (`STAGE.md`). Sconces soft and even, not blown out. Saved `SOTR_MEDIA/02_APPROVED_BUILDING_BLOCKS/stills/loc_SOTR_salon_R_s9_v1.jpg` |
| `@loc_SOTR_salon_R_dark_s9_v1` | Salon | RIGHT, DARK state | n/a — solo wall | **approved 2026-09-23** | NBP edit of the approved LIT `S9-SAL-R`, batch 4, "16" picked. 2000x1493. Candles correctly unlit (white wax, dark wick, no flame) in all four variants. Dado stayed plain, matching the approved LIT plate — no reversion to ornate. Corner-with-back-wall position preserved at the frame's left edge. **Known deviation:** the fixed prompt asked for the cool dusk light to read strongest at the LEFT edge (toward the corner/window side); measured brightness on all four variants came back brighter on the RIGHT instead — subtle (2 to 14 points of 255, "16" is the most balanced at ~2) but consistently the wrong direction. Treated as comp-correctable (`PIPELINE.md` already treats room-wide light shifts as a master-comp pass, not a generation-exact requirement) rather than blocking approval. Saved `SOTR_MEDIA/02_APPROVED_BUILDING_BLOCKS/stills/loc_SOTR_salon_R_dark_s9_v1.jpg` |
| `@loc_SOTR_studio_L_s9_v1` | Studio | LEFT (the studio's one active wall) | n/a — solo wall, no neighbour to match | **approved 2026-09-23** | NBP 4:3 2k, batch 4, ref: approved night-light room master. Light falloff direction correct in all four variants (candle side brighter, dying to umber toward the far edge — measured, not eyeballed). **Two-pass fix:** original batch all showed visible floor below the canvas's support blocks, against "no floor visible below the skirting." Homie's first re-crop removed the floor centrally but left a sliver visible in the bottom corners beside the canvas. Final crop trims the frame's bottom edge to the base of the support blocks — verified floor-free at full resolution, in the corners specifically, not just centrally. Comp-cropped, not regenerated (locked-camera static architectural plate, no motion to preserve). Canvas measures ~1.28:1 against the real 1.46:1 target — same known, non-blocking drift already flagged on the room master. **The original uncropped generation is kept at `SOTR_MEDIA/04_REJECTED/loc_SOTR_studio_L_s9_v1_uncropped.jpeg`, at Homie's request — do not delete.** Final saved as `SOTR_MEDIA/02_APPROVED_BUILDING_BLOCKS/stills/loc_SOTR_studio_L_s9_v1.jpg` |

## Loops

| Tag | From plate | Loop method | Length | Status | Notes |
|---|---|---|---|---|---|
| `@loc_SOTR_salon_R_loop_s9_v1` | `@loc_SOTR_salon_R_s9_v1` | **crossfade in the comp** (Seedance 2.5 has no end-frame slot): frames 12-240, 1.5 s (36-frame) crossfade. Wrap-around seam measured quieter than a normal frame step | 10.04 s source · **8.04 s cycle** | **approved 2026-09-24 (Homie, preview B)** | Seedance 2.5, References, 4:3 -> 1664x1248, 24 fps, HEVC 10-bit, audio populated (scratch). Camera locked (0 px), portrait still, six flames stable. Source: `SOTR_MEDIA/02_APPROVED_BUILDING_BLOCKS/clips/loc_SOTR_salon_R_loop_s9_v1.mp4` (renamed from `S9-SAL-R-LOOP.mp4`, sha256 889da4b3…, unchanged). **Post additions (PIPELINE 7c), all in `tools/loop_halo.py --boost 3 --skip 12 --xfade 36`:** (1) drop frames 0-11 (frame 0 is the reference image); (2) cancel the ~3% slow dimming with a per-pixel linear gain; (3) **halo flicker boosted 3x** (only the blurred, large-scale light change; the flames and grain are untouched). Halo swing goes from ~3 to ~9/255, far panels stay ~2; (4) crossfade loop. **Comp master:** `SOTR_MEDIA/02_APPROVED_BUILDING_BLOCKS/clips/loc_SOTR_salon_R_loop_s9_v1_comp.mov`, ProRes 422 HQ 10-bit, 1664x1248, 193 frames, one cycle, loops end to end. Rebuild with the command above if the plate or amplitude changes |
| `@loc_SOTR_studio_L_loop_s9_v1` | `@loc_SOTR_studio_L_s9_v1` | crossfade by `loop_halo.py --boost 1 --skip 12 --xfade 36` (it also cancels v2's drift) | 10.04 s source · **8.04 s cycle** | **approved 2026-09-24 (Claude, on Homie's delegation of taste calls)** | `SOTR_MEDIA/02_APPROVED_BUILDING_BLOCKS/clips/loc_SOTR_studio_L_loop_s9_v1.mp4` (was `S9-STU-L-LOOP_v2.mp4`, sha256 5351f5ec…). Seedance 2.5, References, 4:3 1664x1248. Lock 0 px, framing identical to the plate, candle pool swing ~26-28%. **Comp master:** `loc_SOTR_studio_L_loop_s9_v1_comp.mov` (ProRes 422 HQ 10-bit, 193 frames). Wrap step 1.11, at the clip's own fastest dip (1.19). v1 (near-still) in `04_REJECTED/`. Fragment edge: `render_wall.py --fragment-edge right --fragment-width 0.14` |
| `@loc_SOTR_salon_R_snuff_s9_v1` | the approved comp loop (Sequel continuation) | none needed: continues the loop natively | 5.0 s, 120 frames | **approved 2026-09-24 (Claude, delegated by Homie)** | `SOTR_MEDIA/02_APPROVED_BUILDING_BLOCKS/clips/loc_SOTR_salon_R_snuff_s9_v1.mp4` (was `S9-SAL-R-SNUFF_v7_B`, sha256 9dd87ec4…). The salon's exit: left sconce out at 0.79 s, right at 1.75 s, thin pale threads nearly clear by 5 s, ends in dark dusk. Join into it: 0 px, within 2%. Prompt `S9-SAL-R-SNUFF.txt` v7. v8 (smoke deadline) was worse and is in `04_REJECTED/`. Carries the placeholder portrait: Gérard goes on via `tools/render_wall.py` |
| `@loc_SOTR_salon_R_reveal_s9_v1` | the approved comp loop (Prequel, ends on its first frame) | none needed: leads into the loop natively | 5.0 s, 120 frames | **approved 2026-09-24 (Claude, delegated by Homie)** | `SOTR_MEDIA/02_APPROVED_BUILDING_BLOCKS/clips/loc_SOTR_salon_R_reveal_s9_v1.mp4` (sha256 4734dde3…). The salon's entry: dusk, then the candles light one at a time (left sconce, then right), the room warms to the loop's light. Replaces the planned comp reveal from DARK. Prompt `S9-SAL-R-REVEAL.txt` v1 |
| *(pending, LEAD)* `S9-SAL-R-SNUFF_v4_web5s` -> will be `@loc_SOTR_salon_R_snuff_s9_v1` | `@loc_SOTR_salon_R_s9_v1` (lit) | none. A one-shot exit, played once from a QLab cue; QLab holds the last frame (still dusk) | 5.05 s, 121 frames | **Homie: "I don't mind it." Awaiting approval** | `SOTR_MEDIA/03_TESTS_IN_PROGRESS/runner_up_takes/S9-SAL-R-SNUFF_v4_web5s.mp4` (sha256 4a63d26b…). Homie's own web run (prompt presumed v4, unconfirmed). Left out 0.79 s, right 1.71 s, thin dark threads gone by ~4 s. **Needs, before the show:** (1) Gérard composited over the placeholder portrait, darkening as the sconces go out (part of `S9-SAL-R-PORTRAIT`, Homie's comp); (2) the cut from the lit loop matched: frame 0 is 4 px off, and the dado/far-left panel are 16-22% darker (halos match). Hard cut vs 6-frame QLab crossfade previews were sent to Homie. Can't be solved by regeneration: this connector can't pin a first frame (`LOG.md` v6) |
| *(pending)* `S9-SAL-R-SNUFF_v4_probeA` | `@loc_SOTR_salon_R_s9_v1` (lit) | none. A one-shot exit clip, played once from a QLab cue, not looped | 4.05 s **probe**, not the 10 s candidate | **testing, awaiting Homie (taste). Blocked on the cut match** | `SOTR_MEDIA/03_TESTS_IN_PROGRESS/runner_up_takes/S9-SAL-R-SNUFF_v4_probeA.mp4` (sha256 b4195799…). Run by Claude through the connector, 2026-09-24. Left sconce out at 1.00 s, right at 2.00 s, no smoke while lit, dark curling incense-like threads rising ~1 m. **Known fault:** frame 0 sits 16 px low and ~11% darker than the lit loop, so a hard QLab cut would jump. The fix is undecided (`docs/NEW-SESSION.md`). Siblings: v4 B, v5 A and v5 B in `04_REJECTED/` |
| *(test, not an asset)* `S9-SAL-R-LOOP_v1_parity` | `@loc_SOTR_salon_R_s9_v1` | — | 10.05 s | **connector parity test, passed.** Not for use | `SOTR_MEDIA/03_TESTS_IN_PROGRESS/connector_test/S9-SAL-R-LOOP_v1_parity.mp4` (sha256 88222b60…). The approved prompt re-run through the connector to prove it matches the web app (`LOG.md`, `PIPELINE.md`). Keep it as the run-to-run variation sample for this prompt (about 5% darker than the approved take). A spare second take of the approved loop if Homie ever wants one |

**Renders (Homie, 2026-09-24: clean first, effects separate):**

| File | What | Status |
|---|---|---|
| `03_TESTS_IN_PROGRESS/superseded/loc_SOTR_salon_R_seq_s9_v1_clean_HOLDS-TBD.mov` | The salon wall, clean: reveal · comp loop x2 · snuff, Gérard composited throughout, no effects, no fades. ProRes 422 HQ 10-bit, 1664x1248, 626 frames (26.1 s), sha256 eb78a97e… | **structure master. Hold lengths are PLACEHOLDERS** until the beat timings exist; the final gets a new version, and this one is kept |
| `01_FINAL_FOR_SHOW/RIGHT_wall_SALON/loc_SOTR_salon_R_b2-3_s9_v1.mov` | **Salon, beats 2→3, the finished file** (LOOK D1-D3): reveal · lit hold (9 loop cycles, beat 2 ≈ 75 s) · snuff at the start of beat 3 · dusk held 35 s (beat 3's "salon dims"). Gérard throughout. 2,817 frames, 117.4 s, ProRes 422 HQ 10-bit, sha256 fb9d233c… | **v1, clean. Timing from script word counts; re-version if rehearsal differs** |
| `01_FINAL_FOR_SHOW/RIGHT_wall_SALON/loc_SOTR_salon_R_b8_s9_v1.mov` | **Salon, beat 8**: already lit (no reveal, D3), 1 loop cycle (~8 s, beat 8 ≈ 9 s) · snuff · 3 s dusk. 385 frames, 16.0 s, sha256 48645f69… | **v1, clean** |
| `01_FINAL_FOR_SHOW/RIGHT_wall_SALON/backup_pieces/loc_SOTR_salon_R_IN_s9_v1.mov` / `_HOLD_` / `_OUT_` | The safety set (D2), with Gérard: IN = reveal (120 f), HOLD = one seamless loop cycle (193 f, loops end to end), OUT = snuff (120 f). sha256 1eb7dd79… / 26b8282f… / e49867bd… | **v1, clean** (for a live operator if the actors run long or short) |
| `01_FINAL_FOR_SHOW/LEFT_wall_STUDIO/loc_SOTR_studio_L_b4_s9_v1.mov` / `_b6_` / `_b9_` | **Studio beats 4 / 6 / 9** (LOOK D4-D6): the approved candle loop (9 / 4 / 5 cycles ≈ 72 / 32 / 40 s) with the Raft on the canvas via `render_studio.py`, growing half → most → complete over each beat's first 20 s, the apex figure last. Beat 4: 1,737 frames (ee594550…); beat 6: 772 (7220becf…); beat 9: 965 (0887ea4a…) | **v1, clean.** The candle arc (6 flares, 9 steady and bright) is still the approved loop: new versions when the D6 variants are generated. Known: the unpainted apex reads as a slightly regular oval in beat 6 |
| `01_FINAL_FOR_SHOW/CENTRE_wall_COURT/fig_SOTR_judge_C_b3_s9_v1.mov` / `_b5_` / `_b7_` | **Court beats 3 / 5 / 7 on CENTRE** (LOOK World 3, D7-D9) via `render_court.py`, 1800x1080 (5:3), 24 fps: Q1 strike (b3, 40 s, 960 f) · Q2 strike, jump to Q3 on "Three!", Q3 strike on "Order!" (b5, 101 s, 2,424 f) · Q4 push-in strike, then the Q5 capper (the gavel alone fills the wall) and black (b7, 20 s, 480 f). Two-tone, epaulette fringe patched, the keyline kept, field falls to dark at L/R. sha256 b9d9ba09… / aedefdb2… / 4f90824d… | **v1, clean. Cue times estimated from the script (D1)** |
| `01_FINAL_FOR_SHOW/CENTRE_wall_COURT/backup_pieces/fig_SOTR_judge_C_strikeQ1_s9_v1.mov` … `strikeQ4` | One strike per size (raised · blow · held at the lens 1 s · back to raised), 117 frames each, for a live operator. sha256 d863b5cf… / c1cc8f71… / 8a56f7ed… / 201cb571… | **v1, clean** |

**SHOW FILES v2, 2026-09-25 (supersede every v1 row above; v1 files moved, checksummed, to
`03_TESTS_IN_PROGRESS/superseded/show_v1_silent/`, nothing deleted):**

| Files in `01_FINAL_FOR_SHOW/` | What changed from v1 | Status |
|---|---|---|
| `RIGHT_wall_SALON/loc_SOTR_salon_R_b2-3_s9_v2.mov`, `_b8_`, `backup_pieces/_IN_/_HOLD_/_OUT_` | **sound embedded** (`build_audio.py`); picture stream-copied, MD5 identical to v1 | **clean masters, v2** |
| `LEFT_wall_STUDIO/loc_SOTR_studio_L_b4/b6/b9_s9_v2.mov` | sound embedded; picture identical | **clean masters, v2** |
| `CENTRE_wall_COURT/fig_SOTR_judge_C_b3/b5/b7_s9_v2.mov`, `backup_pieces/…strikeQ1-Q4_s9_v2.mov` | **the approved strike and v1 timing, on the lit-scrim field** (D13), Q1 ~2.0 m, sound embedded (`render_court.py --scrim`). The silent scrim render is in `superseded/court_v2_silent/` | **clean masters, v2** (Homie: "just composite the new court background… and be done") |
| every wall's `with_edge_effect/…_v2_edge.mov` (15 files) | **THE FILES THAT PLAY** (LOOK D15): the fragment edge on, with sound. Salon: v5 B via `break_strip.py`; studio: `S9-STU-L-BREAK` v1 via `break_strip.py --protect` (canvas never touched); court: torn paper (`render_court.py --scrim --edges`) | **v2 edge, for Homie's review** |

**Tools added 2026-09-25:** `build_audio.py` (soundtracks), `break_strip.py` (generated break over a finished file; `--side --protect --period --offset --layer-gain`), `render_court.py --scrim --edges`, `render_court_v2.py` (the rejected reading/strike experiment; kept).

**Show files v3 (2026-09-25, same day, after Homie's notes; nothing deleted, v2 edge files in `03_TESTS_IN_PROGRESS/superseded/edge_v2_pingpong/`):**

| Files in `01_FINAL_FOR_SHOW/` | What changed | Status |
|---|---|---|
| `RIGHT_wall_SALON/with_edge_effect/…_b2-3/_b8_s9_v2_edge2.mov`, `backup_pieces/…IN/HOLD/OUT_s9_v2_edge2.mov` | **one-way edge** (`edge_flow.py`, kit from WITHER v5 B): no ping-pong; HOLD = 772 f (32 s) exactly cyclic; sha256 b2-3 810c217f…, b8 9ea28179…, IN 85a9314c…, HOLD fff81b80…, OUT e3a0f183… | **THE FILES THAT PLAY** |
| `LEFT_wall_STUDIO/loc_SOTR_studio_L_b4/b6/b9_s9_v3.mov` | **brushstroke painting** (`render_studio.py --strokes 3000`), sound by build_audio; sha256 b4 72a6708a…, b6 428bc6ce…, b9 73af0b85… (v2 clean in `superseded/edge_v2_pingpong/LEFT_wall_STUDIO/clean_v2/`) | **clean masters, v3** |
| `LEFT_wall_STUDIO/with_edge_effect/…_v3_edge2.mov` | one-way plaster edge (kit from STU-L-BREAK v1, canvas protected, `--layer-gain 0.6 --count 34 --life 30 --speed 5`); sha256 b4 fe5876c8…, b6 05382294…, b9 21423b9d… | **THE FILES THAT PLAY** |
| `CENTRE_wall_COURT/with_edge_effect/…_s9_v2_edge3.mov` (+ Q1-Q4) | **the paper burns away** (`court_burn.py`, `render_court.py --scrim --burn`), judge whole on top; sha256 b3 2181ba32…, b5 1b2e7e97…, b7 b8bbc23f…, Q1 b36a9b9f…, Q2 7d1cd962…, Q3 a8dac3ce…, Q4 c5858696… (silent renders in `superseded/court_v3_silent/`) | **THE FILES THAT PLAY** |

**v3.1 (same day), THE FILES THAT PLAY:** salon `…b2-3/b8/OUT_s9_v2_edge2b.mov` (smoke over the break), studio `backup_pieces/…HOLD-b4/b6/b9_s9_v3.mov` + `with_edge_effect/backup_pieces/…_edge2.mov`, court `…_edge3b.mov` (burn v2). sha256: b2-3 8fc2bd91…, b8 bc03ec38…, OUT 64146d27…, HOLD-b4 98e73b1b… / edge e77979dc…, HOLD-b6 f218a194… / 8c361338…, HOLD-b9 1547d6f7… / 74ddeb1f…, court b3 833f1bf6…, b5 0a48f9cd…, b7 31a72c36…, Q1 6deba268…, Q2 ae64f4b0…, Q3 1054f38d…, Q4 3a349090….

**v3.2 (2026-09-26), salon:** `loc_SOTR_salon_R_b2-3_s9_v3.mov` (34f6677e…), `_b8_s9_v3.mov` (19298436…), `with_edge_effect/…b2-3_s9_v3_edge2b.mov` (e8a35c30…), `…b8_s9_v3_edge2b.mov` (1f9aebde…): the dusk hold without frozen smoke (`tools/clean_hold.py`); every frame before the fix bit-identical to v2. **THE FILES THAT PLAY** (salon).

**2026-09-28: ALL SCENE 9 SHOW FILES APPROVED BY HOMIE** (the table below is the approved set).

**SHOW FOLDER UPDATE, 2026-09-30/10-01 (same names).** The replaced files: `D:/SOTR/SOTR_MEDIA_ARCHIVE/03_TESTS_IN_PROGRESS/superseded/scene9_v3_pre_fix/` (all but one), and the salon HOLD's in `D:/SOTR/SOTR_MEDIA/03_TESTS_IN_PROGRESS/superseded/scene9_v3_pre_fix/`. Homie's notes: salon edge "weird artifacts", the judge "floating" after the slam. `scene9_fix_v4/FIX.log` has every sha256.

| Show file | New version | What changed |
|---|---|---|
| `1_PLAY_THESE_IN_ORDER/S9_b2-3_RIGHT_salon.mov`, `S9_b8_RIGHT_salon.mov`; `2_BACKUP_LOOPS_for_operator/S9_b3-and-b8_RIGHT_salon_OUT_snuff.mov`, `S9_b2_RIGHT_salon_HOLD_loop.mov` | salon v3, **edge v4** (`edge_flow.py` render v3) | black specks / the notch by the sconce filled from the clean picture, a soft wall/void edge, no navy smoke ghosts at the snuff. Clean masters (`3_CLEAN_no_edge/`) unchanged |
| `1_PLAY_THESE_IN_ORDER/S9_b3_CENTRE_court.mov`, `S9_b5_CENTRE_court.mov`; strikes size1-3 in `2_BACKUP…`; their `_CLEAN` files | **court v3 placement** (`render_court.py`, `FEET_Y`) | the raised pose's feet on the floor line (was ~95 px above at Q3), the gavel back in frame. Court b7 / size4 unchanged |
| `1_PLAY_THESE_IN_ORDER/S6_*_wars.mov` | Scene 6 v5 | (filed 2026-09-30) |

**SHOW FOLDER, 2026-09-26 (reorganised; names carry no version, this table does). THE FILES THAT PLAY are in `1_PLAY_THESE_IN_ORDER/`.**

| Show file (in `01_FINAL_FOR_SHOW/`) | Version | Was |
|---|---|---|
| `1_PLAY_THESE_IN_ORDER/S6_LEFT_wars.mov`, `S6_CENTRE_wars.mov`, `S6_RIGHT_wars.mov` (added 2026-09-30) | Scene 6 v5 | `03_TESTS_IN_PROGRESS/S6_final_v5/S6_<WALL>.mov` |
| `3_CLEAN_no_edge/S6_<WALL>_wars_CLEAN.mov` (added 2026-09-30) | Scene 6 v5 (no edge: same picture) | copies of the above |
| `1_PLAY_THESE_IN_ORDER/S9_b2-3_RIGHT_salon.mov` | salon v3, edge2b | `RIGHT_wall_SALON/with_edge_effect/loc_SOTR_salon_R_b2-3_s9_v3_edge2b.mov` |
| `1_PLAY_THESE_IN_ORDER/S9_b3_CENTRE_court.mov` | court v2, edge3b | `CENTRE_wall_COURT/with_edge_effect/fig_SOTR_judge_C_b3_s9_v2_edge3b.mov` |
| `1_PLAY_THESE_IN_ORDER/S9_b4_LEFT_studio.mov` | studio v3, edge2 | `LEFT_wall_STUDIO/with_edge_effect/loc_SOTR_studio_L_b4_s9_v3_edge2.mov` |
| `1_PLAY_THESE_IN_ORDER/S9_b5_CENTRE_court.mov` | court v2, edge3b | `CENTRE_wall_COURT/with_edge_effect/fig_SOTR_judge_C_b5_s9_v2_edge3b.mov` |
| `1_PLAY_THESE_IN_ORDER/S9_b6_LEFT_studio.mov` | studio v3, edge2 | `LEFT_wall_STUDIO/with_edge_effect/loc_SOTR_studio_L_b6_s9_v3_edge2.mov` |
| `1_PLAY_THESE_IN_ORDER/S9_b7_CENTRE_court.mov` | court v2, edge3b | `CENTRE_wall_COURT/with_edge_effect/fig_SOTR_judge_C_b7_s9_v2_edge3b.mov` |
| `1_PLAY_THESE_IN_ORDER/S9_b8_RIGHT_salon.mov` | salon v3, edge2b | `RIGHT_wall_SALON/with_edge_effect/loc_SOTR_salon_R_b8_s9_v3_edge2b.mov` |
| `1_PLAY_THESE_IN_ORDER/S9_b9_LEFT_studio.mov` | studio v3, edge2 | `LEFT_wall_STUDIO/with_edge_effect/loc_SOTR_studio_L_b9_s9_v3_edge2.mov` |
| `2_BACKUP_LOOPS_for_operator/S9_b2_RIGHT_salon_IN_candles-light.mov` | salon IN v2, edge2 | `RIGHT_wall_SALON/with_edge_effect/backup_pieces/loc_SOTR_salon_R_IN_s9_v2_edge2.mov` |
| `2_BACKUP_LOOPS_for_operator/S9_b2_RIGHT_salon_HOLD_loop.mov` | salon HOLD v2, edge2 | `RIGHT_wall_SALON/with_edge_effect/backup_pieces/loc_SOTR_salon_R_HOLD_s9_v2_edge2.mov` |
| `2_BACKUP_LOOPS_for_operator/S9_b3-and-b8_RIGHT_salon_OUT_snuff.mov` | salon OUT v2, edge2b | `RIGHT_wall_SALON/with_edge_effect/backup_pieces/loc_SOTR_salon_R_OUT_s9_v2_edge2b.mov` |
| `2_BACKUP_LOOPS_for_operator/S9_b3_CENTRE_court_strike-size1.mov` | court Q1 v2, edge3b | `CENTRE_wall_COURT/with_edge_effect/backup_pieces/fig_SOTR_judge_C_strikeQ1_s9_v2_edge3b.mov` |
| `2_BACKUP_LOOPS_for_operator/S9_b4_LEFT_studio_HOLD_loop.mov` | studio HOLD-b4 v3, edge2 | `LEFT_wall_STUDIO/with_edge_effect/backup_pieces/loc_SOTR_studio_L_HOLD-b4_s9_v3_edge2.mov` |
| `2_BACKUP_LOOPS_for_operator/S9_b5_CENTRE_court_strike-size2.mov` | court Q2 v2, edge3b | `CENTRE_wall_COURT/with_edge_effect/backup_pieces/fig_SOTR_judge_C_strikeQ2_s9_v2_edge3b.mov` |
| `2_BACKUP_LOOPS_for_operator/S9_b5_CENTRE_court_strike-size3.mov` | court Q3 v2, edge3b | `CENTRE_wall_COURT/with_edge_effect/backup_pieces/fig_SOTR_judge_C_strikeQ3_s9_v2_edge3b.mov` |
| `2_BACKUP_LOOPS_for_operator/S9_b6_LEFT_studio_HOLD_loop.mov` | studio HOLD-b6 v3, edge2 | `LEFT_wall_STUDIO/with_edge_effect/backup_pieces/loc_SOTR_studio_L_HOLD-b6_s9_v3_edge2.mov` |
| `2_BACKUP_LOOPS_for_operator/S9_b7_CENTRE_court_strike-size4.mov` | court Q4 v2, edge3b | `CENTRE_wall_COURT/with_edge_effect/backup_pieces/fig_SOTR_judge_C_strikeQ4_s9_v2_edge3b.mov` |
| `2_BACKUP_LOOPS_for_operator/S9_b9_LEFT_studio_HOLD_loop.mov` | studio HOLD-b9 v3, edge2 | `LEFT_wall_STUDIO/with_edge_effect/backup_pieces/loc_SOTR_studio_L_HOLD-b9_s9_v3_edge2.mov` |
| `3_CLEAN_no_edge/S9_b2-3_RIGHT_salon_CLEAN.mov` | salon v3 | `RIGHT_wall_SALON/loc_SOTR_salon_R_b2-3_s9_v3.mov` |
| `3_CLEAN_no_edge/S9_b3_CENTRE_court_CLEAN.mov` | court v2 | `CENTRE_wall_COURT/fig_SOTR_judge_C_b3_s9_v2.mov` |
| `3_CLEAN_no_edge/S9_b4_LEFT_studio_CLEAN.mov` | studio v3 | `LEFT_wall_STUDIO/loc_SOTR_studio_L_b4_s9_v3.mov` |
| `3_CLEAN_no_edge/S9_b5_CENTRE_court_CLEAN.mov` | court v2 | `CENTRE_wall_COURT/fig_SOTR_judge_C_b5_s9_v2.mov` |
| `3_CLEAN_no_edge/S9_b6_LEFT_studio_CLEAN.mov` | studio v3 | `LEFT_wall_STUDIO/loc_SOTR_studio_L_b6_s9_v3.mov` |
| `3_CLEAN_no_edge/S9_b7_CENTRE_court_CLEAN.mov` | court v2 | `CENTRE_wall_COURT/fig_SOTR_judge_C_b7_s9_v2.mov` |
| `3_CLEAN_no_edge/S9_b8_RIGHT_salon_CLEAN.mov` | salon v3 | `RIGHT_wall_SALON/loc_SOTR_salon_R_b8_s9_v3.mov` |
| `3_CLEAN_no_edge/S9_b9_LEFT_studio_CLEAN.mov` | studio v3 | `LEFT_wall_STUDIO/loc_SOTR_studio_L_b9_s9_v3.mov` |
| `3_CLEAN_no_edge/backups/S9_b2_RIGHT_salon_IN_candles-light_CLEAN.mov` | salon IN v2 | `RIGHT_wall_SALON/backup_pieces/loc_SOTR_salon_R_IN_s9_v2.mov` |
| `3_CLEAN_no_edge/backups/S9_b2_RIGHT_salon_HOLD_loop_CLEAN.mov` | salon HOLD v2 | `RIGHT_wall_SALON/backup_pieces/loc_SOTR_salon_R_HOLD_s9_v2.mov` |
| `3_CLEAN_no_edge/backups/S9_b3-and-b8_RIGHT_salon_OUT_snuff_CLEAN.mov` | salon OUT v2 | `RIGHT_wall_SALON/backup_pieces/loc_SOTR_salon_R_OUT_s9_v2.mov` |
| `3_CLEAN_no_edge/backups/S9_b3_CENTRE_court_strike-size1_CLEAN.mov` | court Q1 v2 | `CENTRE_wall_COURT/backup_pieces/fig_SOTR_judge_C_strikeQ1_s9_v2.mov` |
| `3_CLEAN_no_edge/backups/S9_b4_LEFT_studio_HOLD_loop_CLEAN.mov` | studio HOLD-b4 v3 | `LEFT_wall_STUDIO/backup_pieces/loc_SOTR_studio_L_HOLD-b4_s9_v3.mov` |
| `3_CLEAN_no_edge/backups/S9_b5_CENTRE_court_strike-size2_CLEAN.mov` | court Q2 v2 | `CENTRE_wall_COURT/backup_pieces/fig_SOTR_judge_C_strikeQ2_s9_v2.mov` |
| `3_CLEAN_no_edge/backups/S9_b5_CENTRE_court_strike-size3_CLEAN.mov` | court Q3 v2 | `CENTRE_wall_COURT/backup_pieces/fig_SOTR_judge_C_strikeQ3_s9_v2.mov` |
| `3_CLEAN_no_edge/backups/S9_b6_LEFT_studio_HOLD_loop_CLEAN.mov` | studio HOLD-b6 v3 | `LEFT_wall_STUDIO/backup_pieces/loc_SOTR_studio_L_HOLD-b6_s9_v3.mov` |
| `3_CLEAN_no_edge/backups/S9_b7_CENTRE_court_strike-size4_CLEAN.mov` | court Q4 v2 | `CENTRE_wall_COURT/backup_pieces/fig_SOTR_judge_C_strikeQ4_s9_v2.mov` |
| `3_CLEAN_no_edge/backups/S9_b9_LEFT_studio_HOLD_loop_CLEAN.mov` | studio HOLD-b9 v3 | `LEFT_wall_STUDIO/backup_pieces/loc_SOTR_studio_L_HOLD-b9_s9_v3.mov` |
| `Scene9_One-Pager_dark.pdf` | meeting one-pager 2026-09-26 | `Scene9_One-Pager_dark.pdf` |

**Tools added (v3):** `edge_flow.py` (one-way break flow; `kit`, `kit-court`, `chips`, `render`), `court_burn.py`, `render_studio.py --strokes`, `render_court.py --burn/--flow`. `break_strip.py` is retired (ping-pong).

**Court tool:** `tools/render_court.py` (beats and single strikes from the approved strike clip).

**Studio tool:** `tools/render_studio.py` puts the Raft on the canvas at a stage (D4), lit by the canvas's own light, growing over `--grow` seconds. Beat cut-offs 0.45 / 0.80 / 1.06.

**Composite tool:** `tools/render_wall.py` builds a wall's finished file: any sequence of clips, Gérard (or any real painting) lit by the clip's own light, exposure-matched joins, fades and holds built in. Salon canvas opening: `--rect 586,154,468,720`.

**Reference files (not assets), `SOTR_MEDIA/05_REFERENCE_UPLOADS/`, added 2026-09-24:** `SAL-R-LOOP_comp_f0.png`, frame 0 of the approved salon comp loop, 1664x1248 (sha256 831918…). Uploaded as Higgsfield media `af61efa9-…` for snuff v5. The lit plate is Higgsfield media `c24b3532-2041-4b9d-aeb3-f4b938ff4e0f`.

## Candidates from 2026-09-25 (VID session 3), awaiting Homie

Nothing below is approved. Nothing new went into `01_FINAL_FOR_SHOW/`. Paths are under
`SOTR_MEDIA/03_TESTS_IN_PROGRESS/`. On approval: rename to the tag (no `@`), move to
`02_APPROVED_BUILDING_BLOCKS/clips/`, then render the ProRes finals.

| File | What | Would become | Status |
|---|---|---|---|
| `edge_break_tests/S9-SAL-R-WITHER_v5_B.mp4` (4194fc2b…) | **The salon break**: an Edit-video pass on 4 s of the comp loop. Control blocks floating in place from frame 0, full height, band 12-14%, framing <1 px, left sconce whole (LOOK D14) | `loc_SOTR_salon_R_break_s9_v1` | **candidate**. Its faint floor strip is faded out by script |
| `salon_break_previews/salon_R_b8_break_v1_PREVIEW.mp4` (5c8f1edf…) / `_b2-3_` | v5 B carried onto the clean b8 / b2-3 files by `tools/break_strip.py` (ping-pong 7.4 s, lit per frame by the base, left sconce and Gérard from the base). H.264 previews | ProRes into `01_FINAL_FOR_SHOW/RIGHT_wall_SALON/with_edge_effect/` | **preview**. The snuff checked on b8: the blocks dim to dusk with the room |
| `judge_tests/S9-CRT-READ_v1_loop.mov` (3e036850…), from `_long.mp4` (006409c2…) | **The judge's reading loop** (D12): frames 9-358 of a 15 s References take from the approved still, 350 f, loops with no crossfade (IoU 0.998) | `fig_SOTR_judge_read_s9_v1` | **candidate**. Flag: profile nose/chin at the OUTLINE when he turns to the scroll (nothing inside the outline) |
| `judge_tests/S9-CRT-STRIKE-B3_v2.mp4` (6eee7caf…) | **The measured strike** (beat 3), a Sequel of the reading loop: formal raise, blow at f43, the gavel head side-on across the chest, head above, pure two-tone, no bar | `fig_SOTR_judge_strike_b3_s9_v1` | **REJECTED by Homie 2026-09-25** ("the whole animation of the gavel is wrong") |
| `judge_tests/S9-CRT-STRIKE-B5_v1.mp4` (f491cfeb…) | **The frantic double** (beat 5), a Sequel of the reading loop: blows at f24 and f64, the held gavel end-on and huge | `fig_SOTR_judge_strike_b5_s9_v1` | **REJECTED by Homie 2026-09-25**. The incidental white bar is closed by `render_court_v2.py` (this clip only; never the approved strike's sanctioned keyline) |
| `court_v2_previews/court_C_b3_v2_PREVIEW.mp4` (cfa447f1…) / `_b5_` (1e32c83d…) / `_b7_` (c1e8c224…) | **Court beats 3/5/7, v2** via `tools/render_court_v2.py` (D12-D13): reading between strikes, one strike style per beat, Q1 ~2.0 m, the lit-scrim field with shadow-theatre courtroom shadows | — | **REJECTED (the strikes); the scrim field went into the show files instead** |

**New tools:** `tools/render_court_v2.py` (v1 `render_court.py` kept so the v1 renders can be
rebuilt); `tools/break_strip.py` (a generated break laid over a finished wall file).

## Figures

| Tag | What | Status | Notes |
|---|---|---|---|
| `@fig_SOTR_judge_s9_v1` | Judge silhouette. Naval officer of 1817, frontal, bare featureless head, gavel raised, scroll. Black on bone-white, 9:16, 1536x2752 | **approved** 2026-09-22 | *Row corrected 2026-09-23: this said `testing` with two gates outstanding, but both had already closed on 2026-09-22 and `LOG.md`, `CLAUDE.md` and `docs/NEW-SESSION.md` all carried it as approved. Gate 1 (full-resolution check) passed; gate 2 turned out not to apply, because the selected variant returned solid black epaulettes with no fringe. The throat-V comp fix was done the same day.* **Asset v1, from prompt v4** — v1–v3 of the prompt failed (wrong institution, then Napoleon, then Napoleon again plus faces). NBP, 9:16, 2k, no reference. **Variant 3 of 4 selected by Homie** on head shape; the other three are in `04_REJECTED/`. **Two gates before `approved`:** (1) Homie checks it at full resolution — white inside the outline at the shoulders, clean head edge, gavel separated from the head by white; (2) the epaulette fringe returns as white hatching and is **fixed in the comp, not in generation** — banned by name across two versions and it survived, so it is an object prior (`house-rules` 5c) and the LGEL lanyard precedent applies: paint it, don't retry it. No stress test: that rule is written for characters that must survive motion, and this is a locked-camera two-tone silhouette with no face (project files over `house-rules`, per `CLAUDE.md`) |

| `@fig_SOTR_judge_strike_s9_v1` | Judge's gavel strike, **toward camera**. One blow, locked camera. Image-to-video from `@fig_SOTR_judge_s9_v1`. 1080x1920, 24 fps, 4.04 s, HEVC 10-bit. File: `SOTR_MEDIA/02_APPROVED_BUILDING_BLOCKS/clips/fig_SOTR_judge_strike_s9_v1.mp4` | **approved** 2026-09-23, with one flagged deviation | **Asset v1, from prompt v3** (v1 struck to the hip, v2 to the shoulder — both erased the gavel against the black coat; see `LOG.md`). Seedance 2.5, 9:16, 1080p, seeded from the approved still. Verified frame by frame: hold to f47, blow f48-f53, held large f54-f96. The gavel rotates as it travels, arriving face-on to the viewer. **Threshold test passed on the motion-blurred frames** — the comp's step-3 threshold resolves both the depth-of-field softness and the motion blur to clean hard edges, and the shape is stable across threshold points 110-150, so no edge chatter. **Carries a sanctioned white keyline** where the gavel overlaps the figure (`LOOK.md` World 3 carve-out, Homie 2026-09-23) — **not reproducible from the v3 prompt string, which bans it**; see the trap warning in `prompts/S9-CRT-STRIKE.txt` before any regeneration. **FLAGGED DEVIATION: epaulette fringe returns as white hatching on both shoulders.** This is the banned incidental white, not the sanctioned keyline — the S9-CRT-FIG object prior (`house-rules` 5c), which the chosen still variant happened to dodge and which the video did not. Invisible at Q1, prominent at Q3/Q4. **Comp fix, not a regeneration**, same call as the still's throat-V; needs a tracked patch since the shoulders move. Audio track is populated deliberately (Homie): a scratch timing reference for the sound designer, never used in the comp. **Serves Q1-Q5** — Q5 is further along the same travel, so it needs no separate generation. *Corrected 2026-09-24: this row originally said Q5 also no longer needed the vector-trace fallback. Measured, Q5 still needs 3.2x (working) / 6.4x (4K); reduced, not removed, and the vector trace stays as the fallback.* **FRAME-EDGE AUDIT, 2026-09-24 (all 97 frames measured):** the figure never touches the left edge (47 px minimum clearance). It leaves the generated frame in three places, all small: **(a) front leg off the BOTTOM, f47-f96** — harmless under the placement rule in `LOOK.md` World 3 step 3 (frame bottom on the wall's floor line whenever the legs are in shot), no paint needed; **(b) gavel apex off the TOP, f48-f50** — 3 motion-blurred frames at the fastest point of the swing, visible only at Q1/Q2 where the whole figure is in shot. Paint the blur shape back in, or drop the frames — a dropped smear frame at the apex of a whip reads as speed; **(c) scroll tip off the RIGHT, f42-f48** — 7 frames in the wind-up, visible Q1-Q3. Paint. Both paint jobs sit alongside the epaulette patch in the comp. **None of this is fixed by going horizontal**: the figure leaves the frame vertically, because a lunge toward camera grows him up and down |

## Composited cues

| ID | Built from | Status | Notes |
|---|---|---|---|
| S9-SAL-R-PORTRAIT | `SOTR_MEDIA/comp/Louis_XVIII_coronation_robes_Gerard.jpg` | **source verified, not yet composited** | Gerard's *Louis XVIII in Coronation Robes*, seated, ermine and fleurs-de-lis robes, gilt throne. 1500x2165, aspect 1.443:1 (h:w). Verified 2026-09-22 by visual match against the known painting (composition, robes, throne, crown and sceptre on the cushion all correct). Public domain (pre-1931). **The portrait frame in S9-SAL-R must be built to this proportion.** He is seated, not standing - card says "full-length," which this satisfies, but flag to the director since it is more static than a standing pose. Resolution is modest for a large composite; revisit if the frame reads large on the final wall |
| S9-STU-L-PAINT1/2/3 | `SOTR_MEDIA/comp/Raft_of_the_Medusa_Gericault_WGA08630.jpg` | **source verified, not yet composited** | Web Gallery of Art scan via Wikimedia Commons, 5907x4014, aspect 1.472:1 (w:h), matching the real canvas's 1.458:1 (716x491cm) to within 1% - a clean uncropped scan. Public domain (pre-1931). **The S9-STU-L wall prompt must state the canvas as 1.46:1**, not the ~1.66:1 the room master returned — done, see `prompts/S9-STU-L.txt` |

---

## Scene 6 · The Napoleonic Wars (from 2026-09-28)

Tags for Scene 6 follow the same scheme with `_s6`: `@fx_SOTR_flag_s6_v<N>`, `@fx_SOTR_smoke_s6_v<N>`,
`@fig_SOTR_exiles_s6_v<N>` (none generated yet). The sourced prints are not generated assets: they
are public-domain material, logged by file and checksum in the folder's `_manifest.json`.

| File | What | Status |
|---|---|---|
| `02_APPROVED_BUILDING_BLOCKS/S6_public_domain/` (17 images + `_manifest.json`) | The five battles + Waterloo (1805-1816 prints), Goya pl. 15/18/30/50, maps (Delisle 1707, Bellin 1740s), Baugean's frigate; the 1818 raft plates for later scenes only. Licences: Public domain / CC0 (manifest) | **sourced 2026-09-28** (Homie's go-ahead) |
| `03_TESTS_IN_PROGRESS/S6_animatic/S6-ANIMATIC_v1.mp4` (b2619ee4…, 2340x598, 24 fps, 3,960 f, 2:45) | The whole scene, three walls, half size with a caption strip; placeholders for the flag, smoke and silhouettes. `tools/render_s6.py` | **for Homie's review** |
| `03_TESTS_IN_PROGRESS/S6_animatic/S6-ANIMATIC_v2.mp4` (7097d511…, 2340x598, 24 fps, 3,960 f, 2:45) | v2 after Homie's notes: cloth flag, frameless washes with flaking edges, the tear, Goya exiles, the glowing continent. `tools/render_s6.py` (v1 rebuildable with `render_s6_v1.py`) | **for Homie's review** |
| `02_APPROVED_BUILDING_BLOCKS/S6_public_domain/` (+4) | Goya pl. 41, 44, 45 (fleeing; Met, CC0) and the Natural Earth 1:50m countries outline (public domain), added to `_manifest.json` | **sourced 2026-09-28** |
| `03_TESTS_IN_PROGRESS/S6_animatic/S6-ANIMATIC_v3.mp4` (3bf52e05…, 2340x598, 24 fps, 3,960 f, 2:45) | v3 after Homie's five notes on v2: a real moving cloth, one picture + one word apart (measured by `--check`), constant motion, the physical burn with ash following the front, the coast-and-route map. `tools/render_s6.py` (v2 rebuildable with `render_s6_v2.py`) | **for Homie's review** |
| `03_TESTS_IN_PROGRESS/S6_animatic/S6-ANIMATIC_v4.mp4` (dbd8ba1e…, 2340x598, 24 fps, 3,960 f, 2:45) | v4 after Homie's v3 notes: one burn across all three walls (RoomBurn), the flag rips from the middle, a wider map of Africa. `tools/render_s6.py` (v3 rebuildable with `render_s6_v3.py`) | **APPROVED 2026-09-30** (the Scene 6 look and timing; checked against the script) |
| `03_TESTS_IN_PROGRESS/S6_generated/S6-FLAG_v1_A.mp4` (48855276…, 1920x1080, 97 f) / `_B.mp4` | S6-FLAG probe, batch 2. **A chosen** (no pole, most motion); B has a flagpole | A: **candidate** (the Sequel's source); B: rejected |
| `03_TESTS_IN_PROGRESS/S6_generated/S6-SMOKE_v1.mp4` (40fb5c5e…, 2206x946, 97 f) | S6-SMOKE probe: rolling smoke drifting left to right; ground strip cropped by script | **candidate** (the Sequel's source) |
| `03_TESTS_IN_PROGRESS/S6_generated/S6-FLAG_v2.mp4`, `S6-SMOKE_v2.mp4` | The 30 s Sequels (jobs 565ac6ac… / 2bf6407a…): flag 58a7e1e4… 1920x1080, smoke 7e614fa0… 2206x946, 720 f each | **checked 2026-09-30: PASS** (each continues from its probe; flag no pole) |
| `03_TESTS_IN_PROGRESS/S6_generated/S6-FLAG_loop.mov`, `S6-SMOKE_loop.mov` | Probe + Sequel joined and crossfade-looped by `tools/s6_loops.py` (781 f = 32.54 s each, ProRes 422 HQ + the clips' sound; smoke bottom 8% cropped). Read by `render_s6.py` | **built 2026-09-30** |
| `03_TESTS_IN_PROGRESS/superseded/S6_final_v4/S6_LEFT/CENTRE/RIGHT.mov` (+ `S6_scratch_sound.wav`; was `S6_final/`) | Scene 6 show files **v4**: 1440/1800/1440x1080, 3,960 f, 2:45, ProRes 422 HQ 10-bit, 48 kHz 24-bit | **reviewed by Homie: "almost perfect", five notes -> v5** |
| `01_FINAL_FOR_SHOW/1_PLAY_THESE_IN_ORDER/S6_LEFT/CENTRE/RIGHT_wars.mov` (sha256 97e7e0f3… / 7e79c671… / 1b2d1dd3…; was `03_TESTS_IN_PROGRESS/S6_final_v5/`) + `_CLEAN` copies in `3_CLEAN_no_edge/`; scratch sound stays in `S6_final_v5/` | Scene 6 show files **v5** (bigger, subject-centred pictures; flakes behind pictures; the tear riding the cloth in two fluttering pieces). 1440/1800/1440x1080, 3,960 f, 2:45 | **APPROVED 2026-09-30** (Homie: "It's looking fantastic… no complaints from the V5") |

| `03_TESTS_IN_PROGRESS/upscale_tests/` | The 4K upscale route test (2026-09-30): `salon_loop_topaz2160.mp4`, `salon_loop_bytedance4k_aigc.mp4`, `salon_loop_bd4k_restored*.mov` (`tools/upscale_restore.py`), `court_b7_upload.mp4` + its ByteDance 4K. Decision in LOG | **tests** |

| `D:/SOTR/SOTR_MEDIA/03_TESTS_IN_PROGRESS/S6_final_4K/S6_LEFT/CENTRE/RIGHT.mov` | Scene 6 at 4K: 2880/3600/2880 x 2160, 3,960 f, ProRes 422 HQ q2, sound identical to v5 (corr 1.000); from the approved v5 script with the 4K-restored flag/smoke loops | **for Homie's review** (checked 2026-10-01: every section matches v5; only random ash/ember placement differs) |
| `…/upscale_4k/<name>_4K.mov` (8) | Scene 9 at 4K (ByteDance + upscale_restore --clamp 2). b2-3, b8, b3, b5 redone 2026-10-01 from the FIXED 1080 files (pre-fix 4K in `03_TESTS_IN_PROGRESS/superseded/upscale_4k_pre_fix/`); checks in `queue5.log` (b2-3, b8, b3, b7 PASS by hand; b5, b9 VERDICT lines) | **checked; go into the show folder via `promote_4k.py`** |
| `…/upscale_4k/BACKUP/`, `CLEAN/` (`<name>_4K.mov` + `.check.txt`) | 4K of the 10 backup loops and 8 Scene 9 clean masters (JOBS_v3.txt, 47.77 cr, 2026-10-01); VERDICTs in `results_v3.txt` | **checked overnight; promoted if all pass** |
| **SHOW FOLDER IS 4K (2026-10-01 07:57, Homie delegated):** `01_FINAL_FOR_SHOW/1_PLAY_THESE_IN_ORDER/` (11) and `2_BACKUP_LOOPS_for_operator/` (10) = 4K (2880x2160 side walls, 3600x2160 back wall), same names, sound; their approved 1080 files = `01_FINAL_FOR_SHOW/4_HD_1080_same_files/<same folder>/` (renamed, byte-identical). `3_CLEAN_no_edge/` stays 1080 (Homie: only show files matter). sha256 of all 43: `upscale_4k/MANIFEST_4K_2026-10-01.txt`. Verified after: all 21 4K files = their 1080 twin's frame count, with sound; spot frames right | `promote_4k.py` (log `promote_4k.log`); checks: `queue5.log`, `results_v3.txt`, one hand-diagnosed override (`overrides_v3.txt`: b9 v5, the calmest clip, light levels identical) | **DONE; T9 DONE 2026-10-02** (`promote_4k.py --t9-only`, mismatches 0, after the 43 local files re-verified against the manifest; the T9's old b9 v3 play + clean kept in `G:/…/03_TESTS_IN_PROGRESS/superseded/t9_pre4k/`) |
| `1_PLAY_THESE_IN_ORDER/S9_b9_LEFT_studio.mov` (+ its 1080 in `4_HD…`, `3_CLEAN_no_edge/S9_b9_LEFT_studio_CLEAN.mov`) | **studio v5** = the candle arc's beat 9 (the 30 s take calmed + lifted, put back on the approved framing by `tools/plate_align.py`); sources `03_TESTS_IN_PROGRESS/studio_candle_arc/loc_SOTR_studio_L_b9_s9_v5(_edge2).mov`; v3 in `03_TESTS_IN_PROGRESS/superseded/studio_b9_v3/` | **APPROVED 2026-10-01** (Homie: "Looks fine") |
| `…/studio_candle_arc/loc_SOTR_studio_L_b6_s9_v5(_edge2).mov` | the candle arc's beat 6 v5 (the flare take) | **not used** (Homie: reads as exposure going up and down; beat 6 stays v3) |
| `2_BACKUP_LOOPS_for_operator/S9_b9_LEFT_studio_HOLD_loop.mov` | still the v3 candle (~24% dimmer than b9 v5) | optional v5 rebuild NOT done (Homie: no extra work) |
| `D:/SOTR/SOTR_MEDIA_ARCHIVE/` | superseded (to 2026-09-30), 04_REJECTED, old test folders, upscale tests (74.6 GB, sha256-verified; `MOVED_*.txt`) + `_SAFE_TO_DELETE_duplicates_and_intermediates/` (25 GB of exact duplicates and rebuildable scratch) | archive |

## 2026-10-02 · CLEANUP AND NEW LAYOUT (supersedes every media path above)

Homie: "Delete everything unnecessary. Only keep what we need… recompartmentalize everything." Every path in the rows
above is the pre-cleanup address; the map below is current. Unneeded media is in `D:\SOTR\_DELETE_ME_2026-10-02\` and
`G:\SOTR\HF\_DELETE_ME_2026-10-02\` for Homie to empty; `D:\SOTR\CLEANUP_2026-10-02_moves.tsv` lists every move.
The kept set (139 files, 80 GB) is sha256-identical on D: and the T9.

| Path (SOTR_MEDIA/…) | What | Status |
|---|---|---|
| `01_FINAL_FOR_SHOW/` | **THE CLIENT DELIVERY: upload this whole folder.** README + `1_PLAY_THESE_IN_ORDER/` (11, 4K) + `2_BACKUP_LOOPS_for_operator/` (10, 4K) + `3_HD_1080_fallback/` (was `4_HD_1080_same_files/`) | **delivery** |
| `02_APPROVED_BUILDING_BLOCKS/stills/`, `clips/`, `S6_public_domain/` | unchanged | approved |
| `02_APPROVED_BUILDING_BLOCKS/S6_generated/` | S6-FLAG v1 A + v2, S6-SMOKE v1 + v2 (generated), their loops (`render_s6.py` reads these) and `4K/` loops | approved (moved from `03_TESTS_IN_PROGRESS/S6_generated/`) |
| `02_APPROVED_BUILDING_BLOCKS/studio_b9_candle/` | S9-STU-L-B9 v1 takes (generated) + `B9_candle_965f(_aligned).mov`, the candle studio b9 v5 is painted on | approved (from `studio_candle_arc/`) |
| `03_CLEAN_MASTERS_no_edge/` | the `_CLEAN` masters, 1080 (was `01_FINAL_FOR_SHOW/3_CLEAN_no_edge/`) | masters |
| `04_WORKING_FILES/edge_kits/kit_salon.npz`, `kit_studio.npz` | the frozen breaks edge_flow.py draws the edges from (kit_court / kit_studio_chips: rejected looks, binned) | working |
| `04_WORKING_FILES/build_recipes/` | the .sh scripts that built the current show files (pre-cleanup paths; map in `SOTR_MEDIA/README.txt`) | records |
| `04_WORKING_FILES/4K_records/` | `promote_4k.py`, `MANIFEST_4K_2026-10-01.txt`, check results | records |
| `04_WORKING_FILES/superseded/studio_b9_v3/` | the previous studio b9 (play + clean), the one fallback kept | superseded |
| `04_WORKING_FILES/S6-ANIMATIC_v4_approved.mp4` | the animatic Scene 6's look was approved on | reference |
| `05_REFERENCE_UPLOADS/` | the salon/studio loop references only (court READ / field and the salon chain uploads binned) | reference |
| `06_PRESENTATIONS/`, `comp/` | unchanged | — |
| **Binned** | the whole `SOTR_MEDIA_ARCHIVE` (superseded to 09-30, `04_REJECTED`, tests, upscale tests, the safe-to-delete set); studio b6 v5 (not used) and v4 (floor); upscale raws, upload transcodes, the unused clean 4Ks, the pre-fix 4Ks; S6 animatics v1-v3, S6-FLAG v1 B; scene9_fix previews; intermediates and logs; on the T9 also the pre-09-24 layout leftovers | for Homie to delete |
| `04_WORKING_FILES/S9-ANIMATIC_v1.mp4` (2026-10-03) | Scene 9 whole, for review: the eight show files on the three walls in script order + the script's lines + their sound (`tools/s9_animatic.py`) | **for Homie** (review only, not a show file) |

## 2026-10-05 · Scenes 1 + 10 · THE LOUVRE GALLERY (new projection add-on; built on the MacBook, media on the T9)

Media: `T9/SOTR/HF/SOTR_MEDIA/04_WORKING_FILES/S1_gallery/` (the T9 is the master for this folder until it is copied to D:).
Nothing approved by Homie yet; tags are assigned on approval.

| File | What | Status |
|---|---|---|
| `sources/src_SOTR_raft_gericault.jpg` | Géricault, Le Radeau de la Méduse (Wikimedia, 5872x4008, public domain) | source |
| `sources/src_SOTR_louisXVI_callet.jpg` | Callet, Louis XVI in coronation robes, 1779 (Wikimedia photo, 3083x3944, PD) | source |
| `sources/src_SOTR_marieantoinette_gautierdagoty.jpg` | Gautier-Dagoty, Marie-Antoinette playing the harp, 1777 (Wikimedia "Marie Antoinette Young7", PD) | source |
| `sources/src_SOTR_napoleon_ingres.jpg` | Ingres, Napoléon Ier sur le trône impérial, 1806 (Wikimedia, 2047x3364, PD) | source |
| `room/S1-GAL-ROOM_v1_56306f43.png` (e2f43d82…) | room master, 3168x1344 | **provisional master** (pending Homie) |
| `centre/S1-GAL-C_v1_2800713a.png` (8693d12b…) | CENTRE plate, 2752x1536 | chosen |
| `left/S1-GAL-L_v1_9194a1ce.png` (d9c06e62…) | LEFT plate, 2400x1792 | chosen |
| `right/S1-GAL-R_v1_a77585ae.png` (d2d0ac39…) | RIGHT plate, 2400x1792 | chosen |
| `finished/S1-GAL-<C,L,R>_LIT_v1_{native,1800x1080|1440x1080}.png` | LIT walls, real paintings pinned, plaster matched at the seams (`gallery_wall.py`; commands in LOG) | **candidate, for Homie** |
| `finished/S1-GAL_LIT_v1_SEAM_4680x1080.png` | the 4:5:4 seam check | for Homie |
| other takes in `room/ centre/ left/ right/` | unchosen takes (reasons in LOG) | kept until Homie decides |
| `finished/S1-GAL-<C,L,R>_LIT_v2_*` + `S1-GAL_LIT_v2_SEAM_4680x1080.png` | **LIT v2: one room light** (`--room-light finished/S1-GAL_room_light_v2.json`). Supersedes v1 (kept in `finished/v1_seam_matched/`) | **candidate** (Homie approved the look; v2 = his cohesion note) |
| `floor/S1-GAL-FLOOR_v1_a4ea7b7a.png` | the oak floor plate, top-down | chosen |
| `finished/S1-GAL-<C,L,R>_DARK_v1_*` + `S1-GAL_DARK_v1_SEAM_4680x1080.png` | the blackout walls (`gallery_dark.py`) | candidate |
| `floor/S1-GAL-PUDDLE_v1_*`, `_v2_*` | NBP spill edits | not used (LOG) |
| `finished/floor_v1/S1-GAL-FLOOR_<DRY,SPILL,GLOW-LIT,GLOW-DARK>_1920x1080.png` + `_<SPILL_HOLD,VANISH,RETURN_GLOW,GLOW-LIT_LOOP,GLOW-DARK_LOOP,DRY_HOLD>_1920x1080.mov` | the floor and the puddle's beats (`gallery_floor.py`), ProRes 422 HQ, 24 fps, silent | **candidate**; RETURN_GLOW rejected (Homie: cheap) -> generated next session |

## 2026-10-05 (latest) · GALLERY PROMOTED: Scenes 1 + 10 IN 01_FINAL_FOR_SHOW (the client delivery is complete)

`tools/promote_gallery_2026-10-05.py` (35 renames on the T9, log `T9/SOTR/HF/PROMOTE_GALLERY_2026-10-05_moves.tsv`); the 19
promoted show files re-hashed = the recorded sums. Readme (`01_FINAL_FOR_SHOW/00_READ_ME_FIRST.txt`) and `SOTR_MEDIA/README.txt`
updated (S10 plays last though it lists first). The floor files go with Homie's "fine" on the flow.

| Now at (`SOTR_MEDIA/…`) | What | Status |
|---|---|---|
| `01_FINAL_FOR_SHOW/1_PLAY_THESE_IN_ORDER/S1_a_<WALL>_gallery.mov`, `S1_b_<WALL>_gallery-blackout.mov`, `S10_<WALL>_gallery.mov` | the gallery show files (1080, 15:00 / 5:00 / 5:00) | **IN THE SHOW** |
| `01_FINAL_FOR_SHOW/2_BACKUP_LOOPS_for_operator/S1-and-S10_<WALL>_gallery_LIT_HOLD_loop.mov`, `S1_<WALL>_gallery_DARK_HOLD_loop.mov` | 4K 32 s holds | **IN THE SHOW (backup)** |
| `01_FINAL_FOR_SHOW/5_FLOOR_only_if_a_floor_projector/S1_a_ / S1_a2_ / S1_b_ / S10_FLOOR_gallery*.mov` | the gallery floor + the puddle | **in the show folder, apart** (floor unconfirmed) |
| `04_WORKING_FILES/superseded/S1_gallery/walls_LIT_v2_DARK_v1/`, `…/puddle_v6_eased_stop/` | the walls before the re-hang; the eased-stop return | superseded |
| `T9/SOTR/HF/_DELETE_ME_2026-10-05/…/2_PUDDLE_RETURN_in_progress/S1-GAL-PUDDLE-RETURN_v4.mp4`, `_v5.mp4` | the dome probe, the 4 s flat-film probe | for Homie to empty |

## 2026-10-05 (POST, MacBook) · THE GALLERY FLOOR SHOW FILES (only if a floor projector): the puddle finished

Homie: "I think we should definitely finish the puddle." `tools/gallery_floor_show.py` (new), 0 cr, from the approved floor
pieces + the return v6 FLOW (`2_PUDDLE_RETURN_in_progress/S1-GAL-PUDDLE-RETURN_v6flow_FLOOR_<lit,dark>_1920x1080.mov`, each
ending in one seamless 8 s glimmer cycle). In `04_WORKING_FILES/S1_gallery/3_SHOW_FILES_1080_for_review/FLOOR_only_if_a_floor_projector/`.

| File | What | Status |
|---|---|---|
| `S1_a_FLOOR_gallery.mov` | the SPILL held 15:00 (still, q8) | **candidate** |
| `S1_a2_FLOOR_gallery-puddle-returns.mov` | cue "Allez-vous-en!": VANISH (approved) -> 1.5 s dry -> drops -> the FLOW -> glimmer cycle looped, lit, 8:00, q2, the take's sound | **candidate** (the flow itself awaits Homie's look) |
| `S1_b_FLOOR_gallery-blackout.mov` | lit pool + glimmer, lights cut on frame 15 with CENTRE's bank (gallery_show's FAIL pattern), then the dark glimmer cycle looped, 5:00, q2 | **candidate** |
| `S10_FLOOR_gallery.mov` | DRY held 5:00 (still, q8) | **candidate** |

Checks (short test): lengths exact (a first pass: the loop filter's restarting timestamps dropped every repeat -> renumbered);
frame-to-frame at the glimmer-cycle joins 0.013/1000 (seamless), vanish -> dry -> return joins <= 1.3/1000 (< 1/3 of an 8-bit
level), the only step = the lights cutting.

## 2026-10-05 (POST, MacBook) · THE GALLERY SHOW FILES (Scenes 1 + 10): paintings re-hung, 1080 full length, 4K loops; the puddle FLOW

**APPROVED by Homie (5 Oct, evening): "I guess we can call it finished… I don't see any issues in terms of how it looks. I like
how it looks when the lights are off."** The walls + show files below are approved; promotion into 01_FINAL_FOR_SHOW is next
(file management). The puddle flow's verdict to be confirmed (floor projector unconfirmed).

Homie: "the gallery scene is imperative… finish it today… paintings nice and centered on all sides"; "full length at 1080
only" (asked; 4K only as backup hold loops); puddle notes: flow outwards (not a blob scaling), no bubbles, shimmer earlier.
Credits: 6 (3 ByteDance image upscales at 2; CENTRE failed once, refunded, re-run). All on the T9; sha256 in
`04_WORKING_FILES/S1_gallery/SHA256SUMS_2026-10-05_gallery.txt`. **Nothing promoted to 01_FINAL_FOR_SHOW yet** (Homie: file
management later).

| Path (`04_WORKING_FILES/S1_gallery/…`) | What | Status |
|---|---|---|
| `1_READY_for_show_build/walls/S1-GAL-<L,C,R>_LIT_v3_{native,1440x1080/1800x1080,2880x2160/3600x2160}.png` + `_frames_*.json` + `S1-GAL_LIT_v3_SEAM_4680x1080.png` | **LIT v3: RE-HUNG** (`tools/gallery_rehang.py` on the LIT v2 natives): Raft centred (moved 8.8 cm left), Napoléon centred (6.0 cm right) on a 1.61 m centre line, the LEFT pair centred as a group with Marie-Antoinette raised 11.1 cm onto the same line. Plaster rebuilt with the room-light model (no-move rebuild = v2 to 0.0004 mean); old spots refilled with plain plaster grain (a plate ledge 43 px under the old Marie-Antoinette removed with it). 4K: gilt + paintings from the upscale (matches 1080; a source re-pin was tried: different crop, dropped) | **APPROVED 2026-10-05** (supersedes LIT v2) |
| `1_READY_for_show_build/walls/S1-GAL-<L,C,R>_DARK_v3_*` + `S1-GAL_DARK_v3_SEAM_4680x1080.png` | blackout walls from LIT v3 (`gallery_dark.py`, 5% / paintings 11%, CENTRE's puddle teal at its foot) | **candidate** |
| `1_READY_for_show_build/walls/upscale_4k/S1-GAL-<L,C,R>_LIT_v2_native_UP4K.png` | ByteDance 4k upscales of the v2 natives (4096 wide), sources of the 4K walls | source |
| `3_SHOW_FILES_1080_for_review/S1_a_<WALL>_gallery.mov` | Scene 1 tour, LIT held **15:00** (script ~11 min, the operator cuts at "Pas de flash ici!") | **candidate** |
| `3_SHOW_FILES_1080_for_review/S1_b_<WALL>_gallery-blackout.mov` | 0.5 s LIT, the lights fail **bank by bank** (LEFT f12, CENTRE f15, RIGHT f18: cut, one flicker, dead), DARK to **5:00** | **candidate** |
| `3_SHOW_FILES_1080_for_review/S10_<WALL>_gallery.mov` | Scene 10 "Light is suddenly restored": LIT held **5:00** (opens at full picture) | **candidate** |
| `3_SHOW_FILES_1080_for_review/4K_backup_loops/S1-and-S10_<WALL>_gallery_LIT_HOLD_loop.mov`, `S1_<WALL>_gallery_DARK_HOLD_loop.mov` | 32 s 4K holds (2880x2160 / 3600x2160) | **candidate** |
| `3_SHOW_FILES_1080_for_review/S1-GAL_REVIEW_tour-blackout-restored_3walls.mp4` | review: the three walls side by side through the cut | review |
| All show files | ProRes 422 HQ yuv422p10le **qscale 8** (a still encodes every frame identically: no shimmer at any q; q8 = 44 dB vs source at ~40% of q2), 24 fps, a silent stereo track (nothing generated with sound). 37 GB at 1080 + 2.4 GB of 4K loops | — |
| `2_PUDDLE_RETURN_in_progress/S1-GAL-PUDDLE-RETURN_v6flow_FLOOR_<lit,dark>_1920x1080.mov` + `_v6flow_REVIEW_lit_then_dark_fullfloor+zoom.mp4` | **the return v2 (script):** v6's drops and pause (take 2.0-4.9 s), then the water FLOWS out to the settled shape over 3.5 s (`puddle_comp.py --flow-from 4.9 --flow-s 3.5`: lobes, small surges, a bright edge; ease-out), the 2 marbles removed (`--debubble`), the glimmer from the first flow riding the edge (`--glow-start 4.9 --glow-ramp 3`), 8 s hold | **candidate, for Homie** (supersedes the `_v6_FLOOR_` eased-stop pair) |

## 2026-10-05 (VID, MacBook) · S1-GAL-PUDDLE-RETURN v4-v6 on the dark Versailles floor: v6 composited, FOR HOMIE'S REVIEW

Homie's beat: 2-3 drops, a pause, the water spreads by itself to the spill's size, stops, lies still; the teal edge glimmer by
script. 216 credits (48 + 48 + 120). Patch uploaded: media `35c82bf4-c8a0-4d72-baa7-af603f20a105` (= `05_REFERENCE_UPLOADS/
S1-GAL-PUDDLE-RETURN_ref_patch_v2floor_1920x1080.png`, sha 7761cdc1…; the old beb40508 is the pale oak). All paths in
`04_WORKING_FILES/S1_gallery/2_PUDDLE_RETURN_in_progress/` (sha256 in its `SHA256SUMS_2026-10-05.txt`).

| File | What | Status |
|---|---|---|
| `S1-GAL-PUDDLE-RETURN_v4.mp4` (5327765c…) | 4 s probe: few drops into one spot, but a raised DOMED lens of water | rejected (kept here for Homie to bin) |
| `S1-GAL-PUDDLE-RETURN_v5.mp4` (2d905202…) | 4 s probe: a thin flat film (dome fixed); no pause, round | probe, not used |
| `S1-GAL-PUDDLE-RETURN_v6.mp4` (32f2d5bc…) | 10 s: drops ~2.9-3.8 s, a pause 4.2-4.8 s, the film spreads by itself, stops by ~9.2 s, but at 1.90 x 1.63 m and off the bottom of the take from 8 s | **the source of the candidate** (usable to ~6.8 s) |
| `S1-GAL-PUDDLE-RETURN_v6_FLOOR_lit_1920x1080.mov` (8f218438…) | v6 on the lit dark-oak floor from the approved vanish's end state (= DRY): take 2.0-6.8 s, the last 0.6 s eased to a stop over 1.75 s (`--ease-src 0.6`), then an 8 s still hold with the teal glimmer (rises from 6.2 s, ramp 2.5 s, lit gain 0.55). Pool at rest ~1.25 x 1.2 m. ProRes 422 HQ 24 fps 13.96 s, the take's sound (-35.7 LUFS) | **candidate, awaiting Homie** |
| `S1-GAL-PUDDLE-RETURN_v6_FLOOR_dark_1920x1080.mov` (656e1560…) | the same on the blackout floor (`--dark`, gain 1.1): only the rim reads | **candidate, awaiting Homie** |
| `S1-GAL-PUDDLE-RETURN_v6_REVIEW_lit_then_dark_fullfloor+zoom.mp4` (810c13f0…) | review copy, H.264, full floor + zoom, lit then dark | review |

Tools: `tools/puddle_measure.py` (new: pool size over time, impacts, lock, framing, a sheet with the traced waterline);
`tools/puddle_comp.py` + a per-frame NOISE FLOOR for dark wood (exposure drift divided out, threshold from the patch's outer band
minus known water; pale oak unchanged) and `--ease-src` (the stop).

## 2026-10-05 · HANDOVER REORG: Scenes 4 + 5 into the show folder; the gallery split ready / in progress

Homie: "put all the relevant files in production ready… I'm not sure which one is which". His calls: all approved scenes
into `01_FINAL_FOR_SHOW` now (the gallery when built); Scene 5 Rich dusk plays, Cold dusk = a client option. 88 + 2
renames on the T9 (`tools/reorg_2026-10-05.py`; log `T9/SOTR/HF/REORG_2026-10-05_moves.tsv`), size-checked. **Older rows
below quote the old paths; this table is the map.** The PC must run the same script on D: (Scenes 4/5), then copy the
gallery over from the T9 in its new layout (sha256).

| New path (`SOTR_MEDIA/…`) | Was (`04_WORKING_FILES/…`) | What | Status |
|---|---|---|---|
| `01_FINAL_FOR_SHOW/1_PLAY_THESE_IN_ORDER/S4_<LEFT,CENTRE,RIGHT>_alps.mov` | `S4_alps_grade_v2/A4_matched/S4_alps_<left,front,right>.mov` | Scene 4, A4 grade, 1920x1080 ProRes HQ 29.97, 2:53, sound | **IN THE SHOW** |
| `01_FINAL_FOR_SHOW/1_PLAY_THESE_IN_ORDER/S5_<LEFT,CENTRE,RIGHT>_camps.mov` | `S5_battlefield_grade/S5_PRIMARY_rich_dusk/S5_camps_<a>.mov` | Scene 5 rich dusk, 1920x1080 ProRes HQ 25, 7:11, sound | **IN THE SHOW** |
| `01_FINAL_FOR_SHOW/4_CLIENT_OPTION_S5_cold_dusk/S5_<WALL>_camps_cold-dusk.mov` (4, incl. FLOOR) | `S5_battlefield_grade/S5_SECONDARY_cold_dusk/S5_camps_<a>.mov` | Scene 5 cold dusk | **client option** |
| `01_FINAL_FOR_SHOW/5_FLOOR_only_if_a_floor_projector/S4_FLOOR_alps.mov`, `S5_FLOOR_camps.mov` | `…_bottom.mov` | the floor angles (floor unconfirmed) | in the show folder, apart |
| `04_WORKING_FILES/superseded/S4_alps_grade_v1/` | `S4_alps_grade/` | the first Alps grade (S4) | superseded |
| `02_APPROVED_BUILDING_BLOCKS/S1_gallery/` (+ `paintings/`) | `S1_gallery/{room,centre,left,right,floor,sources}/` | chosen takes 56306f43, 2800713a, 9194a1ce, a77585ae, FLOOR v2 a650a2ac + the 4 paintings | approved sources |
| `04_WORKING_FILES/S1_gallery/1_READY_for_show_build/{walls,floor}/` | `S1_gallery/finished/…`, `floor_v2/…`, the de-sheened plate | LIT v2, DARK v1, seams, room light v2; floor plate (desheen), DRY/SPILL/holds/VANISH | **the inputs of the gallery show files** |
| `04_WORKING_FILES/S1_gallery/2_PUDDLE_RETURN_in_progress/` | `S1_gallery/puddle_return/GLIMMER_TEST_*` + SHA256SUMS | the glimmer look reference | in progress |
| `04_WORKING_FILES/superseded/S1_gallery/{walls_LIT_v1,floor_v1_pale_oak,floor_v2_vanish_v1}/` | `finished/v1_seam_matched`, `finished/floor_v1`, the pale plate, vanish v1 | replaced versions | superseded |
| `T9/SOTR/HF/_DELETE_ME_2026-10-05/SOTR_MEDIA/04_WORKING_FILES/S1_gallery/…` | unchosen NBP takes (room 3, C 7, L 3, R 3, floor v1 3, v2 3), the 8 NBP puddle edits, `floor/v2_review/`, Seedance PUDDLE-RETURN v1-v3 + the v2cut+v3 composite | unused / rejected | **for Homie to empty** |

Status notes on the T9: `04_WORKING_FILES/S1_gallery/00_STATUS_READ_ME.txt`, `S4_alps_grade_v2/00_STATUS_READ_ME.txt`,
`S5_battlefield_grade/00_STATUS_READ_ME.txt`; `01_FINAL_FOR_SHOW/00_READ_ME_FIRST.txt` and `SOTR_MEDIA/README.txt` updated.

## 2026-10-05 (late, IMG, MacBook) · S1-GAL-FLOOR v2: the dark Versailles parquet (Homie picked option A)

Homie: "I'm happy with the floor, I'm just concerned that the reflections on the floor might be problematic. If you think you
can work with them, then it's all good." Prompt `prompts/S1-GAL-FLOOR.txt` v2 (text only). 8 credits. T9 is the master.

| Path (`04_WORKING_FILES/S1_gallery/…` unless noted) | What | Status |
|---|---|---|
| `floor/S1-GAL-FLOOR_v2_a650a2ac.png` (8645ce87…) | the NBP take: aged dark oak parquet de Versailles, 10 x 4 panels (~1 m, true scale), 3168x1344 | **chosen** (Homie happy; generated source, never modified) |
| `floor/S1-GAL-FLOOR_v2_a650a2ac_desheen.png` (71b3206d…) | the same, broad falloff flattened + baked laylight glare subtracted (`tools/floor_desheen.py --tol 0.02`) | **THE FLOOR PLATE every tool builds from** |
| `floor/S1-GAL-FLOOR_v2_e60dc032.png`, `_14d53e61.png` | backups (e60: same scale, softer; 14d: panels ~1.4 m) | not used |
| `floor/S1-GAL-FLOOR_v2_73c67f9b.png` | perspective view | rejected |
| `floor/v2_review/` | raw 4-take sheet + walls-over-floor previews per take | review |
| `finished/floor_v2/S1-GAL-FLOOR_<DRY,SPILL>_1920x1080.png` + `_<DRY_HOLD,SPILL_HOLD,VANISH>_1920x1080.mov` | the floor + the drawn spill / vanish (`gallery_floor.py --wet-gain 2.5`), ProRes 422 HQ 24 fps, silent | **candidate** (the drawn glow clips NOT rendered here: rejected) |
| `finished/floor_v2/S1-GAL-FLOOR_VANISH_1920x1080.mov` (7ac6eb0f…) + `_VANISH_REVIEW_spill-vanish-dry_full+zoom.mp4` | **VANISH v2, dewetting** (`--vanish dewet --vanish-s 3.5`): frays, holes, islands, a damp ghost; 3.5 s, ends = DRY | **APPROVED 2026-10-05** (Homie: "I like it"; v1 "cheap animation scaling back" -> `floor_v2/superseded/S1-GAL-FLOOR_VANISH_v1erode_1920x1080.mov`) |
| `finished/S1-GAL_REVIEW_walls+floor_v2_SPILL.jpg` | LIT walls over the new floor with the spill | review |
| `05_REFERENCE_UPLOADS/S1-GAL-PUDDLE-RETURN_ref_patch_v2floor_1920x1080.png` (7761cdc1…) + `patch_geom_v2floor.json` (+ `_patch_native_v2floor.png`) | the Seedance patch recut from the de-sheened plate, SAME geometry as v1 (crop 1120,48 928x522, Lanczos to 1920x1080) | **reference for the VID puddle**, not yet uploaded to Higgsfield |
| `floor/S1-GAL-FLOOR_v1_a4ea7b7a.png`, `finished/floor_v1/`, `05_REFERENCE_UPLOADS/…ref_patch_1920x1080.png` + `patch_geom.json` | the pale oak floor and its patch | **superseded** by v2 (kept) |

: the puddle returns, generated + the scripted teal edge glimmer

All in T9 `SOTR_MEDIA/04_WORKING_FILES/S1_gallery/puddle_return/` (the T9 is the master for S1_gallery; copy to D: + sha256 on the PC).
Prompt: `prompts/S1-GAL-PUDDLE-RETURN.txt` (v3 on top, v2 and v1 commented). 276 credits.

| File | What | Status |
|---|---|---|
| `05_REFERENCE_UPLOADS/S1-GAL-PUDDLE-RETURN_ref_patch_1920x1080.png` (6087f6a7…) + `patch_geom.json` | 3.00 x 1.69 m patch of FLOOR a4ea7b7a centred on the spill (x 0, 1.0 m from CENTRE); media beb40508 | reference (superseded if the floor changes) |
| `S1-GAL-PUDDLE-RETURN_v1.mp4` (5eeb79be…) | 4 s probe: real beads + pool, pacing collapsed | not used |
| `S1-GAL-PUDDLE-RETURN_v2.mp4` (16e162d8…) | 15 s build; usable to 9.7 s; redrew the floor; drops read as RAIN (Homie) | **rejected** (too busy) |
| `05_REFERENCE_UPLOADS/S1-GAL-PUDDLE-RETURN_v2_first9.7s_upload.mp4` (ed92aadc…) | v2's first 233 frames, Sequel input, media 8d86953d | working |
| `S1-GAL-PUDDLE-RETURN_v3.mp4` (76218627…) | 4 s Sequel: the whole pool turns teal "gel" | **rejected** (Homie) |
| `S1-GAL-PUDDLE-RETURN_v2cut+v3_FLOOR_1920x1080.mov` | v2 cut + v3 composited into the scripted floor | review only |
| `GLIMMER_TEST_lit_on_v2_1920x1080.mov`, `GLIMMER_TEST_dark_hold_1920x1080.mov`, `GLIMMER_TEST_REVIEW_lit_then_dark_fullfloor+zoom.mp4` | the teal edge glimmer by script (`puddle_comp.py --glimmer`), lit + blackout hold | **look OK'd by Homie** ("I think it's fine"); method kept, water underneath to be replaced |
| `floor/S1-GAL-FLOOR_v1_a4ea7b7a.png` | the pale oak plate | **to be replaced** (Homie: "cheap townhouse"; darker wanted) |

## 2026-10-04 (evening) · Scene 5 camps FINAL: PRIMARY = rich dusk, SECONDARY = Cold dusk (the client chooses)

Homie: Alps A4 **approved**; camps N "all approved except the flickering on the ground in front" -> fixed -> "I think the
flicker is okay now… can we consider the camps fully done?" (the birds that still pop in/out now and then: accepted, not
worth fixing). The client sees both grades and decides. Not in `01_FINAL_FOR_SHOW` and not upscaled (Homie: not needed).

| Path (`04_WORKING_FILES/S5_battlefield_grade/…`) | What | Status |
|---|---|---|
| `S5_PRIMARY_rich_dusk/S5_camps_<front|left|right|bottom>.mov` + `review/*_REVIEW.mp4` | **PRIMARY, rich dusk (N)**: 1920x1080 ProRes 422 HQ, 25 fps, 10,770 f (430.8 s), the render's sound. Front = v5 sky mask (no pale plume silhouettes) + birds removed + ground deflickered (`tools/deflicker_ground.py`, -77%); Left/Right = birds removed; Floor = graded | **APPROVED (Homie 4 Oct)** |
| `S5_SECONDARY_cold_dusk/S5_camps_<a>.mov` + `review/` (+ `S5_camps_COLD_SHEET.jpg`) | **SECONDARY, Cold dusk (C2 = C + flame cores only)**, v5 masks, full match, same bird removal, Front deflickered. Rendered unattended after the wrap (LOG) | for the client |
| `superseded/S5_camps_front_N_v4mask_flicker.mov` (+ REVIEW) | the previous N Front (flicker, pale plume silhouettes) | superseded |
| `_new_v5/` | v5 sky masks (front: the left plume cluster's columns from the smooth v2 horizon; left: one plume column) + fire placements + fk samples | records |
| `N_matched/`, `N_nobirds/`, `N_v5_graded/`, `C2_graded/`, `C2_test/`, `C_matched/` | intermediates (graded with birds, the de-birded Front before deflicker, the C2 renders before debird, tests) | records |
| `../S4_alps_grade_v2/A4_matched/S4_alps_<a>.mov` + `review/` | **Scene 4 Alps A4** | **APPROVED (Homie 4 Oct)** |

## 2026-10-04 · Scene 6 v6.2 IN THE SHOW (4K) + Scenes 4/5 graded (Alps A4, camps N, the camps birds removed)

**SHOW FOLDER UPDATE (same names): Scene 6 = v6.2** (Homie, 4 Oct: "S6 v6.2 REPLACES v5"). The `## 2026-10-02` table's S6 rows now read v6.2.

| Path (SOTR_MEDIA/…) | What | Status |
|---|---|---|
| `01_FINAL_FOR_SHOW/1_PLAY_THESE_IN_ORDER/S6_LEFT/CENTRE/RIGHT_wars.mov` (sha256 21191345… / 428f670d… / f9f41b82…) | **Scene 6 v6.2 at 4K**: 2880/3600/2880x2160, 3,960 f, 24 fps, ProRes 422 HQ q2, 48 kHz 24-bit sound = the 1080's (corr 1.000). ByteDance aigc 4k in two overlapping halves per wall, joined, `upscale_restore.py --clamp 2` (LOG 4 Oct) | **IN THE SHOW** (v6.2 approved by Homie 4 Oct) |
| `01_FINAL_FOR_SHOW/3_HD_1080_fallback/1_PLAY_THESE_IN_ORDER/S6_<WALL>_wars.mov` + `03_CLEAN_MASTERS_no_edge/S6_<WALL>_wars_CLEAN.mov` (ae51ec57… / 2eddf365… / 5352541f…) | Scene 6 v6.2 at 1080 (= `04_WORKING_FILES/S6_v6_option/S6_<WALL>_wars.mov`, byte-identical; Scene 6 has no edge, so CLEAN = the same picture) | **IN THE SHOW** |
| `04_WORKING_FILES/superseded/S6_v5/S6_<WALL>_wars_v5_4K.mov`, `_v5_1080.mov`, `_CLEAN_v5_1080.mov` | the nine replaced v5 files | superseded |
| `04_WORKING_FILES/S6_v6_option/` | the v6.2 1080 masters, `uploads/` (full walls, failed at ByteDance), `uploads_halves/`, `4K/raw/` (the six halves + the joined intermediates), `JOBS_4K.txt`, `promote_s6_v62.py` + `.log` | records |
| `04_WORKING_FILES/S4_alps_grade_v2/A4_matched/S4_alps_<front|left|right|bottom>.mov` | **Scene 4 Alps, A4 natural daylight** (Homie's pick), from `F:/OrCha Drive/SOR Show Final/Renders (050422)/Alps/`, full exposure match, Despeck, 1920x1080 ProRes 422 HQ, 29.97 fps, 5,190 f (173.2 s), sound | **for Homie** (not yet a show file) |
| `04_WORKING_FILES/S4_alps_grade_v2/A4_matched/review/` | `S4_alps_A4_SHEET.jpg` (L|F|R, floor under, 4 times), `_floor_1to1_t*.png`, **`S4_alps_<a>_REVIEW.mp4`** (H.264 crf 18 + AAC: plays from the HDD) | for Homie |
| `04_WORKING_FILES/S5_battlefield_grade/N_matched/S5_camps_<a>.mov` | **Scene 5 camps, N rich dusk** (Homie's pick), `New Renders/Camps`, full match, 25 fps, 10,770 f (430.8 s), sound. Birds still in | the graded master (kept) |
| `04_WORKING_FILES/S5_battlefield_grade/N_nobirds/S5_camps_<front|left|right>.mov` + `_smokemap.png` | **the camps with the birds removed** (`tools/debird.py`, Homie 4 Oct), everything else the graded master through a 16-bit path, sound copied. The floor has no sky: `N_matched/S5_camps_bottom.mov` is its file | **for Homie** |
| `04_WORKING_FILES/S5_battlefield_grade/N_nobirds/review/` | `S5_camps_<a>_REVIEW.mp4` (H.264 crf 18 + AAC; the floor's from N_matched), `S5_camps_N_SHEET.jpg`, floor crops | for Homie |

## 2026-10-03 (late night) · S6 v6.2 (the organic tear) + Scene 9 studio canvas edge IN THE SHOW + S5/S4 grades

| Path (SOTR_MEDIA/…) | What | Status |
|---|---|---|
| `04_WORKING_FILES/S6_v6_option/S6_CENTRE_wars.mov` (sha256 2eddf365…) | **S6 v6.2 CENTRE**: the flag tears into ~15 ragged scraps that tumble away (`_v6_shred`), 3,960 f; LEFT/RIGHT/sound byte-identical to v6.1 (cmp) | **for Homie** (the option beside v5) |
| `04_WORKING_FILES/S6_flags_v6_preview/S6_v5_vs_v6_COMPARE.mp4` | v5 over v6.2, rebuilt | for Homie / the client |
| `04_WORKING_FILES/superseded/S6_v6_option_v6.1/` | v6.1 CENTRE (streamers) + its comparison | superseded |
| `01_FINAL_FOR_SHOW/1_PLAY_THESE_IN_ORDER/S9_b4/b6/b9_LEFT_studio.mov` (4K, sha d5093694… / 34f270ad… / 88415564…) + `2_BACKUP_LOOPS_for_operator/S9_b4/b6/b9_LEFT_studio_HOLD_loop.mov` (4K, d468b3fe… / afeb820b… / c66b935d…) + the same 6 at 1080 in `3_HD_1080_fallback/` (e5b8275d… / d724df1e… / d0ca198f… / 3a79f57b… / c668a39d… / 97fab273…) | **studio edge v4 = the canvas edge fix** (Homie: the canvas's hard edge "is going to be a problem… make the changes in the final file itself"): `edge_flow.py --canvas-edge 1503,229,1525,1248` (a ragged plaster lip beside the canvas, the canvas edge sunk into shadow at its corners; the canvas never breaks). Same recipe otherwise (b9 reproduced bit-exact without the flag; b4/b6 also pick up the 09-30 edge_flow v3 fixes). 4K: ByteDance aigc + `upscale_restore.py --clamp 2`, all PASS (b9 by the same hand-diagnosed override as 10-01: `S9_studio_canvas_edge/4K/OVERRIDE_b9.txt`). 19.29 cr | **IN THE SHOW** (Claude, on Homie's "make the changes in the final file"; reversible) |
| `04_WORKING_FILES/superseded/studio_pre_canvas_edge/` | the 12 replaced files (`_4K_v3/v5`, `_1080_v3/v5`) | superseded |
| `04_WORKING_FILES/S9_studio_canvas_edge/` | the 1080 builds, `uploads/`, `4K/` (+ `raw/`), `JOBS_4K.txt`, `_regress/` | records |
| `04_WORKING_FILES/S5_battlefield_grade/C_matched/S5_camps_<front|left|right|bottom>_C.mov` + `S5_match_C.json` | **Scene 5 graded C + the angle match** (`grade_battlefield.py match/render`), 1920x1080 ProRes 422 HQ, 25 fps, 10,770 f (430.8 s), the source's sound, first 30 frames (warm-up) dropped. Right/Bottom: the good 10,770 f stream-copied out of an overrun render (see LOG) | **DONE, for Homie** |
| `04_WORKING_FILES/S4_alps_grade/S4_matched/S4_alps_<angle>_S4.mov` + `S5_match_S4.json` + `_new/` (soft air masks, samples) | **Scene 4 (Alps) graded S4 = C's stock in daylight + angle match + Despeck** (the birds), from `New Renders/Alps`, 5,370 f (214.8 s) each, sound. Despeck replaced 17.9 / 57.9 / 6.7 / 0 px per frame (F/L/R/B) | **DONE, for Homie** |

## 2026-10-03 (night) · Scene 6 v6.1: Homie's three notes on v6, built (still an option beside v5)

| Path (SOTR_MEDIA/…) | What | Status |
|---|---|---|
| `04_WORKING_FILES/S6_v6_option/S6_LEFT/CENTRE/RIGHT_wars.mov` (sha256 ae51ec57… / 699602816… / 5352541f…) | **Scene 6 v6.1 at 1080**: `render_s6.py --final --v6` (fray fix + frayed foot, CENTRE torn to shreds 2:04.4-2:07.8, Napoléonistes tattered), 3,960 f, ProRes 422 HQ 10-bit, 48 kHz sound + `S6_scratch_sound.wav` | **for Homie** (the client chooses v5 or v6) |
| `04_WORKING_FILES/S6_flags_v6_preview/S6_v5_vs_v6_COMPARE.mp4` | v5 (top) over v6.1 (bottom) from the 1080 show files, M2 0:05-0:44 + M4/M5 1:17-1:53 + M6 1:53-2:19, 2340x1080, 1:41, no sound | **for Homie / the client** |
| `04_WORKING_FILES/superseded/S6_v6_option_v6.0/` | the v6.0 files (`_v6.0` added) and the v6.0 comparison/preview | superseded |

## 2026-10-03 · Scene 6 v6: THE MEETING 4 FLAG OPTION, beside v5 (nothing of v5 changed)

Homie: "Make sure you don't overwrite anything. This is just the second version… present both of these and see which
one they want to use." v5 stays the show's Scene 6 in `01_FINAL_FOR_SHOW`; v6 lives only in `04_WORKING_FILES/`.
`render_s6.py --v6` builds it (without the flag v5 renders bit for bit as before: three stills compared, identical).

| Path (SOTR_MEDIA/…) | What | Status |
|---|---|---|
| `04_WORKING_FILES/S6_flags_v6_preview/S6_v5_vs_v6_COMPARE.mp4` | v5 (top) over v6 (bottom), M2 0:05-0:44 + M4 1:17-1:53 + M6 1:53-2:19 back to back, 2340x1196, 1:41, caption strip, no sound | **for Homie / the client** |
| `04_WORKING_FILES/S6_flags_v6_preview/S6_v6_flags_PREVIEW.mp4` | the same three moments, v6 only, 2340x598 | for review |
| `04_WORKING_FILES/S6_flags_v6_preview/S6-FLAG-WORN_v1.mp4` (3f97708e…, 1920x1080, 89 f, HEVC 10-bit + AAC) | Edit video on the first 4 s of S6-FLAG_v2 (`prompts/S6-FLAG-WORN.txt`, job 351a10f9…, 48 cr) | **not used** (look fail: slit holes like mouths, camouflage blue, banded red; LOG) |
| `04_WORKING_FILES/S6_flags_v6_preview/S6-FLAG-WORN_compare.jpg` | input / Edit-video test / the script's wear, side by side | reference |
| `05_REFERENCE_UPLOADS/S6-FLAG_v2_first4s_upload.mp4` (d3efcda7…, media 1edaa210…) | the test's input: S6-FLAG_v2 f0-95, H.264 crf 10 + AAC | reference |
| `04_WORKING_FILES/S6_v6_option/S6_LEFT/CENTRE/RIGHT_wars.mov` (sha256 964bb483… / dd0bbe24… / a71622d2…) | **Scene 6 v6 at 1080**: three synced walls, 3,960 f, 2:45, ProRes 422 HQ 10-bit, 48 kHz 24-bit sound (mean -31 dB, peak -1.7) + `S6_scratch_sound.wav` | **design approved by Homie 3 Oct; 3 notes to fix** (`docs/NEW-SESSION.md`) |
| `04_WORKING_FILES/S5_battlefield_grade/` | Scene 5 grade: `S5_<A|B|C>_ground/sky.cube`, `_new/` (sky masks, fire placements, sample frames), `S5_grade_ALL_OPTIONS.jpg`, `test_front_C_10s.mov` (C, 250 f), `v1_old_Exports_renders/` (v1, made on the wrong, older files) | options for Homie; Claude recommends C |

## 2026-10-06 (overnight, Homie asleep, delegated) · S7 SHIP: light states, wreck, layers, the intro flight. ALL PROVISIONAL

Media on the T9 only (`/Volumes/DMD T9/SOTR/HF/SOTR_MEDIA/04_WORKING_FILES/S7_ship/`). Nothing approved by Homie yet; nothing
in `01_FINAL_FOR_SHOW`. Raw takes in `3_walls/states/` and `4_intro_video/` (job id in each name). LOG 2026-10-06 rows.

| Path (S7_ship/…) | What | Status |
|---|---|---|
| `3_walls/assembled_magic_v1/` | MAGIC HOUR, 3 walls on the day geometry (C b74194cc, L a2976650, R bd967e9d); sky = Louise's Charente photos | Claude's pick, for Homie |
| `3_walls/assembled_sunset_v2/` | SUNSET (5 Oct takes) re-aligned onto the day geometry (supersedes `_sunset_v1`, kept) | Claude's pick, for Homie |
| `3_walls/assembled_night_v2/` | NIGHT, the full moon on CENTRE (C a9ec4c60, L 23d25153, R c053079c); `_night_v1` = unaligned, kept | Claude's pick, for Homie |
| `3_walls/assembled_wreck_v1/` | WRECK: CENTRE = v2 take 40936720 (stump, the yard fallen across the deck, wet deck), sides = day | Claude's pick, for Homie |
| `5_layers/<day|magic_v1|sunset_v2|night_v2|wreck_v1>/` | per wall: `_ship.png` (RGBA), `_bgmask.png` (sea/sky), `_check.jpg` | working |
| `6_review/S7-SHIP_light_arc_preview.mp4`, `S7-SHIP_all_states_contact.jpg` | day > magic > sunset > night crossfade (2340x540, 14 s) + every state stacked | for review |
| `4_intro_video/S7-INTRO_review_v1.mp4` (+ `_3walls_4680.mp4`) | the intro: FLIGHT v2 b37921bd (trim f346) + LANDING v2 4140a014, 22.4 s 1800x1080 + sound | **for review** |
| `4_intro_video/S7-INTRO-FLIGHT_v2_b37921bd_flagwhite.mov` | the flight with the masthead flag painted white (`tools/s7_flag_white.py`) | working |
| `0_refs_louise/` | Louise Howlett's 4 images (WhatsApp, 5 Oct): the Charente sky, the Méduse's port | reference |

## 2026-10-06 (day) · Homie's review of the overnight S7 work

**APPROVED (Homie): the five light states and their timing** ("I approve all the states and times"): day, magic hour,
sunset, night, wreck. **The intro v1 is REJECTED** (brief v2: `docs/VID-BRIEF-S7-INTRO-v2.md`). On his alignment note
the walls were re-made as ONE scene (`tools/ship_seams.py`): **the current walls are `3_walls/seamed_v1/<state>/`**; the
`assembled_*` sets are superseded (kept). Media on the T9 (`04_WORKING_FILES/S7_ship/`).

| Path (S7_ship/…) | What | Status |
|---|---|---|
| `3_walls/seamed_v1/{day,magic,sunset,night,wreck}/S7-SHIP-<WALL>_1080.png` (+ `_bgmask`, `SEAMS_LOG.txt`, previews) | the three walls per state, rails meeting at both seams, sky/sea matched to CENTRE | **states APPROVED; seam fix for Homie's check** |
| `5_layers/seamed_v1/<state>/` | ship RGBA + sea/sky mask per wall | working |
| `6_review/S7-SHIP_light_arc_preview_SEAMED_v2.mp4`, `S7-SHIP_all_states_contact_SEAMED_v2.jpg` | the seamed arc + all states | for review |
| `4_intro_video/endframe/S7-SHIP-C_day_16x9_ENDFRAME.png` | 1920x1080 deck master at 16:9; its centre 1800 = the CENTRE wall (diff 0.5) | for the intro redo (end_image) |
| `4_intro_video/S7-INTRO_review_v1*.mp4` + takes | the v1 intro | **REJECTED by Homie** (kept) |

## 2026-10-07 (night, Homie asleep, delegated) · S7 SHIP: side walls BUILT OUT FROM THE MASTER + the astern first frame. ALL PROVISIONAL

Job 1 of `docs/NEW-SESSION.md` (Homie on SEAMED_v2: "the seams are still not fully aligned"). The side walls are no longer
separate generations: each continues the deck master f5180ed8 outward (`tools/ship_buildout.py`), so at both seams the rail,
bulwark, gun scale, planks and light are the master's own (seam step = the master's own neighbour-column step, ratio 0.94-0.95).
CENTRE is unchanged in every state (bit-identical to the approved files). Media on the T9 (`04_WORKING_FILES/S7_ship/`).

| Path (S7_ship/…) | What | Status |
|---|---|---|
| `3_walls/seamed_v2/{day,magic,sunset,night,wreck}/S7-SHIP-<WALL>_1080.png` (+ logs, previews) | **the three walls per state, sides built out from the master**; supersede `seamed_v1/` (kept) | **Claude's pick, for Homie** |
| `3_walls/buildout_v1/` | canvases (v1 grey, v2 guide), NBP takes, `day/` (the composite), `states/` (side-wall state takes), `aligned/`, `seamed/`, `skymatched/` (the steps), `_rejected_*` (two dropped script attempts) | working |
| `5_layers/buildout_day/`, `5_layers/seamed_v2/<state>/` | ship RGBA + sea/sky mask per wall (states split with the day mask) | working |
| `6_review/S7-SHIP_light_arc_preview_SEAMED_v3.mp4` (2340x540, 14 s) + `S7-SHIP_all_states_contact_SEAMED_v3.jpg` | the new arc + all 5 states | **for review** |
| side-wall takes used: L day d0c874d6 / R day d81714a4; MAGIC L ae66c450 / R 573c717f; SUNSET L 5b940650 / R 99de00bd (v2); NIGHT L a2aacc1b / R 42b011f5 | NBP edits, in `buildout_v1/` | Claude's picks |
| `2_intro/S7-INTRO-F1-ASTERN_v1_34a41ccb_haze.png` (+ `_flagwhite.png`, `_gullmask.png`, `_gullmask_RECIPE.py`, raw take, 2nd take b8b5fd73) | **the intro's new first frame**: from astern-quarter, ship sailing away, gull at the top of a wingbeat; ensign painted white; haze + DOF | **Claude's pick, start frame for the VID redo** |

## 2026-10-07 (day): ROUTE A, the ship intro + idles as ONE picture across the three walls (all PROVISIONAL, for Homie)
| Asset / file (T9 `04_WORKING_FILES/S7_ship/`) | What | Status |
|---|---|---|
| `7_canvas21/S7-SHIP-CANVAS21_<state>.png` (+ `_upload.png`) | 21:9 deck canvas per light state; band rows 479..1559/2038 = the seamed_v2 walls exactly | working (the geometry everything else uses) |
| `4_intro_video/routeA_21x9/S7-INTRO-FLIGHT_v5_6e515e2d.mp4` (2206x946, 20 s, sound) | the intro, one take, ends on our deck | **for review** |
| `4_intro_video/routeA_21x9/S7-INTRO_3walls_v5.mp4` / `_v5_INTO_DAY_IDLE.mp4` (4680x1080) | the intro across the 3 walls, landing on the walls / flowing into the day idle | **for review** |
| `8_idle/<state>/S7-SHIP-IDLE_<state>_3walls_LOOP.mp4` + `_LEFT/_CENTRE/_RIGHT.mov` (ProRes) | idle loops day/magic/sunset/night, 6.54 s, identical horizon motion | **for review** |
| `4_intro_video/rev/S7-INTRO_3walls_v6_INTO_DAY_IDLE.mp4` (4680x1080, 29.2 s; rebuilt 8 Oct `--trim 2 --xfade 0.25`: the water never stops) | **INTRO v6 (8 Oct)**: flight (S7-INTRO-LEADIN v1 final 93772e49, backward extension) -> reversed boarding (S7-INTRO-REV v1 final bc936046) -> lands exactly on the day walls; joined clip `S7-INTRO_v6_JOINED_21x9.mp4` | **for review; replaces v5** (v5 binned 8 Oct) |
| `4_intro_video/rev/S7-INTRO-REV_v1_bc936046.mp4` (+ `_REVERSED.mp4`), `S7-INTRO-LEADIN_v1_93772e49.mp4` (2206x946, sound); opening ref `routeA_21x9/S7-INTRO-F1-ASTERN_21x9_v2.png` | the two generated parts of intro v6 | sources of v6 |
| `8_idle/<state>/` (v2, 8 Oct) | idles rebuilt by `s7_idle.py` v2: no ship pixels in the rolled world (bow fixed), same motion; v1 binned 8 Oct | **for review; replaces v1** |
| `5_layers/seamed_v2/<state>/S7-SHIP-*_1080_bgmask_v2.png` (+ `S7-SHIP_1080_bgmask_v2check.jpg`) | refined sea/sky masks (`tools/s7_worldfill.py`); old masks kept | working |
| `6_review/S7-SHIP_idle_arc_preview_v2.mp4`, `S7-SHIP_idle_BOW_v1_vs_v2_day.mp4` | the light arc from the v2 idles; bow before/after | for review |
| `3_walls/seamed_v2/night/S7-SHIP-CENTRE_1080.png` | ropes zig-zag fixed | replaces the approved night CENTRE's top 34 rows only |
| `3_walls/seamed_v2/sunset/S7-SHIP-{LEFT,RIGHT}_1080.png` | sky harmonised to CENTRE | replaces seamed_v2 sunset sides |

## 2026-10-08 · FILE MANAGEMENT (Homie: "Anything that isn't going to make it to the show and/or isn't needed to make adjustments and changes can be binned")

T9 `04_WORKING_FILES` 413 GB -> 4.6 GB; 412 GB in `SOTR/HF/_DELETE_ME_2026-10-08/` (same paths inside) for Homie to empty.
Every move in `SOTR/HF/CLEANUP_2026-10-08_moves.tsv`; `tools/cleanup_2026-10-08.py` (pass 1 = the ship, pass 2 = the rest).
**The PC must run pass 2 on D:** (the script's header), or the next T9 sync copies the files back. Rows above that name a
binned file now describe the bin. What stays: 01, 02, 03, 05, 06, comp/; every recipe (LUTs, match JSONs, masks, scripts,
PLAN jsons, the S6 scratch sound); every chosen generated take; the gallery's building pieces + puddle take/FLOW renders;
`edge_kits`, `build_recipes`, `4K_records`; Homie's own `Final Animations/`, `HF/sea/`, `HF/SOTR/` (not judged).

| Binned | Why |
|---|---|
| `superseded/` (all: S6_v5, S6 v6.0/6.1, S4_alps_grade_v1, studio_pre_canvas_edge, studio_b9_v3, t9_replaced_*, S1_gallery, the S7 ones) | replaced versions: not the show, not inputs |
| `S5_battlefield_grade/` videos (C_matched, N_matched, N_nobirds, C2_graded, N_v5_graded, C2_test, reviews, superseded) | the show files were MOVED into 01; a regrade starts from the F: renders + the kept LUTs/JSONs |
| `S4_alps_grade_v2/A4_matched/review` + `4K/uploads` videos | review copies + upload halves (sheets, PLAN jsons kept) |
| `S6_v6_option/` 1080 files, `uploads*` videos, `4K/raw`; `S9_studio_canvas_edge/` videos | sha256-identical to 01's files, or upload/raw intermediates |
| `S6-ANIMATIC_v4_approved.mp4`, `S9-ANIMATIC_v1.mp4`, `S6_flags_v6_preview/`, gallery GLIMMER tests + review clips | references/reviews |
| `S7_ship/`: rejected intros (v1, FLIGHT v1-v3 + v5, LAND, BOARD, endframe), drafts with finals, `S7-INTRO_3walls_v6.mp4` (still-wall copy), unchosen takes, `assembled_*` (except v1) + their layers, `seamed_v1` + layers, old reviews, the v1 idles, the zig-zag CENTREs | not the show, not inputs |

| `06_PRESENTATIONS/SOTR_Projections_Handover_2026-10-08.pdf` (+ `_source.html`) | the handover for the showrunner + Louise as a 2-page A4 PDF (same text as the delivery README Part 1 and the page) | **to share** (Homie, 8 Oct) |


## 2026-10-09 (VID + script + POST, MacBook) · S7 SHIP: intro v8 + all four idles v3 (ship-free sea), from 4K sources. 933 cr this session (balance 1.62)

Homie's notes (9 Oct): the idles showed "the lines of what was erased"; the intro's ship "changes its shape" and the camera
"pauses too long on the side". v7 (descend from astern) REJECTED ("geometrically makes no sense"); v6.1 (v6 sped up) REJECTED
("looks extra bad… needs another go"). Media on the T9 (`04_WORKING_FILES/S7_ship/`). Nothing approved yet.

| Path (S7_ship/…) | What | Status |
|---|---|---|
| `4_intro_video/rev/S7-INTRO_3walls_v8_INTO_DAY_IDLE.mp4` (+ `S7-INTRO_v8_JOINED_21x9.mp4`) | **intro v8**: new flight LEADIN v4 (one ship, `_DEDUP`) into REV v1 reversed from f44; lands on the deck, into the day loop | **for Homie** |
| `4_intro_video/rev/S7-INTRO-LEADIN_v4_deb668f9*.mp4`, `S7-INTRO-REV_v1_bc936046*.mp4` (+ `_REVERSED`, `_REVERSED_from44`) | the parts v8 is built from | keep |
| `8_idle/<day,magic,sunset,night>/S7-SHIP-IDLE_<light>_*` | **idles v3**: the still ship over a ship-free generated sea, 5 s loops, one motion | **for Homie** (day still drifts sideways, accepted) |
| `9_seaplate/` | sea plates (`_v*` generated edit, `_reg`, `_upload`, `_check`) + the four sea takes used (day v1 12f1e71f, magic/sunset/night v2); `_unused/` = failed plates, the day draft, day v2 6252fc18 | keep (inputs) |
| `9_seaplate/4k/`, `4_intro_video/rev/4k/` | the six generated sources at 4K: `_UP4K_<job>.mp4` (ByteDance aigc) and `_4K_RESTORED.mov` (upscale_restore, 4412x1892 ProRes 10-bit, the source's sound): **what the loops and intro are built from** | keep (inputs) |
| `5_layers/seamed_v2/<light>/S7-SHIP-<WALL>_1080_bgmask_v3.png` | true silhouette, no sea islands | used by `--world` |
| `6_review/S7-SHIP_idle_arc_preview_v3.mp4` | the four loops crossfaded (34 s) | for Homie |
| T9 `SOTR/HF/_DELETE_ME_2026-10-09/` (3.45 GB; moves in `SOTR/HF/CLEANUP_2026-10-09_moves.tsv`) | the superseded idles v2/v3-8s, intros v6/v6.1/v7 + LEADIN v1 + drafts, the unused sea plates/takes, the old ship-in sea takes (`8_idle/S7-SHIP-IDLE_*_v1_*`) | **binned** (Homie: "we can work with this"); Homie empties |

### 2026-11-03 — reference: Sahaj's Scene 7 bird-flight draft (for the S6 hand-off)

| File | What | Status |
|---|---|---|
| `05_REFERENCE_UPLOADS/S6_handoff_Sahaj/A_flyin_m07v3_unity_03oct_ROOM.mp4` | Sahaj's rough room render (m07_v3 draft), sha256 2aaaedcc… | reference, PROVISIONAL (his final will replace it) |
| `…/A_flyin_m07v3_f0001_full.png`, `…_f0001_WALLS_1920x443.png` | its first frame, whole and cropped to the three walls | the S6 v7 hand-off target |
| `04_WORKING_FILES/S1_gallery/3_RIGHT_DAVID_v4/` (S1-GAL-R_LIT/DARK_v4 native/1080/4K, SEAM v4, `show_1080/`, `loops_4K/`; painting `02_APPROVED_BUILDING_BLOCKS/S1_gallery/paintings/src_SOTR_napoleon_david_alps_malmaison.jpg`) | RIGHT wall with David's Napoleon (3 Nov) | **candidate**, awaiting Homie (not in the show folder) |
| `04_WORKING_FILES/S6_v7_map_option/` (stills, REVIEW 2m10-2m45 clip) | S6 map v7 + sea hand-off | **candidate**, awaiting Homie |
| `04_WORKING_FILES/S9_court_behind_paper/` (stills sheet, A2 clip) | judge behind the parchment tests (A1 x3, A2, smoke B) | **candidate**, awaiting Homie's pick |

| `04_WORKING_FILES/S6_v7_map_option/_tmp_stills_alpha/`, `_tmp_S6_v7_alpha_review_146-166.mp4` (top over Sahaj frame 0, bottom over grey) | S6 v7 `--v7-alpha`: map diffuses to transparency, eased zoom (3 Nov) | **candidate**, awaiting Homie; open: straight vs premultiplied alpha for AE (built straight); stays a candidate until Sahaj's final plate |
| 2026-11-03 | S1/S10 RIGHT gallery v6 FINAL (PC, POST/script) | no generation | Homie approved the v6 stills (David's Napoleon, the frame's bottom borrowed from LEFT's real moulding: `gallery_rehang.py --reshape --bottom-from`). Built by `gallery_show.py` from `04_WORKING_FILES/S1_gallery/3_RIGHT_DAVID_v6/` and PROMOTED by `tools/promote_gallery_right_v6_2026-11-03.py` into `01_FINAL_FOR_SHOW` (S1_a / S1_b blackout / S10 at 1440x1080, 15:00 / 5:00 / 5:00; the two 4K 32 s hold loops), same show names, sha256-verified on D: and the T9. Old RIGHT files are in `04_WORKING_FILES/superseded/S1_gallery/RIGHT_v3_pre_v6/` (both drives). Darrin proxies and WhatsApp previews 01/02/09 remade on D: and copied to the T9. 0 credits. |

| 2026-11-03 | S9 court FINAL, judge behind the parchment (PC, POST/script) | 144.4 cr (7 ByteDance 4K upscales; price now ~10x the Oct records) | A2 level 2 gavel judge as a soft shadow behind the paper (`tools/court_behind_paper.py beat|strike`, `--clean` for no-burn). b3/b5/b7 + Q1-Q4 + CLEAN masters (1080) rebuilt; sound = old audio stream-copied (corr 1.0); 4K via aigc + restore, all VERDICT PASS. 17 files promoted under the same names (D: and T9 sha256-verified), old in `superseded/S9_court_pre_behind_paper/`; WhatsApp 08_S9 remade. Recipe `04_WORKING_FILES/build_recipes/S9_court_behind_paper_final.md`. |
| 2026-11-03 | S6 v14 map FINAL (PC, POST/script) | 0 cr (native 4K, no upscale) | Homie approved v14 (`render_s6.py --v6 --v7 --v7-feather --v7-alpha --final --warm 10`, new `--warm`). Rendered 130-165 s (v7 differs from v6.2 from ~135 s by design: no grey horizon glow) at scale 2 (4K) and scale 1 (1080), spliced onto the old v6.2 0-130 s (join seamless): ProRes 4444 WITH ALPHA, 165 s, old sound stream-copied, alpha 0 at the end (Sahaj's water plays underneath in the comp). Promoted: 4K `1_PLAY_THESE_IN_ORDER/S6_*_wars.mov`, 1080 `3_HD_1080_fallback/`, `03_CLEAN_MASTERS_no_edge/S6_*_wars_CLEAN.mov` (1080), sha256-verified; old in `04_WORKING_FILES/superseded/S6_v6.2_pre_v14map/`. WhatsApp 06_S6 remade. |
| 2026-11-17 | Meeting 8, S6 French retime (PC, POST/script) | no generation, 0 cr | English out, French only (Homie). `render_s6.py --retime-fr` built: TMAP knots (new->old, `docs/S6-FR-CUES.md`) from Darrin's 121.25 s track (`Sc 6 wars 4 Homie FASTER READ NO ENGLISH.wav`), physical motion at real speed; v14 bit-identical without the flag (M8h). RIGHT Monarchistes flag = white with gold fleurs-de-lis (Louise's picture) riding the generated cloth (x-locked, `tools/fleur_mask.py` from Wikimedia `Flag_of_Royalist_France.svg`), wear/dirt unchanged; the map dissolves to clear alpha as ink (v2). Homie: "Stills OK" (stills in `04_WORKING_FILES/S6_french_review/stills/`). The side-by-side WhatsApp review composite WAITS for the client's updated French-only audio (then re-transcribe, rebuild TMAP, render). Nothing in 01_FINAL_FOR_SHOW. |
| 2026-11-20 | S9 judge generated, LEAN review (PC, POST/script) | 0 cr | Review candidate, NOT approved: `04_WORKING_FILES/S9_gen_judge_review/S9_GENJUDGE_3wall_review_LEAN.mp4` + `S9_b3_CENTRE_court_GENJUDGE_LEAN.mp4`, `S9_b5_CENTRE_court_GENJUDGE_LEAN_DARREN-CUT.mp4`, `S9_b7_CENTRE_court_GENJUDGE_LEAN.mp4` (720p-source, 1800x1080). Sources: approved strike `fig_SOTR_judge_strike_s9_v1`, takes `S9-CRT-IDLE_v6_read_bc52970f.mp4` and `S9-CRT-IDLE_v7_still_663c6da9.mp4` (both passed). Build `tools/court_gen_lean.py`. |
| 2026-11-20 | S9 judge FLOW review, M9v-M9x (PC, POST/script) | 0 cr (balance 142.3) | `tools/court_gen_flow.py render --beat 3|5cut|7`: one size per file (b3 Q1, b5cut Q2, b7 Q4 torso for the whole beat per Homie M9x; no Q3 jump, no Q5 cut), one sharpness CL_GEN 0.9, flow-warp joins, round-cap mirror extension of clipped edges (PAD 360, CAP_K 0.5), torso breathing damped 0.5; affinity FFFF3FFF + watchdog. Then `tools/s9_darren_review.py` -> `S9_GENJUDGE_3wall_review_FLOW.mp4` (362.42 s, audio corr >= 0.99 except the window over his splice at 250 s). Checked: join/strike sheets `_SHEET_FLOW_b3/b5cut/b7Q4_*`, review sheet `_SHEET_FLOW_review.jpg`. REVIEW ONLY. The Q3 b7 (`..._FLOW.mp4`) is superseded by `_FLOW_Q4`. |
| 2026-11-20 | S9 judge 16:9 takes v8/v9 (PC, VID) | 133 cr (balance 9.3) | Candidates, NOT approved, NOT yet in the review: `04_WORKING_FILES/S9_judge_generated_idle/S9-CRT-IDLE_v8_read_53d48c7b.mp4` (silent read, head turns only, 15 s) and `S9-CRT-IDLE_v9_raise_bb55ff89.mp4` (raise to strike f40, whole gavel in frame, 4 s), plus 16:9 refs `S9-CRT-IDLE_REST_16x9.png`, `fig_SOTR_judge_strike_s9_v1_f40_16x9.png`. Prompts `prompts/S9-CRT-IDLE.txt` v8/v9. Next: wire into `court_gen_flow.py`, blob fix, FLOW2 review. |
| 2026-11-21 | S9 judge v10 raise (PC, VID, M10d) | 28 cr (balance 2,972) | Candidate, NOT approved: `04_WORKING_FILES/S9_judge_generated_idle/S9-CRT-IDLE_v10_raise_a49a6110.mp4` (raise ending on the strike f40 pose, 4 s, silent). Fit `_fit_16x9_v8v10.json`. Used by `court_gen_flow.py --raise-v10` for the FLOW4 b5/b7 review renders. Prompt `prompts/S9-CRT-IDLE.txt` v10. |
| 2026-11-21 | S9 judge FLOW2 review (PC, POST/script) | 0 cr | Review candidate, NOT approved: `04_WORKING_FILES/S9_gen_judge_review/S9_GENJUDGE_3wall_review_FLOW2.mp4` + beats `S9_b3_CENTRE_court_GENJUDGE_FLOW2.mp4` (Q1), `S9_b5_CENTRE_court_GENJUDGE_FLOW2_DARREN-CUT.mp4` (Q2), `S9_b7_CENTRE_court_GENJUDGE_FLOW2.mp4` (Q4 torso). Built from v8 READ SILENT + v9 RAISE WIDE (wired in, still candidates) and the approved strike `fig_SOTR_judge_strike_s9_v1`. Supersedes the FLOW review as the current candidate. |
| 2026-11-21 | S9 judge b5 FLOW5 FULL + FLOW5 review (PC, POST/script, M10e) | 0 cr (balance 2,972) | Review candidates, NOT approved: `04_WORKING_FILES/S9_gen_judge_review/S9_b5_CENTRE_court_GENJUDGE_FLOW5_FULL.mp4` (2424 f; joins 436/533/1168/1265 eyed frame by frame, smooth; f545-548 / 1277-1280 gavel head at camera = part of the approved strike) and `04_WORKING_FILES/S9_gen_judge_review/S9_GENJUDGE_3wall_review_FLOW5.mp4` (1600x522, 24 fps, 399.17 s, 9580 f; Darren's uncut mix via `tools/s9_darren_review.py --mix21 --b5 ... --b3 S9_b3_..._FLOW3.mp4 --b7 S9_b7_..._FLOW5.mp4`). Verify with `--verify --mix21`: lag 0.000 s, corr 0.99+ every window. Sheets in `_CHECK_M10e/`. Waiting for Homie's notes; nothing upscaled or in 01_FINAL_FOR_SHOW. |
| 2026-11-21 | S9 judge extension takes (PC, VID, M10g) | 434 cr this meeting (balance 2,538) | Candidates, NOT approved, in `04_WORKING_FILES/S9_judge_generated_idle/`: `S9-CRT-IDLE_v12back_fd7462ab.mp4`, `S9-CRT-IDLE_v12fwd_974a3434.mp4`, `S9-CRT-IDLE_v13fwd3_93d726b3.mp4`, `S9-CRT-IDLE_v15back_2e472e24.mp4`, `S9-CRT-IDLE_v15back2_cc468e49.mp4`, `S9-CRT-IDLE_v15back3_810949bd.mp4` (all 9:16 720p silent, Seedance extensions of the APPROVED strike chain). Rejected / unused, kept: v11 / v11b, v13bridge, v13fwd2, v14joindraft. Prompts `prompts/S9-CRT-IDLE.txt`. Built by `tools/court_ext.py`. |
| 2026-11-21 | S9 judge EXT2 review (PC, POST/script, M10k) | 0 cr (balance 2,538) | Review candidates, NOT approved: `04_WORKING_FILES/S9_gen_judge_review/S9_GENJUDGE_3wall_review_EXT2.mp4` + beats `S9_b3_CENTRE_court_GENJUDGE_EXT2.mp4` (Q1), `S9_b5_CENTRE_court_GENJUDGE_EXT2_FULL.mp4` (Q2, 2424 f), `S9_b7_CENTRE_court_GENJUDGE_EXT2.mp4` (Q4). Motion-matched grip ramp + loop-wrap ease. EXT files kept until EXT2 is approved. |
| 2026-11-21 | S9 judge v16fwd look-up take (PC, VID, M10m) | 56 cr (balance 2,482) | Candidate, NOT approved, in `04_WORKING_FILES/S9_judge_generated_idle/`: `S9-CRT-IDLE_v16fwd_8d958884.mp4` (+ `_SHEET.png`), Seedance 2.5 video_extension forward, 9:16 720p 8 s standard, sound OFF, job 8d958884; input `_M10m_R0-147_for_lookup.mp4`. Used only by the EXT3 review. Prompt `prompts/S9-CRT-IDLE.txt` v16-FWD. |
| 2026-11-21 | S9 judge EXT3 b5 + review (PC, POST/script, M10m) | 0 cr (balance 2,482) | Review candidates, NOT approved: `04_WORKING_FILES/S9_gen_judge_review/S9_b5_CENTRE_court_GENJUDGE_EXT3_FULL.mp4` (2424 f) and `S9_GENJUDGE_3wall_review_EXT3.mp4` (399.17 s, mix21, b3/b7 = EXT2, sync lag 0, corr 1.0000). Look-up take U1..U185 at out 859-1043 via `tools/court_ext.py` env EXT_LOOKUP. Waiting for Homie's notes. |
| 2026-11-21 | S9 judge EXT2 fallback folder (PC, M10l) | 0 cr | ACCEPTED AS FALLBACK by Homie 2026-11-21: `04_WORKING_FILES/S9_gen_judge_review/_KEEP_EXT2_GOOD_fallback_2026-11-21/` (EXT2 b3/b5/b7 + review). Never overwrite. Not promoted to 01_FINAL_FOR_SHOW. |

### 2026-11-22 — S2 painting melt plan (working files only, nothing approved)

- Source: `F:\OrCha Drive\SOR DESK BACK UP\RMIT Black Box first show\Final Animations\Painting melt + Ocean loop\paintingMelt_1109.mp4` (2019 Houdini 360 equirect, read-only).
- Working: `SOTR_MEDIA/04_WORKING_FILES/S2_painting_melt_plan/` (BRIEF, PLAN, reproject stills, upscale tests). Tool: `tools/melt_reproject.py`. Not a reference until Homie approves.
- Plan A masters (22 Nov, working files, NOT approved, NOT in 01_FINAL_FOR_SHOW): `SOTR_MEDIA/04_WORKING_FILES/S2_painting_melt_plan/planA/reproj/` LEFT/CENTRE/RIGHT/FLOOR `_CLEAN_4K.mov` (2880/3600/2880/3840 x 2160) + `_CLEAN_1080.mov`, 24 fps, 20.83 s, sound in. Built by `tools/melt_planA.py`.
- **APPROVED + PROMOTED 22 Nov (Homie):** `01_FINAL_FOR_SHOW/6_NEW_S2_PAINTING_MELT_play_in_show/` (show 4K, 1080 fallback, FLOOR) and `03_CLEAN_MASTERS_no_edge/S2_<W>_painting-melt_CLEAN.mov`. Show names carry no version; this is v1 (Plan A). No edge version yet.

### 2026-11-22 — S9 judge EXT4 review + S6 map-to-ship preview (working files only, nothing approved)

- `SOTR_MEDIA/04_WORKING_FILES/S9_gen_judge_review/`: `S9_b5_CENTRE_court_GENJUDGE_EXT4_FULL.mp4`, `S9_b7_CENTRE_court_GENJUDGE_EXT4.mp4`, `S9_GENJUDGE_3wall_review_EXT4.mp4` (Darren's 22 Nov cuts, 351.17 s, sync lag 0). EXT3 and `_KEEP_EXT2_GOOD_fallback_2026-11-21/` kept. Not approved, not upscaled, not promoted.
- `SOTR_MEDIA/04_WORKING_FILES/S6_map_to_ship_review/S6_map_to_ship_preview_v1.mp4` (45 s review). Not approved.

### 2026-11-22 — S9 judge EXT5 review (working files only, nothing approved)

- `SOTR_MEDIA/04_WORKING_FILES/S9_gen_judge_review/`: `S9_b5_CENTRE_court_GENJUDGE_EXT5_FULL.mp4`, `S9_b7_CENTRE_court_GENJUDGE_EXT5.mp4`, `S9_GENJUDGE_3wall_review_EXT5.mp4` (351.17 s, sync lag 0), `_EXT5_whisper_words_cutmix.json`. Try 1 kept as `_tmp_try1_*`. EXT3, EXT4 and `_KEEP_EXT2_GOOD_fallback_2026-11-21/` kept. Not approved, not upscaled, not promoted.

### 2026-11-22 — S9 raft floor water v2: APPROVED (Homie: "put it in the final ... show files") + PROMOTED

- Clean master (never overwritten): `03_CLEAN_MASTERS_no_edge/S9_b1-and-b10_FLOOR_raft-water_loop_CLEAN_4K.mov` (3840x2160, ProRes 422 HQ, 24 fps, 252 f = 10.5 s, no sound), sha256 `220a881b...6b47c`, = `04_WORKING_FILES/S9_raft/v2/S9_RAFT_FLOOR_water_loop_CLEAN_4K.mov`.
- Show: `01_FINAL_FOR_SHOW/5_FLOOR_only_if_a_floor_projector/S9_b1-and-b10_FLOOR_raft-water.mov` (63 s = 6 loops, stream copy + silent 48 kHz 24-bit), sha256 `bed6b272...6450c`.
- Backup loop: `01_FINAL_FOR_SHOW/2_BACKUP_LOOPS_for_operator/S9_b1-and-b10_FLOOR_raft-water_HOLD_loop.mov` (10.5 s + silent track), sha256 `9394be40...340ac`. Video stream md5 identical to the master in both.
- v1 (`S9_raft/v1/`) had a 1-frame hitch at 250->251 (step 1.998 rounded); not used. Read-me updated (folders 2, 5, FORMAT).

### S9 raft floor water: frame-rate OPTIONS in the show (2026-11-23, RAFT7, 0 cr)
Homie: "we will use all four as options for the show, and we'll let the showrunner decide which frame rate he wants. Alternatively, I prefer the 60 frames as it's water so it looks clean."
- A stays the default show file (unchanged). Options in `01_FINAL_FOR_SHOW/5_FLOOR_only_if_a_floor_projector/S9_raft-water_OPTIONS_frame-rate/` (own read-me + `_SHA256.txt`), each 6 loops by stream copy + silent 48 kHz 24-bit, 4K ProRes 422 HQ:
  - `..._OPTION-B_24fps-motion-blur.mov` 1512 f, 63.0 s, sha256 `22c42e25...61523`
  - `..._OPTION-C_48fps.mov` 3024 f, 63.0 s, sha256 `e5864945...6f73a`
  - `..._OPTION-D_59.94fps-smooth.mov` 3774 f, 62.96 s, sha256 `b80a0087...caf4` (Homie's preference)
- CLEAN loops in `03_CLEAN_MASTERS_no_edge/S9_b1-and-b10_FLOOR_raft-water_loop_OPTION-{B_24fps-motion-blur,C_48fps,D_59.94fps-smooth}_CLEAN_4K.mov` = the `water_motion_test/` loops (sha256 verified on copy: `ce5c1644...0218`, `006e77bb...f8f7`, `6d31bb55...29d3`). Read-me folder 5 updated.

### 2026-11-25 FINALS4: S6 French finals (NOT approved, NOT promoted, no sound yet)
- `SOTR_MEDIA/04_WORKING_FILES/S6_4K_final/S6_{LEFT,CENTRE,RIGHT}.mov`: 2880/3600/2880x2160, ProRes 4444 alpha, 24 fps, 2910 f (121.25 s).
- `SOTR_MEDIA/04_WORKING_FILES/S6_1080_final/S6_{LEFT,CENTRE,RIGHT}.mov`: 1440/1800/1440x1080, same format and length.
- Sound: Darrin's French track (`G:/SOTR/HF/Final changes/Sc 6 wars 4 Homie FASTER READ NO ENGLISH.wav`) still to mux (T9 fault). Not on the T9.

### 2026-11-25 F25: S9 judge review + S6 French sound (NOT approved, NOT promoted)
- `SOTR_MEDIA/04_WORKING_FILES/S9_gen_judge_review/S9_b5_CENTRE_court_GENJUDGE_F25_FULL.mp4` (2424 f) and `S9_GENJUDGE_3wall_review_F25.mp4` (351.17 s): Homie's two F24 snaps fixed (judge at 3:49, paper at 4:01). Review only (720p); not upscaled. Homie (F24 notes): "Fix those two and we are good to go." F25a = first pass, kept aside.
- `SOTR_MEDIA/04_WORKING_FILES/S6_4K_final/` + `S6_1080_final/S6_{LEFT,CENTRE,RIGHT}_FRsound.mov`: the FINALS4 picture (stream copy) + Darrin's French wav (pcm_s24le). Wav copy in `04_WORKING_FILES/S6_FR_audio/`.
- T9 synced with sha256 (`D:/SOTR/T9_SYNC_2026-11-25/sync.tsv`); old T9 versions in `G:/SOTR/HF/_DELETE_ME_2026-11-25/` for Homie to delete.

### 2026-11-25 F26-F28: HAND-OVER REORG, S9 Judge F25 4K + S6 French PROMOTED (Homie: "Yes, upscale S9 ... so that I can just take one folder, hand it to the show people")
- `01_FINAL_FOR_SHOW/1_PLAY_THESE_IN_ORDER/S09_the-Aftermath/S9_b3/b5/b7_CENTRE_court.mov`: the generated Judge F25, 4K, sound in (b5 = the 59 s show cut). 1080 copies in `3_HD_1080_fallback/1_PLAY_THESE_IN_ORDER/S09_the-Aftermath/`. Built by `tools/s9_4k_finish.py`.
- `01_FINAL_FOR_SHOW/1_PLAY_THESE_IN_ORDER/S06_Napoleonic-wars/S6_{LEFT,CENTRE,RIGHT}_wars.mov`: the French cut (FINALS4 picture + Darrin's French wav), 4K ProRes 4444 alpha. 1080 in `3_HD_1080_fallback/.../S06_Napoleonic-wars/`.
- Superseded (in `04_WORKING_FILES/superseded/`): S6 English v14 show files; S9 pre-F25 court files and the behind-paper court CLEANs. Binned (`_DELETE_ME_2026-11-25/`): the court strike loops, S9/S6 review tests, no-sound renders.
- No CLEAN masters exist yet for the French S6 or the generated court. `01_FINAL_FOR_SHOW/_SHA256.txt` checks every file in 01.
- 25 Nov F34 (NOT approved, review only): knife-scene stills `04_WORKING_FILES/S9_raft/knife_sf_v1/` (F1, v1b F2, F3); blades full-sabre D `S9_raft/blades_v2/S9-RAFT-BLADES-SF_v3_D_fullsabre_7ec27fce.png`; cannonball cue review `S5_cannonball/review_v1/`.
- 25 Nov F37 (review, NOT approved): knife flash v1 `SOTR_MEDIA/04_WORKING_FILES/S9_raft/knife_flash_v1/S9_b10_KNIFE_F1..F4_flash_v1_ALPHA_{3600x2160,1800x1080}.mov` (ProRes 4444 alpha, 24 fps, 1.5 s, start/end transparent, no sound; `tools/knife_flash.py`; review mp4 + sheet in the same folder). 0 cr.
- 25 Nov F37 (review, NOT approved): S5 explosion CENTRE probe v1 `SOTR_MEDIA/04_WORKING_FILES/S5_cannonball/probe_v1/S5-CANNON-PROBE_v1_CENTRE_a50011db.mp4` (Seedance 2.5, 480p, 12 s, sound on, start S5_CENTRE_last, end S6_CENTRE_first_16x9; `prompts/S5-CANNON-PROBE.txt`; review `S5-CANNON-PROBE_review_v1.mp4`). 36 cr. Not a reference until approved.
- 25 Nov F39 (review, NOT approved): knife flash v2 `SOTR_MEDIA/04_WORKING_FILES/S9_raft/knife_flash_v2/S9_b10_KNIFE_F1..F4_flash_v2_ALPHA_{3600x2160,1800x1080}.mov` (ProRes 4444 alpha, 24 fps, 1.5 s, solid, darker, edges dissolve to 0, subtle arm motion; `tools/knife_flash.py --v2`; review mp4 + sheet + masks in the same folder). 0 cr. T9 sha256.
- 25 Nov F39 (review, NOT approved): S5 explosion CENTRE probe v2 `SOTR_MEDIA/04_WORKING_FILES/S5_cannonball/probe_v2/S5-CANNON-PROBE_v2_CENTRE_a75ca3b9.mp4` (Seedance 2.5, 480p, 10 s, sound on; `prompts/S5-CANNON-PROBE.txt` v2; review `S5-CANNON-PROBE_review_v2.mp4`). 30 cr. Fast hit, but smoke covers only the lower half. T9 sha256.
- 25 Nov F40/F41 (review, NOT approved): S5 explosion CENTRE probe v3 `SOTR_MEDIA/04_WORKING_FILES/S5_cannonball/probe_v3/S5-CANNON-PROBE_v3_CENTRE_db794c9c.mp4` (Seedance 2.5, 480p, 10 s, sound on; `prompts/S5-CANNON-PROBE.txt` v3; review `S5-CANNON-PROBE_review_v3.mp4`, measure + sheets). 30 cr. Ball from the sky over the tents, hit 0.92 s, top covered 2.2 s, but the sky shows again 3-6 s. T9 sha256.
- 25 Nov F40 (review, NOT approved): S9 b10 knife F3 flash v3 `SOTR_MEDIA/04_WORKING_FILES/S9_raft/knife_flash_v2/S9_b10_KNIFE_F3_flash_v3_ALPHA_{3600x2160,1800x1080}.mov` (two separate arms). 0 cr. T9 sha256.
- 25 Nov F41 (APPROVED + PROMOTED, Homie: "With the knives, I think they are pretty good ... make sure that they are all alpha in 4K and then put them in a folder alongside the final for show files"): `01_FINAL_FOR_SHOW/1_PLAY_THESE_IN_ORDER/S09_the-Aftermath/S9_b10_KNIFE_flashes_ALPHA_overlays/S9_b10_KNIFE_F{1,2,3,4}_flash_ALPHA.mov` = F1 v2, F2 v2, F3 v3, F4 v2 (ProRes 4444 yuva444p12le, 3600x2160, 24 fps, 36 f, no sound; alpha checked 0..full, first/last frame clear). Sources stay in `04_WORKING_FILES/S9_raft/knife_flash_v2/`. Read-me + `_SHA256.txt` updated; T9 sha256.
- 25 Nov F43 (review, NOT approved): S5 cannon green probe v1 `SOTR_MEDIA/04_WORKING_FILES/S5_cannonball/alpha_v1/S5-CANNON-ALPHA_v1_ba3c61fc.mp4` + key `S5-CANNON-ALPHA_v1_KEY_1080.mov` (ProRes 4444 alpha + sound) + `review/`. 30 cr.
- 25 Nov F43 (review, NOT approved): S6 fade-in `SOTR_MEDIA/04_WORKING_FILES/S6_fadein_v1/{4K,1080}/S6_{CENTRE,LEFT,RIGHT}_wars_FADEIN.mov` (2 s from black, sound fades in). 0 cr.
- 25 Nov F44 PROMOTED (Homie: "then we can just replace the ones in the final for show files?"): the S6 fade-in files are now the show files `01_FINAL_FOR_SHOW/1_PLAY_THESE_IN_ORDER/S06_Napoleonic-wars/S6_{LEFT,CENTRE,RIGHT}_wars.mov` (4K) and the 1080 set in `3_HD_1080_fallback/`. They differ from the old ones only in frames 0-47 (2 s fade up from black, sound fades in); frames 48.. bit-identical. Old files -> `04_WORKING_FILES/superseded/S6_wars_FR_nofade/[1080/]S6_<W>_wars_FR-nofade.mov`. No CLEAN masters touched (none exist for the French S6). `tools/promote_s6_fadein.py` (+ `--t9`), log `04_WORKING_FILES/S6_fadein_v1/_promote_log.txt`. Read-me + `_SHA256.txt` updated. 0 cr.
- 26 Nov F49 (review, NOT approved): S5 cannon glow bridge draft `SOTR_MEDIA/04_WORKING_FILES/S5_cannonball/glow_v1/S5-CANNON-GLOW_{LEFT,CENTRE,RIGHT,FLOOR}.mp4` + `_review_stage.mp4`, wide take `S5-CANNON-WIDE_v1_1fedbc15.mp4` (Seedance 2.5, 21:9 480p 10 s). 32 cr (F48 worker).
- 26 Nov F51 (review, NOT approved): S5 cannon script fallback `SOTR_MEDIA/04_WORKING_FILES/S5_cannonball/fallback_v4/S5-CANNON-FALLBACK_{LEFT,CENTRE,RIGHT,FLOOR}.mp4` + `_review_stage.mp4` (`tools/cannon_fallback.py`, probe v4 CENTRE + script smoke). 0 cr. v1-v3 in the same parent folder are superseded drafts. Progress reel for the client: `06_PRESENTATIONS/S5_cannonball_progress_2026-11-26/` (D: + T9, sha256).
- 26 Nov F53 (review, NOT approved): S5 cannon script fallback v5 `SOTR_MEDIA/04_WORKING_FILES/S5_cannonball/fallback_v5/S5-CANNON-FALLBACK_{LEFT,CENTRE,RIGHT,FLOOR}.mp4` + `_review_stage.mp4`; ends on S6 no-fade f49. REVIEW S6 copies that start at f50: `fallback_v5/S6_REVIEW_trimmed_from_f50/S6_<W>_wars_FR-nofade_REVIEW_from-f50.mov` (1080, from `superseded/S6_wars_FR_nofade/1080`). 0 cr. fallback_v4 superseded.
- 26 Nov F55 (review, NOT approved): S5 cannon script fallback v6 `SOTR_MEDIA/04_WORKING_FILES/S5_cannonball/fallback_v6/S5-CANNON-FALLBACK_{LEFT,CENTRE,RIGHT,FLOOR}.mp4` + `_review_stage.mp4` (S6-speed smoke, fade to black, S6 files unchanged). 0 cr. fallback_v5 superseded.
- 26 Nov F62 (review, NOT approved): S5 cannon fallback v8 + JOIN in `04_WORKING_FILES/S5_cannonball/fallback_v8/` (Mac/T9 render; L/R/FLOOR follow CENTRE speed and saturation; speed measure now `flow_robust`). The PC's own `fallback_v8` is unchecked: rename it `fallback_v8_pc` before copying this one back to D:.
- 26 Nov F63 (review, NOT approved): S5 cannon fallback v9 in `04_WORKING_FILES/S5_cannonball/fallback_v9/` (v8 with the CENTRE wipe replaced by a smoke dissolve; ends in a fade to black; no JOIN, per Homie).
- 26 Nov F66 (APPROVED + PROMOTED, Homie: "Promote v10 now"): S5 cannon fallback v10 4K `04_WORKING_FILES/S5_cannonball/fallback_v10_4K/` -> show files `01_FINAL_FOR_SHOW/1_PLAY_THESE_IN_ORDER/S05_the-camps/S5_{LEFT,CENTRE,RIGHT,FLOOR}_cannon.mov` (3840x2160, 25 fps, 316 f, ProRes 422 HQ, pcm 48k; opens on camps f10657 = 7:06.3, ends in its own fade to black) + CLEAN `03_CLEAN_MASTERS_no_edge/S5_<W>_cannon_CLEAN.mov`. sha256 C 71e911da, F 28d6baaf, L 1083c959, R e988ebc0 (all copies verified). Read-me + `_SHA256.txt` updated. 0 cr. Copy to D: on the PC with sha256 (not done).
- 26 Nov F68 (APPROVED + PROMOTED as an ALTERNATIVE, Homie F68: "I need you to keep it as an alterntive alongside the original"): S5 camps-with-cannon `04_WORKING_FILES/S5_camps_with_cannon/` -> `01_FINAL_FOR_SHOW/1_PLAY_THESE_IN_ORDER/S05_the-camps/ALTERNATIVE_camps-ending-with-cannon_one-file/S5_{LEFT,CENTRE,RIGHT,FLOOR}_camps-with-cannon.mov` (1920x1080, 25 fps, 10973 f = 438.92 s, ProRes 422 HQ, sound in, ends in black). sha256 C 84162704, F bfc3bf62, L 6cb121bc, R 65586d5f (copies verified). The original camps + cannon files are unchanged. Read-me + `_SHA256.txt` updated. 0 cr. Working copies kept. Copy to D: on the PC with sha256 (not done).
- 29 Nov (PC SYNC): the 26 Nov Mac S5 files (cannon v10 x4, ALTERNATIVE camps-with-cannon x4, CLEAN x4, S5_cannonball fallback_v8..v10, S6_nosea_v1, S6_aron_4K_review) copied T9 -> D:, sha256 verified; `01_FINAL_FOR_SHOW` 95/95 verified on D:. `04_WORKING_FILES/S5_camps_with_cannon/` is on the T9 only (duplicate of the ALTERNATIVE show files). PC clean-up: S5 cannon tests before v10 (alpha, fallback_v1-v7, fallback_v8_pc, glow, mirror, probe_v1-v3, rethink, review, walls) and `S6_fadein_v1` moved to `D:\SOTR\_DELETE_ME_2026-11-29\` (T9 copies untouched). KEPT for v10: `probe_v4`, `gen`, `2022_reference`.
