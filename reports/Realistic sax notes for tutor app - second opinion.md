# Second opinion: Iowa slicing plan

Date: 2026-12-19. Review of a proposal to build a soprano note set from the University of Iowa MIS recordings and a tiny local web page. The proposal was not executed. No audio was downloaded. Background: [Realistic sax notes for tutor app.md](Realistic%20sax%20notes%20for%20tutor%20app.md), [review](Realistic%20sax%20notes%20for%20tutor%20app%20-%20review.md), [other options](Realistic%20sax%20notes%20for%20tutor%20app%20-%20other%20options.md). License comments are a reading of published pages, not legal advice.

## Verdict

The core idea is right: use real Iowa soprano recordings, slice them, check tuning, and play them back. The order is wrong, and a few facts in the plan are wrong.

Listen first, including MTG soprano and the horns you actually play. Slice only after the ear test. The Iowa zip links work today. The original chromatic files run from concert Ab3 through Eb6, which is 32 notes, and they stop short of the E6 on the 2012 pages. A tiny web page is a good second step, after that listen.

## 1. Can realistic sax notes be generated instead of recorded?

For a reference note a sax player has to trust, recordings are still the practical source. Free synthesis can hit the right pitch and still sound like a synth. STK’s own notes say Saxofony “sometimes sounds like a saxophone.” Faust has no sax model. MIDI-DDSP can take a pitch and has vibrato and brightness controls, but the sax is a generic URMP instrument, the repo is archived, and the tone is a research demo. Newer MIDI models such as TokenSynth and LiveSynth publish note-accuracy scores well below what a tuner reference needs. Text-to-audio models cannot be trusted to land on A4 at 440 Hz.

SWAM Saxophones is the modeled instrument that can sound convincing, with dynamics, vibrato, and articulation. Its EULA forbids shipping rendered notes or building a sample-based product, and there is no public SDK. Commercial sample libraries have the same problem. So yes: there is no practical free way today to generate shippable, in-tune, realistic soprano notes that beats a real recording.

## 2. Is Iowa the best starting source?

Iowa is the best starting source for soprano and alto if the notes pass your ear. It is free, the page says the files may be used “for any projects, without restrictions,” the labels are concert pitch, and the set has pp, mf, and ff, with and without vibrato. The earlier review measured the 2012 ff A4 file at 439.67 Hz, close to 440. Iowa has no tenor.

MTG/good-sounds is the other shippable soprano set. It is already one file per note, 48 kHz, CC BY, and it covers soprano, alto, and tenor. The checked Freesound notes are tagged to A=442, about 8 cents sharp of 440. Dynamics are labeled only for some sounds. Put MTG soprano in the same listen. Do not pick a winner from the paperwork.

Known Iowa limits, from the official pages and the earlier file check:

- Michael Giles, November 1997, anechoic chamber, one Neumann KM 84, 16-bit / 44.1 kHz mono. The room is dry. A little reverb in the app is reasonable.
- The pre-2012 files are chromatic scales, note by note. The original soprano filenames run `Ab3B3`, `C4B4`, `C5B5`, `C6Eb6`, so the top of that package is Eb6, not E6. The earlier review’s pitch scan of `SopSax.NoVib.ff.C6Eb6.aiff` ended near Eb6.
- The 2012 one-note pages add E6 and omit Db6. Those files are ff extracts only, converted to 24-bit stereo, high-pass filtered, and denoised. They are a convenience for ff, and a poor source for pp and mf.
- Iowa’s post-2012 notes say most extracted regions needed noise reduction. The original 1997 files may have audible noise. That has to be judged by ear.
- No published listening review of the Iowa sax notes was found. Dry, old, and possibly noisy is a real risk. Your ear decides.

The plan’s download facts need two corrections. The page lists the 12 no-vibrato AIFFs and the 12 vibrato AIFFs, and the sizes add up to about 31 MB and 32 MB. The zip links do not 404. On 2026-12-19, `SopSax.NoVib.pp.zip`, `.mf.zip`, `.ff.zip`, and `SopSax.NoVib.zip` all returned HTTP 200, as did the individual AIFFs. The earlier review also downloaded `SopSax.NoVib.pp.zip` and found the four chromatic AIFFs inside. Either the zips or the AIFFs will do.

“About 33 notes” fits a full Ab3–E6 chromatic scale. The files named in the plan stop at Eb6, so a complete slice of those files is 32 notes per dynamic, if every semitone is present. E6, if you want it, comes from the 2012 ff extracts, and Db6 has to come from the original `C6Eb6` scale.

## 3. Technical pitfalls in the plan

Slicing is realistic here because Iowa says the scales were played note by note, and a 2007 description says each note is about 2 seconds, with ambient silence before and after. The 2012 editors split the ff scales with strip-silence. Still check the result.

