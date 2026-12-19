# App playback, prior art and pitch detection for a sax ear-training tutor

Research date: 2026-12-19. About 17 tool calls. Most sources are app-store listings, vendor docs and GitHub READMEs. Reddit threads did not show up in search, so community opinion is thin.

## 1. Prior art: which apps play sax reference tones or do sax ear training with mic feedback, and what sound source do they use?

### Takeaway
Several apps already do "play a note, then check your pitch with the mic": tonestro, Saxophone Fingering Tuner, Saxophone Note Chart, TonalEnergy, Saxophone by Ear and Saxotools. TonalEnergy is the only one with documented, named sax sounds (soprano, alto, tenor, bari), described as multi-sampled. None of them documents its pitch-detection algorithm or sample sources. Nothing found does exactly this: play a realistic soprano tone, the user finds it by ear, then the app gives pitch feedback, with control over dynamics and timbre.

### Cited Findings
- **tonestro (Learn Saxophone):** listens through the mic and gives live feedback on rhythm and pitch. Its listing mentions "pitch playback for ear training". The full library needs a subscription (3-day trial). — [App Store](https://apps.apple.com/us/app/id1447013289?l=en-us); [Preply review](https://preply.com/en/blog/best-saxophone-learning-apps/); [listing summary via search](https://apps.apple.com/us/app/-/id1447013289)
- **TonalEnergy Tuner & Metronome:** sound sounds include Soprano, Alto, Tenor and Baritone Saxophone (plus brass, strings and organ). A listing describes its symphonic instrument sounds as multi-sampled. Its tuning range runs C0–C8 and it is "highly responsive to wind instruments", with an adjustable A=440 reference. The Android guide says that tapping the pitch display plays a reference note, and that the tone generator can "recognize the pitch being played and produce the same unison pitch". — [App Store](https://apps.apple.com/us/app/tonalenergy-tuner-metronome/id497716362); [TE Android user guide](https://tonalenergy.com/tet-user-guide-android); [tonalenergy.com](https://tonalenergy.com/)
- **Saxophone Fingering Tuner:** pick the sax type, choose a note, see the fingering and check your pitch in real time. — [App Store](https://apps.apple.com/us/app/id6752494241)
- **Saxophone Note Chart:** a reference sound for every note, altissimo included. — [App Store](https://apps.apple.com/us/app/id6444923798)
- **Saxophone by Ear:** a free app for learning to play by ear, with scales and a note chart. It "works with the smartphone or with your real saxophone". — [App Store](https://apps.apple.com/us/app/-/id6443945225)
- **Saxotools:** ear-training drills (pitches, intervals, melodies), including an exercise played on your own instrument. — [App Store](https://apps.apple.com/us/app/saxotools/id6448632359)
- **Smaller sax tuner apps** (TunedSax, Saxophone Tuner – Hz Generator, Find the Note) advertise real-time pitch detection. None of them names its algorithm. — [TunedSax](https://apps.apple.com/us/app/tunedsax/id6479368117); [Sax Tuner Hz Generator](https://apps.apple.com/app/id6744147615); [Find the Note](https://apps.apple.com/us/app/id1612908617)
- **Academic prior art:** a CMU student project built a saxophone app with its own pitch detector and reported about 90% detection accuracy. A TU Delft thesis on an automated sax tuning device found its fundamental-frequency stage "inadequate" and switched to dominant-frequency detection. — [CMU slides (Google Docs)](https://docs.google.com/presentation/d/1gPIdbtJGVoAYKqTawgzKFpILte2sTnre/htmlpresent); [TU Delft repository](https://repository.tudelft.nl/file/File_09acfa59-2415-4fa1-ac70-406cdfee5274?preview=1)

#### Transposition: written vs concert pitch, and what apps display
- **EarMaster:** the "transposing instrument" setting affects notation only. A moderator says tenor sax should be set to -14 semitones (major 9th). One user complained that the tenor output "sounds nothing like a saxophone", which suggests EarMaster uses a generic sound rather than a real sax sample. — [EarMaster forum](https://earmaster.com/forum/viewtopic.php?p=11359); [DE forum thread](https://www.earmaster.com/de/community/forum/topic.html?p=11358)
- **Stonekick Pitched Tuner:** has an "Instrument transposition" preference (choose Bb, Eb…). Its example: with the setting on, a C on the main screen "will play and/or tune to a Bb". So the screen shows written pitch and the app plays concert pitch. — [Stonekick transposition guide](https://stonekick.com/tuner_guide_transposition.html); [Stonekick blog](https://stonekick.com/blog/transposing-for-different-instruments.html)
- **Tuner T1 Pro:** offers a "display written pitch for transposing instruments like Bb Trumpet, Eb Alto Sax…" option. — [App Store](https://apps.apple.com/us/app/-/id954982733)
- **Tomplay's sax tuner page:** concert A shows as written F# on alto (concert A = alto written F#; the summary's "A" wording is garbled). For Bb tenor/soprano it should show written B. Note: the search summary actually wrote "E" for tenor/soprano and "A" for alto, which looks wrong, so check the page itself before quoting it. — [Tomplay sax tuner](https://tomplay.com/tools/tuner/saxophone)
- **Notation software (Noteflight, MuseScore):** switching between concert and transposed view changes only what is displayed, not the sound. Tenor's extra octave (written a major 9th above sounding) is a common source of confusion. — [Noteflight](https://notes.noteflight.com/instrument-transposition/); [MuseScore forum](https://musescore.org/en/node/3148)

### Inferences
- The established convention is to **display written pitch for the selected horn and play concert pitch**: Stonekick, T1 Pro and EarMaster's notation setting all work this way. For a Bb soprano, written B4 ("middle B" on the horn) sounds concert A4 = 440 Hz. For tenor, written B4 sounds concert A3 = 220 Hz. For Eb alto, written B4 sounds concert D4 ≈ 293.7 Hz. The app should store notes internally as concert MIDI numbers and convert to written names per horn: soprano +2, alto +9, tenor +14 semitones.
- The gap in the market is **realistic timbre plus a "find it by ear first" flow plus dynamics/style variants**. Existing apps use either generic GM/synth tones or undocumented short samples.

### Gaps
- No vendor documents its sax sound source. TonalEnergy's "multi-sampled" claim is not stated per instrument.
- No Reddit or forum threads comparing sax ear-training apps came up in search.
- Not researched in depth: Yousician (no sax course found), SmartMusic, Tomplay's playback engine, iReal Pro's sax sound, Functional Ear Trainer and Perfect Ear sound sources. I found no sources on how these handle sax.

## 2. Playback tech: sample players for web, mobile and desktop, and how to make sustained sax notes sound natural

### Takeaway
On the web, the realistic route is a **multisampled player**, either a custom Tone.js/smplr Sampler on your own recordings, or an SF2/SF3 engine (SpessaSynth, smplr Soundfont2). Off-the-shelf GM soundfonts (MusyngKite/FluidR3 via midi-js-soundfonts) are quick but generic. On iOS, `AVAudioUnitSampler` loads SF2/EXS/aupreset. On Flutter, flutter_midi_pro (FluidSynth) or flutter_soloud plus raw samples. Realism comes mostly from the source recordings: one sample per semitone or every 2–3 semitones, real dynamic layers and real vibrato. Synthetic LFO vibrato and filter "brightness" are secondary effects.

### Cited Findings
**Web**
- **smplr:** "ships eleven instruments out of the box" (Sampler, Soundfont, SplendidGrandPiano, Smolken, Versilian, Soundfont2…). The Soundfont player loads Benjamin Gleitzman's pre-rendered midi-js-soundfonts with kits `MusyngKite` (default, "sounds better but the samples are heavier") and `FluidR3_GM`. A custom `instrumentUrl` is supported. Loop options are `loop/loopStart/loopEnd`. The Soundfont "loadLoopData" option is experimental and "can produce clicks on lot of instruments". `Soundfont2` reads .sf2 files directly. Watch for files using overridingRootKey, which otherwise "play pitch-shifted from the wrong base". The README does not mention a sax. — [smplr GitHub](https://github.com/danigb/smplr); [npm](https://npmjs.org/package/smplr)
- **soundfont-player** (the older library) is archived, and its author points to smplr. — [ecosyste.ms](https://awesome.ecosyste.ms/projects/github.com%2Fdanigb%2Fsoundfont-player)
- **Tone.js Sampler:** "By automatically repitching the samples, it is possible to play pitches which were not explicitly included". It has attack/release envelopes with linear/exponential curves and `triggerAttackRelease`. The Sampler docs say nothing about looping. — [Tone.js Sampler docs](https://tonejs.github.io/docs/15.0.4/classes/Sampler.html)
- **Ready-made Tone.js sax package:** `tonejs-instrument-saxophone-mp3` extends Tone.Sampler with per-note MP3 clips. It is part of the tonejs-instruments collection, which includes a saxophone. — [jsDelivr README](https://cdn.jsdelivr.net/npm/tonejs-instrument-saxophone-mp3@1.1.2/README.md); [tonejs-instruments](https://github.com/Itamal/tonejs-instruments)
- **SpessaSynth / spessasynth_lib:** a SoundFont2 real-time synth in TS/JS. It runs in an AudioWorklet (a separate thread) and supports .sf2, **.sf3 (compressed)**, DLS and .sfogg. spessasynth_core works in any JS/WASM environment. The license metadata is inconsistent across listings (core is shown as Apache-2.0), so check each repo. — [SpessaSynth](https://github.com/spessasus/SpessaSynth); [spessasynth_lib](https://github.com/spessasus/spessasynth_lib); [spessasynth_core](https://github.com/spessasus/spessasynth_core)
- **WebAudioFont** is another option: a large bank of GM instrument presets as JS. — [GitHub](https://github.com/surikov/webaudiofont)

**iOS / macOS**
- `AVAudioUnitSampler.loadSoundBankInstrument` loads one instrument from an SF2/DLS bank, using `kAUSampler_DefaultMelodicBankMSB` / `kAUSampler_DefaultBankLSB` for normal melodic presets. Wrong bank numbers give error -10851. — [Apple docs](https://developer.apple.com/documentation/avfaudio/avaudiounitsampler.md); [Apple forum 60265](https://developer.apple.com/forums/thread/60265); [Apple forum 747640](https://developer.apple.com/forums/thread/747640)
- Sustain loops for AUSampler can be embedded in .caf files with an Instrument chunk ("single sustain loop region"). — [Apple QA1527](https://developer.apple.com/library/archive/qa/qa1527/_index.html); [TN2283 AUSampler](https://developer.apple.com/library/content/technotes/tn2283/_index.html)
- A Dec 2025 forum thread reports that monolithic sample files cannot be used with AVAudioUnitSampler on iOS. — [Apple forum 809226](https://developer.apple.com/forums/thread/809226)
- An AUv3 SF2 engine is available as open source (sf2libau). — [GitHub](https://github.com/bradhowes/sf2libau)

**Flutter / Android**
- **flutter_midi_pro:** loads SF2 and plays notes over MIDI, built on FluidSynth. Older notes mention a 1-second delay when loading an sf2. — [changelog](https://pub.dev/packages/flutter_midi_pro/versions/4.0.3/changelog)
- **flutter_soloud:** built on SoLoud (C++) and miniaudio, low-latency, with configurable buffer size and gapless looping. Does not read SF2 itself. — [pub.dev](https://pub.dev/packages/flutter_soloud); [Flutter cookbook](https://docs.flutter.dev/cookbook/audio/soloud)
- **soundfont_kit:** a pure-Dart SF2/SF3/SFZ reader and synth on top of flutter_soloud, with real-time PCM streams. — [pub.dev](https://pub.dev/packages/soundfont_kit)
- **flutter_midi_16kb:** SF2 playback via TinySoundFont plus Oboe. Android only. — [pub.dev](https://pub.dev/packages/flutter_midi_16kb)

### Inferences
- **Generic GM soundfont saxes** (MusyngKite/FluidR3 "soprano_sax", GM program 65) are the fastest MVP, but they are the type of sound users call fake (compare the EarMaster complaint above). For "as real as possible", use real single-note recordings (see Q4 sources) in a custom sampler. The repitching rule of thumb: keep it to ±1–2 semitones, so record every semitone if possible.
- **Sustained notes:** for an ear-training reference, a 2–4 s natural one-shot with a release fade sounds more natural than a looped sustain. Loops with vibrato samples click or "pulse" unless the loop is a whole number of vibrato cycles. Smplr's own warning about loop clicks supports keeping it simple.
- **Dynamics:** crossfading pp/mf/ff layers is more convincing than gain alone, because sax brightness rises with dynamic. A low-pass filter that tracks gain can fake intermediate levels. Synthetic LFO vibrato on a non-vibrato sample is acceptable if it is slow (~5–6 Hz) and shallow (±10–20 cents), but recorded vibrato sounds more real. These are standard sampler-design practice. I did not find a citable sax-specific source.
- **Stack choice:** a web/PWA (Tone.js or smplr Sampler, plus pitchy) is the fastest solo-dev path. Go native (AVAudioEngine/Oboe or JUCE) only if mic latency on iOS Safari becomes a problem (see Q3).

### Gaps
- No measured comparisons of realism or latency between these engines.
- JUCE, sfizz-WASM and js-synthesizer (FluidSynth WASM) were not researched in this pass.
- I could not confirm whether AVAudioUnitSampler honours SF2 sustain loops.

## 3. Pitch detection for the "now play it" step

### Takeaway
For a monophonic sax tuner, a time-domain detector is the standard choice: McLeod Pitch Method via **pitchy** (JS, MIT, returns a clarity score) or YIN via **pitchfinder**/aubio. These are fast and accurate enough. The main failure mode is octave errors, which matter for sax. Neural models (CREPE, SPICE) are more robust to noise but heavier. CREPE has about 22M parameters and is roughly 42x slower than SwiftF0 on CPU. On the web the biggest practical risk is the browser's own mic processing on iOS Safari.

### Cited Findings
- **pitchy:** pure-JS McLeod Pitch Method ("A Smarter Way to Find Pitch", McLeod & Wyvill). `findPitch(input, sampleRate)` returns Hz plus clarity 0–1. "fast and accurate enough to be used in real-time applications such as tuners". v4.1.0, MIT, TS types. — [GitHub](https://github.com/ianprime0509/pitchy); [npm](https://npmjs.com/package/pitchy)
- **pitchfinder:** bundles YIN, AMDF, McLeod and others. One listing says YIN is the "best balance of accuracy and speed" and McLeod is "particularly effective on lower frequencies". — [GitHub](https://github.com/peterkhayes/pitchfinder); [npm](https://npmjs.com/package/pitchfinder)
- Autocorrelation-family methods (YIN included) have "false detection problems (often 'octave errors')". — [Wikipedia: Pitch detection algorithm](https://wikipedia.com/wiki/Pitch_tracker)
- McLeod's PhD thesis adds SNAC normalisation and "robust octave detection" via a modified cepstrum. This is the basis of the Tartini tuner. — [McLeod PhD (Otago)](https://www.cs.otago.ac.nz/graphics/Geoff/tartini/papers/Philip_McLeod_PhD.pdf)
- A Stirling MSc project judged YIN "the most suitable" for a fast, accurate tuner. — [Hirst, Stirling](https://www.cs.stir.ac.uk/courses/msc/projects/PastProjects/exemplars/Richard_Hirst.pdf)
- **Neural models:** CREPE has about 22M parameters, which limits real-time deployment. SwiftF0 runs about 42x faster than CREPE on CPU. SPICE (2.38M parameters) scores in CREPE's range on noisy data. Basic Pitch (16.8K parameters) is built for polyphonic transcription, not tuning. PENN is a faster CREPE-derived model. — [SwiftF0 paper](https://arxiv.org/html/2508.18440v1); [CREPE](https://arxiv.org/pdf/1802.06182); [SPICE](https://arxiv.org/pdf/1910.11664); [Comparison pYIN/YAAPT/CREPE](https://arxiv.org/pdf/2206.14357)
- **Browser mic caveats:** Safari enables echoCancellation by default. A WebKit bug reports that high frequencies stay filtered even with echoCancellation:false (desktop and iOS). A 2026 WebKit bug reports crackling on iOS 27.0.1 mic input that was not reproduced on macOS or Android. Chrome documents its own behaviour tied to the echoCancellation constraint. — [Apple forum 804765](https://developer.apple.com/forums/thread/804765); [WebKit 192932](https://bugs.webkit.org/show_bug.cgi?id=192932); [WebKit 326286](https://bugs.webkit.org/show_bug.cgi?id=326286); [Chrome blog](https://developer.chrome.com/blog/disabling-hardware-noise-suppression/)

### Inferences
- The soprano's concert range (about Ab3–E6 plus altissimo, roughly 208–1400+ Hz fundamental) suits MPM/YIN well, with a 2048-sample window at 48 kHz (about 43 ms). Tenor (down to about Ab2 ≈ 104 Hz) needs longer windows.
- Use pitchy's clarity threshold (around 0.9) plus a median filter over a few frames. Also check octave errors against the target note: for this app the expected note is known, so octave-folding can be explicit and reported as "right note, wrong octave". That is useful feedback for soprano players, whose octave key notes are easy to split.
- Feedback latency is not critical. The user plays a sustained note, so 100–200 ms of analysis delay is fine. Hearing the reference while playing is not needed, so echo cancellation does not have to be on. Set `echoCancellation:false, noiseSuppression:false, autoGainControl:false` and test on real iPhones.

### Gaps
- I found no published sax-specific accuracy benchmark for pitchy, YIN, aubio or CREPE. No browser latency numbers (WASM or TF.js) were found either.
- aubio and torchcrepe were not checked in detail.

## 4. Storage and size: samples needed for soprano range × dynamics, and formats

### Takeaway
Free sample sets exist for the right instruments. The **University of Iowa MIS** set has Bb soprano sax, ff only, Ab3–E6 (32 notes, vibrato and non-vibrato), free "for any projects, without restrictions". The Iowa alto set and the **Philharmonia** samples (one "saxophone" zip, MP3, CC BY-SA 3.0 per mirror, license wording conflicts) cover other cases. A full soprano set (about 32 notes × 3 dynamics × 2 vibrato options, 3 s each) is small: a few MB as Opus/AAC.

### Cited Findings
- **Iowa Bb soprano sax** (Michael Giles, Nov 1997, anechoic chamber): Ab3–E6 chromatic, 32 notes each in vibrato and non-vibrato sets, **ff only**, AIFF 16-bit/44.1 kHz. File names look like `SopSax.vib.ff.B4.stereo.aif` (the metadata says mono, which contradicts the name). Zips: `SopSax.vib.ff.stereo.zip`, `SopSax.nonvib.ff.stereo.zip`. — [Iowa soprano page](https://theremin.music.uiowa.edu/MIS-Pitches-2012/MISBbSopranoSaxophone2012.html)
- **Iowa collection terms:** "Since 1997, these recordings have been freely available on this website and may be downloaded and used for any projects, without restrictions." Pre-2011 sets are "chromatic scales played note-by-note at pp, mf, and ff". There are Bb Soprano and Eb Alto sets in both the pre-2012 and post-2012 sections, and the post-2011 recordings are 24/96 stereo single-note files. — [Iowa MIS](https://theremin.music.uiowa.edu/MIS.html)
- A third-party blog says the Iowa soprano and alto saxes come in three velocity layers (375 samples), packaged as Kontakt and VST/AU. This conflicts with the official soprano page, which lists only ff, unless the post-2012 set adds pp/mf. — [Rekkerd](https://rekkerd.org/musical-instrument-samples-from-the-university-of-iowa-electronic-music-studios/); [NI blog: 5 free sax Kontakt libraries](https://blog.native-instruments.com/5-free-saxophone-libraries-for-kontakt/)
- **Philharmonia samples:** free, MP3, downloadable per sample or as a per-instrument zip. The GitHub mirror lists one `saxophone.zip` (sax type unclear) under CC BY-SA 3.0. Another page says use is free, including commercially, but the samples may not be sold or distributed "as is". — [Philharmonia](https://philharmonia.co.uk/audio-sound-samples/); [GitHub mirror](https://github.com/skratchdot/philharmonia-samples/); [Sage Audio](https://www.sageaudio.com/articles/free-orchestra-samples-philharmonia)
- **SF3** (compressed SoundFont, Ogg-based) is supported by SpessaSynth and soundfont_kit, giving "very high quality audio while being relatively light". — [spessasynth_lib](https://github.com/spessasus/spessasynth_lib); [soundfont_kit](https://pub.dev/packages/soundfont_kit)
- Commercial sampled soprano saxes exist (e.g. VSL Soprano Saxophone Full) but cannot be redistributed in an app. — [Guitar Center VSL listing](https://www.guitarcenter.com/Vienna-Instruments/Soprano-Saxophone-Full.gc)

### Inferences
- **Size estimate** (my calculation, not sourced): 32 notes × 3 dynamics × 2 vibrato options = 192 files. At 3 s mono, 96 kbps Opus is about 36 KB each, so about 7 MB in total. One dynamic without vibrato is about 1.2 MB. Raw 16/44.1 mono WAV is about 265 KB per 3 s, about 50 MB for all 192.
- **Format:** Opus/OGG is not decoded by older Safari's `decodeAudioData`, so ship AAC/M4A (or MP3) for iOS/Safari and Opus elsewhere. That is the common practice behind smplr's `formats` option. Trim leading silence so attacks are tight, because samples cut from Iowa's "chromatic scale" files need per-note slicing.
- **Range:** the Iowa soprano set's Ab3–E6 is concert pitch, about written Bb3–F#6, which covers the normal soprano range. Altissimo would need other recordings or pitch-shifting.
- **Pragmatic MVP:** Iowa soprano non-vibrato ff (and vibrato as a "jazz/warm" variant), one file per semitone, no repitching needed. Add pp/mf from the post-2012 Iowa set or Philharmonia if available, then crossfade layers for the dynamics feature. Alto and tenor would follow the same pipeline (Iowa has alto; tenor sources were not checked).

### Gaps
- Not verified: post-2012 Iowa soprano dynamics, Philharmonia sax types and note counts, and the exact Philharmonia license.
- No free tenor sax multisample source was checked in this pass.
