# Review: Realistic sax notes for tutor app

Skeptical fact-check of [Realistic sax notes for tutor app.md](Realistic%20sax%20notes%20for%20tutor%20app.md), checked against the official pages, license texts, GitHub repositories, and downloaded audio named below. Date: 2026-12-19.

Status key: **CONFIRMED**, **WRONG**, **UNVERIFIABLE**, **MISSING**.

The largest error is licensing-adjacent but factual: the Iowa saxophone sets are not ff-only. The original pre-2012 pages publish pp, mf, and ff, with and without vibrato. The report looked only at the later individual-note pages, which contain ff extracts.

## 1. Licensing

### University of Iowa MIS

**CONFIRMED — permission wording.** The MIS index says the recordings “may be downloaded and used for any projects, without restrictions,” and asks to be told if they helped. The same paragraph says they are used by “musicians, application developers, teachers, students, and researchers.” There is still no SPDX or Creative Commons license.  
Source: https://theremin.music.uiowa.edu/MIS.html

**CONFIRMED — saxophones offered.** The site menu lists Bb Soprano Saxophone and Eb Alto Saxophone only. No tenor and no baritone.  
Source: https://theremin.music.uiowa.edu/MIS.html

**WRONG — “ff only.”** The pages the report cites, `MIS-Pitches-2012/MISBbSopranoSaxophone2012.html` and `MISEbAltoSaxophone2012.html`, do list only ff individual notes. Those pages are not the whole collection. The original pages list pp, mf, and ff chromatic scales, with and without vibrato, and the matching zip files download:

- Soprano: https://theremin.music.uiowa.edu/MISsopranosaxophone.html  
  Zips include `SopSax.NoVib.pp.zip`, `.mf.zip`, `.ff.zip` and the vibrato equivalents. Downloaded `SopSax.NoVib.pp.zip` contains four chromatic AIFF files (`Ab3B3`, `C4B4`, `C5B5`, `C6Eb6`), 16-bit / 44.1 kHz mono.
- Alto: https://theremin.music.uiowa.edu/MISaltosaxophone.html  
  `AltoSax.NoVib.pp.zip` exists (HTTP 200, about 8.3 MB). The page lists pp, mf, and ff for both vibrato and non-vibrato.

Corrected statement: Iowa soprano and alto were recorded at pp, mf, and ff, with and without vibrato. The convenient one-note files on the 2012 pages are ff extracts only. The pp and mf layers have to be sliced out of the chromatic-scale files.

**WRONG — “newer sets” as the place to look for pp/mf.** The post-2012 introduction says those files were extracted from the pre-2012 ff scales, converted to 24-bit / 44.1 kHz stereo, high-pass filtered, and denoised. They are not a new 24/96 re-recording of the sax, and they do not add pp or mf.  
Source: https://theremin.music.uiowa.edu/MISPost2012Intro.html

**WRONG — format of the files on the cited soprano page.** That page’s table says “16-bit, 44.1 kHz, mono.” The downloaded `SopSax.nonvib.ff.A4.stereo.aif` is 24-bit, 44.1 kHz, stereo. The 16-bit mono description is true of the original pre-2012 files.

**WRONG — range stated as a complete chromatic Ab3–E6.** The downloaded post-2012 zips each contain 32 notes from Ab3 to E6, and **Db6/C#6 is absent** from both the vibrato and non-vibrato sets. The original soprano chromatic files are named through `C6Eb6`. A pitch scan of `SopSax.NoVib.ff.C6Eb6.aiff` ends near Eb6 (about 1260 Hz), not E6. The 2012 pages add an E6 file that the original chromatic filename does not include.

Corrected statement: cite the range as Ab3–E6 only for the 2012 individual-note extracts, and note the missing Db6. Do not treat Ab3–E6 as an unbroken chromatic scale in every Iowa soprano package. Alto on the 2012 page is Db3–Ab5, ff, vibrato and non-vibrato: that part is confirmed.

**CONFIRMED — performer and session.** Michael Giles, November 1997, anechoic chamber, Neumann KM 84. The soprano page misspells the mic “Neumman”; the alto page spells Neumann.  
Sources: the soprano and alto pages above.

**CONFIRMED — “over 270 research papers.”** That sentence is on the Iowa pages. It is Iowa’s own claim, not an independent count.

