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

## Part 6 (live chat, 26 Nov): voice vs picture events CHECKED, 0 cr, nothing changed
- Aron wav voice = Darrin wav voice, 4 s windows, lag 0.000, r 1.00 from 0 to 104 s.
- faster-whisper medium fr on Aron wav (`docs/S6-ARON-WORDS-2026-11-26.txt`): every word time = the S6-FR-CUES table (within 0.04 s; first word 16.16 vs 15.94).
- Picture events in the approved review (`06_S6_wars_FRENCH_review.mp4`, wall brightness rise peaks): AUSTERLITZ L 33.33, WAGRAM R 34.62,
  IÉNA C 36.21, EYLAU L 37.83, FRIEDLAND R 39.04, famine L 45.71, executions R 47.42, mort C 49.21, LIBERTÉ L 52.79, ÉGALITÉ C 53.96,
  FRATERNITÉ R 55.46, WATERLOO C 63.33. Spoken: 33.06, 34.26, 35.92, 37.52, 38.74, 45.38, 47.12, 48.88, 52.86, 54.20, 55.82, 63.00.
  => In the files, each picture is ON its word (peak 0-0.4 s after the word; the bloom starts 0.35 s before). No cue is off in the file.
- So the fault is in show playback, not in the files. Asked Homie: which moment, early or late, by how much, does the gap grow, and
  does QLab play the embedded sound or a separate wav.

## Part 7 (live chat, 26 Nov): side-by-side review for Homie, 0 cr
- Homie: "can you do a composite render with arons final audio and our 4k files so I can hear and see side by side" /
  "I am told its not aligning at some point, but I cant talk to him right now so I need to hear and see myself".
- Built `04_WORKING_FILES/S6_aron_4K_review/S6_4K_with_Aron_final_audio_REVIEW.mp4` (2144x600, 24 fps, 128.25 s, H.264 + AAC):
  the 3 show 4K files (alpha over black) scaled side by side + Aron wav as sound. Frames at 34.8 s and 64 s checked (Austerlitz/Wagram, Waterloo).
  ffmpeg on the Mac has no drawtext: labels via a Pillow PNG; no burned timecode (use the player's clock).
- NEXT: wait for Homie's notes (which moment is off, early or late). Nothing changed in 01_FINAL_FOR_SHOW.
