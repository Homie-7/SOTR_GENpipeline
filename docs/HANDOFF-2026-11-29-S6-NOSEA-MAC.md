# HANDOFF 2026-11-29 — S6 end "no Sahaj frame" work on the Mac (26 Nov), for the PC

POST mode, Mac on the T9, 0 credits. Read this before any more S6 work on the PC.
Older S6 audio parts: `docs/HANDOFF-2026-11-26-S6-AUDIO*.md`.

## Outcome (Homie)

- Show is running. Homie: "We fixed it in Q Lab so it's all good" and "Everything worked out".
  **Nothing in `01_FINAL_FOR_SHOW` was changed.** The shipped S6 files are the same as before.
- No new show file was promoted. A new CENTRE copy with the fixed end was asked for
  ("mark it inside the folder somewhere as a new copy"), but it was never finished (see below)
  and Homie then said not to worry about it.

## What Homie saw and asked

1. In the 4K S6 files (mostly CENTRE), as the map's water-ink dissolves at the end, Sahaj's
   first frame (sky + horizon) shows through. Homie: "that horizon shouldnt be there, just
   straigth to transparency" / "only see the map with transparency ... black background under
   the African map".
2. Someone reported the 4K files "not aligning" with Aron's audio. On our side they align
   (lag 0, see `HANDOFF-2026-11-26-S6-AUDIO-5.md`). Aron's wav is 128.25 s, the picture
   121.25 s. Homie then decided to **use the sound embedded in the 4K files, not the separate
   wav**. All three walls carry the same pcm_s24le 48 kHz stereo, 121.25 s.

## Cause of the horizon

`tools/render_s6.py`, `MapJourneyV7.morph()`: the `sink` term blends the map toward
`self.sea_low`, a blurred copy of Sahaj's first frame (`A_flyin_m07v3_unity_03oct_ROOM.mp4`).
It starts at old 158 s (new ~110.3 s with `--retime-fr`); the ink dissolve runs 112.78-120.25 s.

## Code change (committed with this file)

`tools/render_s6.py`:
- `--no-sea` flag (global `NO_SEA`): sets `sink = 0.0`, so the map keeps its own colour on
  transparency and ink-dissolves to clear alpha. Default build is unchanged.
- `_media()` maps the PC `C:\Users\Homie\Documents\SOTR_MEDIA` paths onto the T9 when run on
  the Mac. No effect on Windows.
- Checked on stills (scale 1): 108 s and 111 s identical to the old build; from ~113 s no sky,
  no horizon.
- Note: at `--scale` < 1, some blur sigmas round to 0 and OpenCV asserts. Use scale >= 1.

To make fixed 4K files on the PC (about 25 min for the tail on the Mac):
```
python tools/render_s6.py OUT --final --v6 --v7 --v7-feather --v7-alpha --retime-fr --no-sea --scale 2 --start 110 --end 121.25 --warm 5
```
Then per wall: frames 0-2639 of the shipped file (stream copy, ProRes is intra) + the tail,
audio copied from the shipped file. Check frame 2640 against the shipped one, 2910 frames total.
Write to a local disk, not the T9 (see below).

## Files made (all in `SOTR_MEDIA/04_WORKING_FILES/`, none promoted)

| File | State |
|---|---|
| `S6_aron_4K_review/S6_3walls_one-file_Aron-audio_3840x886.mp4` | Good. 3 walls side by side (L 1181 / C 1478 / R 1181 wide), Aron wav, 128.25 s, horizon still in. |
| `S6_aron_4K_review/S6_3walls_one-file_4K-file-audio_3840x886_NO-HORIZON.mp4` | Good, not eyed. Same layout, shipped walls to 110 s + 1080 no-sea tail, sound from the CENTRE 4K file, 121.25 s. |
| `S6_nosea_v1/tail_110_1080/S6_<WALL>.mov` | Good. No-sea tail at 1080, 110-121.25 s, 270 frames. |
| `S6_nosea_v1/tail_108/S6_<WALL>_picture.mov` | Partial 4K tail (render stopped by me): 301 frames from 108 s, stops at ~120.5 s. Do not use as a full tail. |
| `S6_nosea_v1/tail_110_4K/*.mov` | **Broken** (no moov atom). The T9 gave "Input/output error" at 16:25 during the write. Bin it. |
| `S6_nosea_v1/centre_4K/` | Empty. The CENTRE join never ran. |

The second 4K attempt (to the Mac internal disk) was lost when the Mac cleared its scratch folder.

## Warnings

- The T9 on the Mac gave a write I/O error mid-render (it also resets on the PC, UASP). Render
  long jobs to a local disk, then copy to the T9 with sha256.
- `tail_110_4K/` is junk and `tail_108/` is partial; move both to a `_DELETE_ME_` bin when tidy.

## Open

- Nothing waits on Homie for S6. If a fixed 4K S6 is ever wanted, use the command above.
- Git: pull this on the PC and in the T9 clone.