**CONFIRMED — third-party “three velocity layers.”** Rekkerd (2007) says the samples “can be used without restriction,” which matches Iowa, but it does not itself say “three velocity layers.” The blog that does is bigcat Instruments, which describes the Iowa saxophones as “fully sampled in 3 velocity layers.” That description matches the pre-2012 pp/mf/ff pages. The report was wrong to leave the extra layers unconfirmed.  
Sources: https://rekkerd.org/musical-instrument-samples-from-the-university-of-iowa-electronic-music-studios/ and http://bigcatinstruments.blogspot.com/2014/03/bigcat-saxophone-collection.html

**CONFIRMED — Iowa labels are concert pitch.** pYIN on the downloaded non-vibrato ff files: A4 median 439.67 Hz, B4 median 493.51 Hz. Written B4 on soprano would be concert A4; the file named A4 is concert A4.

### MTG / good-sounds

**CONFIRMED — Zenodo license conflict, including the newer version.** Record 820937 and version 1.1 (4588740) both say in the description “Creative Commons Attribution-NonCommercial 4.0” and in the Rights field “Creative Commons Attribution 4.0 International.”  
Sources: https://zenodo.org/records/820937 and https://zenodo.org/records/4588740

**CONFIRMED — dataset contents as described.** 15 musicians, 12 instruments including `sax_soprano`, `sax_alto`, `sax_tenor`, `sax_baritone`, mono FLAC 48 kHz, dynamics field “for some sounds” (p, mf, f), klass labels including good-sound and bad, 0–10 ratings. The dynamics field is explicitly optional (“for some sounds”), which the report already flagged as unverified per note.

**CONFIRMED — Freesound copies are CC BY 3.0, and soprano and tenor are both there.**  
- Soprano C#6, sound 359692: Attribution 3.0, 48 kHz / 24-bit mono, duration 4.000 s, tag `tuning reference::442.0`. https://freesound.org/people/MTG/sounds/359692/  
- Tenor E5, sound 359246: Attribution 3.0, duration 4.563 s, same 442.0 Hz reference. https://freesound.org/people/MTG/sounds/359246/  
- Packs exist for soprano (20251), alto (20239), tenor (20247), and baritone (20253).

**MISSING — A=442.** The report never mentions that the Freesound MTG notes are tagged to a 442 Hz tuning reference. 442/440 is about +7.8 cents. A ±5 cent gate against A=440 would reject or retune these files. Check every MTG note; do not assume 440.

**CONFIRMED — MTG Solo Sax SFZ includes soprano, and the license is CC BY 4.0.** The README lists soprano, alto, tenor, and baritone, built from Freesound packs 20251, 20239, 20247, and 20253, 24-bit / 48 kHz mono FLAC, 2 velocity layers (baritone 3), 3 round-robins, CC1 vibrato, breath and key-click noises, non-looped presets. The LICENSE file is the Creative Commons Attribution 4.0 text. The sfzinstruments page also says CC-BY-4.0 and 110 MB.  
Sources: https://github.com/sfzinstruments/MTG.SoloSax/ and https://sfzinstruments.github.io/woodwinds/mtg_solo_sax

**CONFIRMED — CC BY allows shipping in an app if the credit is given.** CC BY 3.0 and 4.0 allow commercial use and redistribution. They require attribution. Using the SFZ package means crediting both the Freesound recordings (CC BY 3.0) and the SFZ/loop work (CC BY 4.0). The good/bad labels live in the Zenodo database; the Freesound pages checked here do not carry those klass labels. Avoiding Zenodo because of the NC sentence is the cautious reading. It also means the “good tone vs bad tone” labels are not automatically available from the Freesound copies.

### Philharmonia

**CONFIRMED — official terms.** “You are free to use these samples as you wish, including releasing them as part of a commercial work. The only restriction is that they must not be sold or made available ‘as is’ (i.e. as samples or as a sampler instrument).”  
Source: https://philharmonia.co.uk/resources/sound-samples/ (the old `/audio-sound-samples/` URL redirects or serves the same terms).

**CONFIRMED — an app that plays one exposed note per pitch is the restricted use.** The parenthetical names samples and sampler instruments. Isolated reference notes are that case. The report’s caution is right.