- Count the slices. `Ab3B3` should give 4 notes, `C4B4` 12, `C5B5` 12, and `C6Eb6` 4. A different count means a missed gap or a split note.
- Label by order in the file, then confirm with pitch. A slicer that names notes only from detected pitch will mislabel an octave error or a cracked note.
- Sax attacks can be quiet, and releases can ring. A silence threshold that is too high will clip the tongue or the tail. A threshold that is too low will glue two notes together if the gap is short.
- Keep the attack. Trim only the silence around it, and use a fade of a few milliseconds so the cut does not click. Keep a natural release, about the recorded length, with a short fade at the end. Do not chop the note down to a blip.
- Do not peak-normalize each note. Iowa says input levels were not changed during the session, so pp, mf, and ff should stay different. Normalizing every file to the same peak erases the dynamics feature. Match loudness only if a listen shows the layers are unusable, and then do it gently, across the set.
- Retune only small errors, and only with a pitch shift that keeps duration. A few cents is plausible. A shift of a semitone or more changes the sax character. If a note is badly off, replace it from another dynamic, the vibrato set, MTG, or a later recording. Do not stretch one Iowa note across the horn.
- One file per semitone is right. Repitching a real sax by more than a semitone or two is the thing to avoid.
- WAV is right for the local prototype. For a shipped web app, keep WAV or a lossless master, and also make AAC/M4A for Safari and Opus for other browsers. The earlier size estimate was about 7 MB for a full soprano set as 96 kbps Opus.
- Name files so concert pitch is unambiguous. `written-B4_concert-A4_mf_novib.wav` is fine for soprano. Store concert pitch as the key, because the same written name is a different sounding pitch on alto and tenor. Written middle B is concert A4 on soprano, D4 on alto, and A3 on tenor.

## 4. Is pYIN ±5 cents a sensible tuning gate?

Yes, as a flag, not as a published standard. The earlier review called ±5 cents a reasonable engineering choice and found no sax-specific benchmark for it. Iowa’s checked A4 and B4 landed within about 2 cents of the labels.

Measure the stable middle of the note. Skip the attack, where the pitch often scoops, and skip the release. For a non-vibrato note, the median of that middle is the right number. For a vibrato note, the median still works if the vibrato is centered; also look at the vibrato depth, because a wide vibrato can make a median look fine while the note sounds unsettled. Check that the detected pitch is the expected octave. pYIN and other trackers can jump an octave, and soprano high notes are a likely place for that.

Treat the result in bands:

- Within about 5 cents of the A=440 target: keep it.
- About 5 to 15 cents off: listen. A real player drifts a little, and a steady 8-cent error will teach the wrong pitch. Retune only if the shifted note still sounds like that sax.
- Farther off, or the wrong octave: reject the slice and find the mistake.

MTG notes tagged A=442 will fail a ±5 cent gate against 440 if the audio really is at 442. Check the audio. Do not assume the tag.

## 5. Is the tiny web page the right first prototype?

The page is the right first prototype after a listen. It is the wrong first step.

You can judge Iowa before any slicing by playing the chromatic-scale AIFFs. Hear concert A4, a low note, and a high note, at mf, with and without vibrato. Play the same pitches from MTG soprano beside them. You play tenor mostly, and also alto, so include Iowa alto and one tenor source, VCSL or MTG, in that same sitting. A soprano-only page can come next, because Feature 1 starts on soprano. The decision about whether these free notes are good enough should include the horns you use.

If Iowa fails the ear test, slicing 12 files and building a page only delays the real fallback: a commissioned session with a written assignment.

## 6. Is “without restrictions” enough to ship?

It is the strongest free permission found for these files, and it is still not a formal license. The MIS index says the recordings “may be downloaded and used for any projects, without restrictions,” names “application developers” among the users, and asks to be told if the files helped. There is no Creative Commons or SPDX license on that page.

For a private local preview, that sentence is enough to proceed. Before a public or paid app:

- Keep a dated copy of the permission page.
- Credit the University of Iowa Electronic Music Studios, Lawrence Fritts, and the performer, Michael Giles.
- Email Lawrence Fritts, describe the app, and ask him to confirm that shipping the notes inside a free or paid app is allowed. The earlier review named him from the MIS page.
- Do not call the files public domain or CC0.

If MTG is used, CC BY requires a credit line. Shipping notes cut from a commercial library, SWAM, or a sample pack is a different and worse license problem.

## 7. What to do instead, in order

1. Listen before slicing. Play the Iowa soprano scale files, mf, vibrato and non-vibrato, against MTG soprano. Include Iowa alto and one tenor source.
2. If Iowa passes, slice one layer first: no-vibrato mf. Check that each scale file yields the expected note count, and that each slice’s pitch matches the expected concert note.
3. Then slice pp and ff, and vibrato if the straight tone passed. Keep attacks, keep the dynamic differences, and flag tuning on the stable middle of each note.
4. Fill gaps on purpose: original scales stop at Eb6; the 2012 ff files add E6 and omit Db6.
5. Build the tiny page: show the written note, play the concert pitch, and let you find it on the horn. Add a light reverb if the anechoic sound is too dry.
6. Email Iowa before any public release. If the free notes fail the listen, commission one player with a written assignment that covers app use, the horns, and the later dynamics and styles.
