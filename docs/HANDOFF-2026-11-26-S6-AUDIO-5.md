# HANDOFF 2026-11-26 — S6 alignment (part 5)

Mode: POST, Mac on T9, 0 credits. Replies to Homie in ASD-STE100. Show is GOING LIVE: no time for the showrunner.

## CORRECTION FROM HOMIE (overrides the question below, 26 Nov, verbatim)
"The issue is the voice is not matching the stuff coming on screen so not sure what you have investigated. its not about sahaj's scene. taht is working fine in q lab"
=> The fault is VOICE vs PICTURE EVENTS inside S6 (lip/word cues vs what appears on screen), not file sync and not Sahaj.
Note: the embedded sound = Aron wav and the 4K picture = the approved review picture (lag 0). So check the picture cue
times (`docs/S6-FR-CUES.md`, `render_s6.py --retime-fr` TMAP) against the WORDS in Aron's wav (transcribe it, word times),
list each cue that is off and by how much, then propose the re-time to Homie before any render.

## OLD QUESTION (superseded)
Which fix: (A) QLab cue: start Sahaj's clip 112.5 s (1:52.5) after the S6 start, layered UNDER S6, as in the approved
review; and/or (B) play the 1080 S6 set (same timing, ~1/3 of the data rate) if the 4K picture lags the sound in playback.

## Homie (verbatim, 26 Nov)
- "We dont have time for the showrunner to do this, we are going live. I need you to match the v4k videos to the latest audio ('/Volumes/DMD T9/SOTR/HF/Final changes/FIles from Aron/Sc 6 wars AUDIO.wav') and fix it. Look at it carefully, identtify what is off and make the adjustments."
- "The map has to end in alpha"
- "If the 1080 files are aligned, can we just use them? May be turn them into 4k? What is the fasted way to fix this"
- "All screens have to go to alpha as Sahaj's clip will be put there in qlab"

## Proved this turn (0 cr, nothing changed)
- Aron wav (48 k, 128.25 s) vs 4K CENTRE embedded sound, 2 s windows: lag 0.0000, r 1.000 from 2 s to 104 s.
  0-2 s: show fades in (r 0.80), Aron does not. 104-121 s: quiet decay tail, same loudness, low r (noise, no shift).
  Aron 121.25-128.25 s = silence (< -90 dB). Review mp4 audio = Aron wav.
- 4K and 1080: same structure (ProRes 4444 ap4h, yuva444p12le, 24 fps, 2910 f, start 0, pcm_s24le 48 k, no timecode track).
  4K data rate: CENTRE 258 Mb/s (3600x2160), LEFT 146, RIGHT 156 = ~560 Mb/s for 3 streams. 1080 set ~190 Mb/s total.
  Upscaling 1080 to 4K gives nothing: same timing, same heavy data rate.
- Alpha max per 0.5 s: LEFT + CENTRE start to clear at 116.0 s, RIGHT at 116.5 s; all 3 fully clear at 119.5 s. File ends 121.25 s.
- Approved review: Sahaj's sea is UNDER the ink from 112.5 s and visible from ~1:56 (contact sheet).
  => If QLab starts Sahaj's clip when S6 ENDS, the sea is 8.75 s late vs the review. This is the likely "not aligned".
- Second suspect: 3 x 4K ProRes 4444 at ~560 Mb/s may drop frames in playback, so the picture falls behind the sound.
- ffmpeg here has no HAP encoder (has prores_ks, dxv).

## Next
1. Get Homie's pick (A and/or B). (A) = a read-me line for QLab + tell Homie; no render. (B) = point the show at
   `3_HD_1080_fallback/1_PLAY_THESE_IN_ORDER/S06_Napoleonic-wars/`. If he wants a lighter 4K: prores_ks 4444 at a higher
   qscale (keeps alpha), test in a 04_WORKING_FILES folder first.
2. Any read-me edit: update `_SHA256.txt` (the read-me IS hashed) and copy to D: on the PC.
3. No render or spend without his yes.