**WRONG or incomplete — CC BY-SA.** The current official page does not mention Creative Commons. The unofficial mirror README adds CC BY-SA 3.0. Do not treat BY-SA as the official current license. The “as is” restriction is the official one.  
Source: https://github.com/skratchdot/philharmonia-samples/

**MISSING — what is in `saxophone.zip`.** The official per-instrument zip URL used by the mirror now 404s. The current site offers `Woodwind.zip`; that S3 object returned 403 to a direct download. The mirror’s `audio/saxophone/` folder contains 733 MP3s. Filenames run chromatically from D3 to G6, with no gaps in that list. Dynamics include pianissimo, piano, mezzo-piano, mezzo-forte, forte, and fortissimo. Articulations include normal, staccato, legato, subtone, flutter-tonguing, slap-tongue, and trills. pYIN on mirror files: A3 median 213.57 Hz, A4 median 429.62 Hz, E6 median 1317.51 Hz. Labels match concert pitch, but the measured A3 and A4 are about 40–50 cents flat of A=440, while E6 is on pitch. Philharmonia’s own saxophone guide gives a frequency range of 125–900 Hz, which fits alto better than soprano. The orchestra does not name the sax in the sample filenames.

Corrected statement: the Philharmonia sax set is an unnamed orchestral saxophone, most likely alto, with several dynamics and articulations, distributed as MP3. It is still the wrong source for this app because of the “as is” clause, and the tuning of at least some notes needs checking before any other use.

### Native Instruments, VSL, Spitfire, SWAM

**CONFIRMED — NI wording.** Current NI EULA (inMusic NI GmbH, version 2026-07-01), §3.7: samples may be used in commercial or non-commercial music and audio productions; use “for the creation of a sound library or as a sound library for any kind of synthesizer, virtual instrument, sample library, sample-based product or other musical instrument is strictly prohibited”; “Individual samples, sound sets or audio loops may not be distributed (commercially or otherwise) standalone.” §3.1 bars use for data mining and “training artificial intelligence technologies.” The EULA is the general NI sound license; it is not a Session Horns-only document. Session Horns is covered if it is an NI sound library, which the report states.  
Source: https://www.native-instruments.com/en/pages/end-user-license-agreements

**CONFIRMED — VSL wording.** §3(a) forbids distributing the Software or the Sounds. §3(g) forbids mixing, combining, or editing the sounds “for use as sounds, multisounds, samples, multisamples, wavetables, soundsets, programs or patches in a sampler, microchip, computer, software, game console or any sample playback device.” §5: “Multimedia and Game Music use of the Software is restricted to use within the musical compositions themselves.” The page is dated August 26, 2026, and also bans AI training.  
Source: https://www.vsl.co.at/legals/license

**CONFIRMED — Spitfire wording.** Commercial recordings are royalty free. “It is not permitted to use the sounds to create another sample library, or something that can be construed as such.” The same article says a use is likely inside the EULA when the recordings are “not presenting these recordings in a way they can be played, recorded and exported.” An interactive note player presents them that way.  
Source: https://support.spitfireaudio.com/en/articles/11815239-are-spitfire-audio-sample-libraries-royalty-free-and-can-i-use-them-on-commercial-recordings

**CONFIRMED — SWAM EULA v4, 16 September 2025.** Section III copies the NI sample-library prohibition and adds that re-sampling, re-issuing, and redistribution need prior written permission. SWAM is a modeling instrument, but the sound license still forbids distributing individual samples standalone and building a sample-based product.  
Source: https://static.audiomodeling.com/eula/Audio%20Modeling%20-%20End%20User%20License%20Agreement%20-%20v4.pdf

**CONFIRMED as a practical reading, not as a court ruling — shipping rendered notes.** None of these EULAs uses the sentence “you may not put rendered single notes in an ear-training app.” The operative clauses do cover that product: standalone distribution of individual samples, a sample-based product, sounds prepared for playback in software, and recordings presented so they can be played on demand. Rendering does not take the audio outside those clauses. A written license is the safe path. A lawyer should still read the current EULA before any paid release. Phrases and play-along tracks sit closer to the permitted “music production” use, as the report says.

**CONFIRMED — no public SWAM SDK.** The partnerships page lists GeoShred in-app purchases of SWAM engines, plus hardware and education partners. It does not publish an SDK, OEM price, or self-serve embedding license. The SWAM engine URL now resolves to a products page with no SDK offer.  
Sources: https://audiomodeling.com/partnerships/ and https://audiomodeling.com/swam-engine/

