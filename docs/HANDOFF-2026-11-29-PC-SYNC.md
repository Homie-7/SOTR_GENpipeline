# HANDOFF 2026-11-29, PC SYNC + PC CLEAN-UP (POST, PC). 0 cr (balance 1,961.85).

## Homie's words (29 Nov, verbatim)
- "in T9 SOTR HF SOTR gen pipeline there will be a README or a handover file from today's date which gives you a full information on what happened what changes were made so I just need you to kind of update things on this end"
- "Once everything is done, make sure you get rid of everything obsolete or no longer needed so that we can free up the space"
- "I mean on this computer, not on the T9"

## Done in the old chat (local_bb9080b5)
- Repo: PC main, origin and the T9 clone all at af32ef1 (Mac commits merged by fast-forward; `._*` added to .gitignore; 21 `._*` files removed from the T9 working tree).
- Remote Control on; the F57 chat archived (sotr-finals2 local_be5931ed NOT touched).
- Mac changes (from `docs/HANDOFF-2026-11-29-S6-NOSEA-MAC.md`, `HANDOFF-2026-11-26-F68-PC-SYNC.md`): S5 cannon v10 promoted (F66), S5 ALTERNATIVE camps-with-cannon promoted (F68), S6 audio checks, `render_s6.py --no-sea` flag (not used; Homie: "We fixed it in Q Lab so it's all good"). `_media()` is a no-op on Windows (checked), so no PC path change.
- D: `04_WORKING_FILES/S5_cannonball/fallback_v8` (PC run, EMPTY) renamed `fallback_v8_pc` (+ .log, .watch).
- D: `01_FINAL_FOR_SHOW/00_READ_ME_FIRST.txt` + `_SHA256.txt` overwritten from the T9 (D: had only older wordings of the same lines); old copies in `04_WORKING_FILES/superseded/*_PC_2026-11-25.txt`. sha256 equal.
- MEDIA COPY T9 -> D: RUNNING in the old chat (background): scratchpad script
  `C:\Users\Homie\AppData\Local\Temp\claude\1a87b61f2be73074\152e32f3-ae5b-4064-baed-20e405caad59\scratchpad\copy_t9_to_d.py`,
  log `...\scratchpad\copy.log` (ends with `DONE ok N bad M` then `EXIT 0`). 189 files (~150 GB) from `...\scratchpad\diff2.txt`,
  each copied to `.part`, sha256-checked against the T9, then renamed. Never overwrites. SKIPPED on purpose: `04_WORKING_FILES/S6_nosea_v1/tail_110_4K` (broken, no moov) and `tail_108` (partial).
  Includes the ~70 GB `04_WORKING_FILES/S5_camps_with_cannon/` (same files as the ALTERNATIVE show files).

## NEXT (new chat)
1. Wait for `copy.log` EXIT. If `bad` > 0 or a `.part` file remains, re-run the script (it skips finished files).
2. Verify the D: show files against `01_FINAL_FOR_SHOW/_SHA256.txt` (paths relative to 01_FINAL_FOR_SHOW). Each `03_CLEAN_MASTERS_no_edge/S5_<W>_cannon_CLEAN.mov` = its show file. D: `S05_the-camps` holds camps x4, cannon x4, `S05_2022_cannonball_explosion_ALPHA_reference.mov`, ALTERNATIVE folder (4).
3. LOG row + REGISTER line ("29 Nov: 26 Nov S5 files synced T9 -> D:, sha256 verified"), NEW-SESSION "THE TASK, RIGHT NOW" line, CLAUDE.md current-stage line. Commit HEAD-EOL, push, `git pull` in `G:\SOTR\HF\SOTR_GENpipeline`.
4. PC CLEAN-UP (Homie: on THIS computer, NOT the T9). Claude never hard-deletes: move obsolete media to `D:\SOTR\_DELETE_ME_2026-11-29\` (same drive = a rename, fast) with a moves TSV (`D:\SOTR\CLEANUP_2026-11-29_moves.tsv`), then tell Homie the bin size and that he empties it. Candidates: old `_DELETE_ME_*` bins already on D: (tell Homie their sizes; he empties them), superseded cannon tests (`S5_cannonball` probe/v8test*/fallback_v4..v9, `fallback_v8_pc`, glow/mirror/alpha/walls tests), duplicate `04_WORKING_FILES/S5_camps_with_cannon/` (= ALTERNATIVE show files), S6 test folders, `C:` temp render caches. KEEP: everything in 01, 02, 03, recipes, the chosen sources a show file is rebuilt from (see the 8 Oct rule in CLAUDE.md), `comp/` (never touch). Check that every binned item also exists on the T9 or is truly a test. Use judgement; when in doubt, keep.
5. Note: another python job (`tools/build_set.py --force --only=camps`, PID 30040) was running on the PC on 29 Nov; it is not ours. Check what it is before touching camps files.
6. Report to Homie in STE: what the Mac changed, what was synced, what was binned and its size, what is open. Nothing waits on Homie for S5 or S6.