**CONFIRMED — SWAM prices and the App Store review.** ILIO lists SWAM Saxophones at $249, soprano/alto/tenor/baritone, with the V3 controls the report names, including breathy ppp and alternate fingering. The US App Store lists SWAM Soprano Sax at $29.99. The visible review says the soprano “still sound[s] like a toy.”  
Sources: https://www.ilio.com/swam-saxophones and https://apps.apple.com/app/id1458110649

**CONFIRMED — SOS and KVR quotes.** Sound On Sound, August 2019, calls the soprano “Excellent and utterly convincing.” The KVR thread includes “thin” alto and baritone, “metallic,” tenor “perfect,” and the mouthpiece point.  
Sources: https://www.soundonsound.com/reviews/audio-modeling-swam-solo-instruments and https://www.kvraudio.com/forum/viewtopic.php?p=8777191

### Other free sets named in the report

**CONFIRMED — NSynth.** 305,979 notes, 16 kHz, CC BY 4.0. https://magenta.tensorflow.org/datasets/nsynth

**CONFIRMED — Weresax and Bear Sax.** sfzinstruments lists Weresax as alto, CC0-1.0, and Bear Sax as baritone, CC0-1.0. No soprano. https://sfzinstruments.github.io/woodwinds

**CONFIRMED — MuseScore_General / FluidR3 MIT.** The Debian copyright file states MIT, with some public-domain and CC0 parts. https://people.debian.org/~tg/sf/MuseScore_General_Full.copyright

**CONFIRMED, with a caveat — EarMaster quote.** The user wrote that the tenor setting “sounds nothing like a saxophone.” The moderator replied that the tenor sax “does sound good in EarMaster.” The report quotes only the complaint.  
Source: https://earmaster.com/forum/viewtopic.php?p=11359

### Neural and AI licenses

**CONFIRMED — Stable Audio Open 1.0.** Model card: Stability AI Community License; commercial use via https://stability.ai/license. The license page says commercial use is free under $1M annual revenue, and that as between the user and Stability, the user owns outputs, subject to the license and acceptable-use policy. The card also says the model is better at sound effects than music. The report’s summary table cell “Mixed / NC” is too coarse for SAO: SAO is not a non-commercial license. MusicGen weights are.  
Sources: https://huggingface.co/stabilityai/stable-audio-open-1.0 and https://stability.ai/license

**CONFIRMED — SAO key/scale figure, wrong task.** The fine-tune card reports key-and-scale accuracy 0.21 for base SAO and 0.26 for the fine-tune. That is song-key accuracy, not single-note pitch accuracy. The conclusion that text-to-audio cannot be trusted for a reference note still holds.  
Source: https://huggingface.co/santifiorino/SAO-Instrumental-Finetune

**CONFIRMED — MusicGen.** Model card: code MIT, weights CC-BY-NC 4.0. The paper conditions melody on a chromagram and takes the dominant chroma bin, which is octave-folded. “Ignores octave” is a fair description of chroma.  
Sources: https://facebookresearch.github.io/audiocraft/model_cards/MUSICGEN_MODEL_CARD.html and https://arxiv.org/pdf/2306.05284

**CONFIRMED — RAVE soprano model.** Hugging Face lists `sax_soprano_franziskaschroeder_b2048_r48000_z20.ts`, license cc-by-nc-4.0. The page describes encoder-decoder models, not a pitch input.  
Source: https://huggingface.co/Intelligent-Instruments-Lab/rave-models

**WRONG — ACE “one generic sax.”** The current AI Instruments page names the saxophone source as Alto Saxophone, Carlo Alfonso. It is not labeled soprano. The page says the instruments are “fully licensed and 100% royalty-free for your projects.”  
Source: https://acestudio.ai/ai-instruments/

**CONFIRMED — ACE output terms, still not an app-sample grant.** The English license page says ACE does not claim copyright in outputs, and outputs may be used in commercial or non-commercial projects unless a specific instrument says otherwise. Pre-made instruments are royalty-free. That language covers musical projects. It does not explicitly allow shipping isolated rendered notes as app assets. Asking ACE remains the right step.  
Source: https://docs.acestudio.ai/appendix/license-and-copyright

**CONFIRMED — MusicTech quote.** The July 2026 review says “The virtual instruments, however, are less impressive,” and rates virtual-instrument quality as a minus.  
Source: https://musictech.com/reviews/digital-audio-workstations/ace-studio-2-review/

**WRONG or outdated — “training-data license unclear” for MIDI-DDSP.** The MIDI-DDSP README says the sax model was trained on URMP. The URMP Zenodo record is CC0 1.0. Magenta’s repository license is Apache-2.0. A separate weights license is still not published, but the dataset itself is not unlicensed.  
Sources: https://github.com/magenta/midi-ddsp and https://zenodo.org/records/5034983

## 2. Technical claims

**CONFIRMED — transposition.** Bb soprano and Bb tenor sound a major second below written pitch: written B4 = concert A4 = 440 Hz on soprano, and concert A3 = 220 Hz on tenor. Eb alto sounds a major sixth below written pitch: written B4 = concert D4 ≈ 293.66 Hz. Offsets from concert to written are +2, +9, and +14 semitones. Iowa’s A4 file measuring 439.67 Hz confirms that set is labeled in concert pitch. Stonekick’s guide matches the display convention: with Bb transposition, a displayed C plays or tunes to Bb.  
Source: https://stonekick.com/tuner_guide_transposition.html

**CONFIRMED — DDSP / MIDI-DDSP archive status and sax model.** GitHub shows both repositories archived. Banner text: midi-ddsp archived 1 Feb 2024; ddsp-vst archived 9 Oct 2024. MIDI-DDSP lists saxophone among 13 URMP instruments, Apache-2.0, six controls `volume`, `vol_fluc`, `vibrato`, `brightness`, `attack`, `vol_peak_pos`. Install notes say Python 3.8 and that it cannot be installed on an M1 Mac. The README says it was developed with TensorFlow 2.7.0 and that “newer tensorflow version should also work,” so “needs TF 2.7” is slightly stronger than the README. Magenta’s DDSP-VST page says a model can be trained “with as little as a couple minutes of audio.”  
Sources: https://github.com/magenta/midi-ddsp , https://github.com/magenta/ddsp-vst , https://magenta.tensorflow.org/ddsp-vst

**CONFIRMED — onset paper, narrower than the report’s citation implies.** arXiv 2310.04811 says Tone Transfer architectures have shortcomings in transient and dynamic rendering, and that note beginnings and endings matter for articulation. The abstract does not use the report’s exact sentence “struggle with note beginnings and endings,” but that is a fair paraphrase of the paper’s motivation.  
Source: https://arxiv.org/html/2310.04811v1

**CONFIRMED — STK Saxofony.** The class page calls it a “faux conical bore” / “blowed string” model and says use “may be subject to patents held by Stanford University, Yamaha, and others.” The usage page says Saxofony “sometimes sounds like a saxophone,” while Clarinet and Flute are “pretty good.”  
Sources: https://ccrma.stanford.edu/software/stk/classstk_1_1Saxofony.html and https://ccrma.stanford.edu/software/stk/usage.html

**CONFIRMED — Faust has no sax model.** physmodels documents `reedTable` as usable for “saxophone, clarinet, etc.” and provides clarinet, brass, and flute models. No saxophone model.  
Source: https://faustlibraries.grame.fr/libs/physmodels

**WRONG — pitchy license.** pitchy uses the McLeod method and returns pitch plus clarity. The README says it aims to be “fast and accurate enough … for tuners.” The license is Zero Clause BSD, not MIT.  
Sources: https://github.com/ianprime0509/pitchy and the LICENSE file in that repository.

**CONFIRMED — pitchfinder and octave errors.** pitchfinder includes YIN and McLeod. Wikipedia’s pitch-detection page says autocorrelation methods have “false detection problems (often ‘octave errors’).”  
Sources: https://github.com/peterkhayes/pitchfinder and https://en.wikipedia.org/wiki/Pitch_detection_algorithm

**CONFIRMED — CREPE size and SwiftF0 speed.** The SwiftF0 paper says CREPE has about 22 million parameters and that SwiftF0 runs about 42× faster than CREPE on CPU. The same paper’s CPU table shows classical methods such as Praat much faster still. For a known target note, a time-domain detector remains a reasonable solo-dev choice.  
Source: https://arxiv.org/html/2508.18440v1

**UNVERIFIABLE — clarity 0.9, 2048-sample window, ±5 cents.** These are reasonable engineering choices. No sax-specific benchmark in the cited sources sets those numbers. Iowa’s own A4 and B4 landed within about 2 cents in this check; Philharmonia A4 did not. Keep the pitch check. Do not treat ±5 cents as a published standard.

**WRONG or outdated — iOS Safari mic bugs, as stated.**  
- WebKit 192932 is real: Safari filtered high frequencies even with `echoCancellation` false. It was resolved on 17 July 2023. A WebKit engineer wrote that VPIO is no longer used when echo cancellation is false, and asked for a reopen if it still failed. The report presents it as a current open bug. https://bugs.webkit.org/show_bug.cgi?id=192932  
- WebKit 326286 is real, but the report’s phrase “iOS mic input crackles” is wrong. The bug is crackling **playback** while a mic is open with echo cancellation on, on iOS 27.0/27.0.1. A later comment says the crackle was gone on iOS 27.2. Turning echo cancellation off is still the right test, and a real iPhone is still required. https://bugs.webkit.org/show_bug.cgi?id=326286

**CONFIRMED — size estimate, as an estimate.** 32 × 3 × 2 = 192. Three seconds of 96 kbps audio is 36 kB, and 192 × 36 kB is about 6.9 MB. One dynamic without vibrato is about 1.2 MB. Iowa’s downloaded ff notes are about 3.1–3.7 s, so 3 s is fair. MTG Freesound notes checked here are about 4–4.6 s, so an MTG set would be larger than the estimate. The 192-file figure assumed three dynamics the report thought Iowa did not have. Iowa does have three dynamics, so 192 is realistic for soprano once the chromatic files are sliced. The missing Db6 means a full chromatic set is 33 notes, not 32, if E6 is included.

**CONFIRMED — Tone.js and smplr quotes.** Tone.js Sampler: “By automatically repitching the samples, it is possible to play pitches which were not explicitly included.” smplr README: `loadLoopData` “is still experimental and can produces clicks on lot of instruments.”  
Sources: https://tonejs.github.io/docs/15.0.4/classes/Sampler.html and https://github.com/danigb/smplr

**WRONG — “You are a soprano player.”** The app brief starts with soprano. This project’s own README says the player mainly practices tenor, and also plays alto. The listening test should include the horns the player actually uses.  
Source: `/home/ndjordjevic/Projects/sax-learning/README.md`

## 3. Gaps and missed options

**MISSING — VSCO 2 CE.** GitHub `Woodwinds` contains bassoon, clarinet, flute, oboe, and piccolo. No saxophone. License on the Versilian page is CC0. Not a sax source.  
Sources: https://github.com/sgossner/VSCO-2-CE and https://versilian-studios.com/vsco-community/

**MISSING — Sonatina Symphonic Orchestra.** The current README instrument list has no saxophone. License is CC Sampling Plus 1.0.  
Source: https://github.com/peastman/sso

**MISSING — Virtual Playing Orchestra.** Standard Orchestra woodwinds are piccolo, flute, alto flute, oboe, English horn, clarinet, bass clarinet, bassoon, and contrabassoon. No saxophone.  
Source: https://virtualplaying.com/standard-orchestra-documentation/

**MISSING — Versilian VCSL, the important tenor find.** VCSL is CC0 and the Versilian page says it may be used to make commercial software. It includes Tenor Saxophone (non-vibrato, vibrato, staccato) and Saxello, not a straight soprano and not an alto. The tenor non-vibrato folder is whole-tone sampled (C, D, E, F#, G#, A#), with two velocity layers in the filenames checked. That is usable if a one-semitone stretch is acceptable. It is a legally cleaner tenor source than MTG, and it should be in the listening test.  
Sources: https://versilian-studios.com/vcsl/ and https://github.com/sgossner/VCSL

**MISSING — Pianobook.** Packs may be used in compositions. The FAQ forbids selling or redistributing libraries you do not own. The EULA forbids distributing the sounds for use in a sampler or sample-playback device. Not usable as shipped app notes.  
Sources: https://www.pianobook.co.uk/faq/are-pianobook-sample-packs-royalty-free-or-free-for-commercial-use/ and https://www.pianobook.co.uk/terms-conditions/

**MISSING — RWC.** The instrument list includes soprano, alto, tenor, and baritone sax, with several playing styles and, in the 2026 re-release description, forte, mezzo, and piano. The original terms limit use to research and forbid redistribution without written permission. The February 2026 Zenodo re-release is CC BY-NC 4.0. Not usable in a commercial app.  
Sources: https://staff.aist.go.jp/m.goto/RWC-MDB/rwc-mdb-i-all.html and https://zenodo.org/records/17170844

**MISSING — McGill MUMS.** Volume 3 includes soprano, alto, tenor, baritone, and bass sax. It was a commercial CD set. No current public license allowing app redistribution was found. Not a source to ship.  
Sources: https://www.muzines.co.uk/articles/mcgill-university-master-samples/7368 and https://search.worldcat.org/title/MUMS-:-McGill-University-master-samples/oclc/17946083

**MISSING — commercial libraries whose public terms allow app use.** No saxophone library was found whose public EULA allows shipping isolated notes. Some non-sax libraries, such as Embertone, allow embedding in an app only when end users cannot extract the samples, and otherwise require a separate redistribution license. That still does not fit an app whose product is the isolated note. VG soprano, alto, and tenor on sfzinstruments are marked Commercial; their EULAs were not retrieved.  
Source for the Embertone contrast: https://embertone.com/eula/

**MISSING — newer neural models.** Magenta RealTime 2 (4 June 2026) is an open-weights live model with MIDI control, about 2.4B or 230M parameters, aimed at Apple Silicon. It is a different product from a stable, in-tune, solo-sax reference note. No 2025–2026 open model was verified here that beats a real soprano recording for this job.  
Source: https://magenta.withgoogle.com/magenta-realtime-2

**MISSING — recording-session cost and what to record.** The report says only “a session fee.”  
- AFM Sound Recording Labor Agreement, rates published through 31 July 2026: sidemusician basic session $488.29 for 3 hours; a single musician performing alone is paid double, $976.58; pension 14.09%; health and welfare $30 for the first service. A basic session allows only 15 minutes of recorded music. Hundreds of isolated notes do not fit that cap cleanly. No successor scale was found for dates after 31 July 2026; confirm with the local before booking. https://www.afm.org/wp-content/uploads/2026/05/SRLA-Musician-Packet-rates-through-7.2026.pdf  
- A private educational session is often a negotiated buyout rather than a union master session. The contract has to assign the recordings, or work-for-hire them, including app redistribution. Studio and engineer time are extra. A realistic first session is one player, one horn, chromatic range, pp/mf/ff, straight and vibrato, a few seconds each, plus a short list of attacks. Dark/bright and classical/jazz need a second mouthpiece or a second pass, not a plugin preset. Record tenor as well if that is the horn the player uses.

## 4. Verdict on the recommendation

The architecture is sound for a solo developer: ship real notes, one file per semitone, check tuning, play them with a small web sampler, and judge the answer with a time-domain pitch detector that already knows the target. Do not synthesize the reference tone at runtime, and do not ship notes rendered from NI, VSL, Spitfire, SWAM, Pianobook, Philharmonia, or RWC.

The recommended sources need to be corrected before anyone builds on them.

1. Start the soprano and alto prototype from the Iowa **pre-2012** files: pp, mf, and ff, vibrato and non-vibrato. Slice the chromatic scales. Use the 2012 one-note ff files only as a convenience, and fill the missing Db6. Email Lawrence Fritts, because “without restrictions” is a permission sentence, not a formal license. The page does name application developers as users, which supports the intended use.
2. For tenor, put **VCSL tenor (CC0)** and **MTG tenor (CC BY 3.0)** in the same listening test. Retune MTG if the 442 Hz tag is real in the audio. Credit MTG.
3. Do the listening test before writing the app. Anechoic 1997 Iowa notes and 2016 MTG notes may still fail a player’s ear. If they fail, one commissioned session is the next step, ahead of a SWAM license negotiation.
4. Keep pitchy, but record its license as 0BSD. Test microphone capture on a current iPhone. The two WebKit bugs cited in the report are not a reliable description of current Safari.
5. Leave SWAM, commercial libraries, DDSP, ACE, and text-to-audio out of the MVP. Magenta RealTime 2 does not change that.

I would not change the core recommendation. I would change the Iowa facts it rests on, add VCSL for tenor, and treat the first evening of listening as a gate, not as a footnote.
