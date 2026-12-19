# Existing app tone sources for sax and wind ear-training apps

Research date: 2026-12-19. Scope: where TonalEnergy, tonestro, Yousician, SmartMusic (now MakeMusic Cloud / Classroom), iReal Pro, Saxplained, EarMaster, Tomplay, Saxotools, Functional Ear Trainer, and Tenuto get the tones they play. Primary pages were fetched where possible. Nothing was downloaded, bought, signed up for, or requested from anyone. If a company does not name a library, session, engine, or licensor, the finding is "not documented."

Status marks used below:
- **NEW**: not in the earlier prior-art notes.
- **ALREADY COVERED**: already in `research_notes/Realistic sax notes for tutor app/app_playback_prior_art.md`.
- **NOT USABLE**: the sounds, or a description of them, cannot be shipped in a new app.

## Does any of these companies name a sample library, a recording session, a synth engine, or a licensor?

### Takeaway
Only two products name the actual instrument source. musictheory.net (Tenuto and the web exercises) says its saxophone audio was generated with Samplemodeling's "The Saxophones," used with permission, and forbids redistributing those files. MakeMusic says SmartMusic / MakeMusic Cloud plays MIDI accompaniments and "My Part" with the Garritan library. Everyone else either stays silent, says only "multi-sampled" or "sampled," or describes recorded backing tracks rather than a playable sax note. None of the named commercial sources can be copied into a new app.

### Cited Findings

**Tenuto / musictheory.net — names Samplemodeling "The Saxophones"**
- The FAQ answers "Which software instruments did you use?" with: "For woodwind and brass audio examples, we used products from Samplemodeling:" and lists "The Saxophones" among Double Reeds, Flutes, French Horn & Tuba, The Soprano & Bass Clarinets, The Trombone, and The Trumpet. It adds: "While Samplemodeling and Embertone instruments cover the full range of musical expression, we opted to use a single dynamic along with a very gentle vibrato." "Proprietary samples were used for the remaining ear training instruments." — [musictheory.net FAQ](https://www.musictheory.net/faq) — **NEW**
- The legal page says: "Our exercises use audio files generated with commercial products available from Samplemodeling and Embertone, used with permission." The Audio Files Policy lists "The Saxophones by Samplemodeling" and states: "You may not redistribute these audio files, nor any instrument samples used by our site or apps, in whole or in part." — [musictheory.net Legal](https://www.musictheory.net/legal) — **NEW**; the audio files themselves are **NOT USABLE**
- The Tenuto App Store version history for 2.1.1 (10/03/2015) says: "A new audio engine with remastered piano sounds. Added bowed strings, brass, saxophone, and tuned percussion instrument sounds to the ear trainers." The listing does not name Samplemodeling. — [Tenuto App Store](https://apps.apple.com/us/app/tenuto/id459313476) — **NEW**
- Samplemodeling's sound license (EULA dated January 2014, still the file linked from the company site) says samples "can be used for commercial or non-commercial music and audio productions" and that "The usage of this product (in particular samples, instruments and presets) for the creation of a sound library or as a sound library for any kind of synthesizer, virtual instrument, sample library, sample-based product or other musical instrument is strictly prohibited. Individual samples, sound sets or audio loops may not be distributed (commercially or otherwise) standalone." — [Samplemodeling EULA](https://www.samplemodeling.com/wp-content/uploads/2023/10/EULA-Samplemodeling.pdf) — **NEW**; **NOT USABLE** as a tone source for a new app without a separate written license
- A 2008 trade note says Stefano Lucato and Dr. Giorgio Tommasini created Samplemodeling's Tenor Saxophone. That credits the library's makers, not musictheory.net. — [MacMusic](http://www.macmusic.org/news/view.php/lang/en/id/7103/) — **NEW**, secondary trade press

**SmartMusic / MakeMusic Cloud — names Garritan**
- In a 17 July 2020 official forum reply, Greg Dell'Era, then VP of Product Development at MakeMusic, wrote that the web SmartMusic catalog has two buckets. The larger bucket plays publisher MP3s. For the MIDI bucket: "we are now relying on the whole Garritan library to playback MIDI accompaniments and My Part. Those are high quality, real instrument samples." He also said Classic "was relying on a nice MIDI SoundFont." — [MakeMusic Cloud forum, official comment](https://help.makemusic.com/hc/en-us/community/posts/360038174514-The-new-smartmusic-is-a-joke-compared-to-the-old-one-Please-discuss) — **NEW**
- Current Compose help (17 June 2025) documents "Garritan sampler quality: These options specify how the Garritan sound library will be used. You can specify how many samples are loaded per octave, and if all velocity layers will be used." It also says mixer settings "will affect playback in the Practice app." — [Compose: Playback Menu](https://help.makemusic.com/hc/en-us/articles/32779036523543-Compose-Playback-Menu) — **NEW**
- A 2017 MakeMusic staff reply about SmartMusic Classic said: "SmartMusic SoftSynth is the sound library used by both Finale and SmartMusic. If you set your score to use Garritan sounds, not included in SmartMusic, that is the root cause of the problem." That describes Classic, before the 2020 web rebuild. — [Finale/Garritan Help Center](https://makemusic.zendesk.com/hc/en-us/community/posts/115000677587-Exporting-to-smartmusic) — **NEW**, historical
- Finale 2014 help told authors exporting to SmartMusic to choose sounds from "MakeMusic GM : Bank 0" when using SmartMusic SoftSynth. — [Finale 2014 Mac tutorial](https://usermanuals.finalemusic.com/Finale2014Mac/Content/Finale/Tut11SmartMusic1.htm) — **NEW**, historical
- Garritan itself is a commercial sample library. The current practice-app help says a selected note can be heard ("Select a single note and choose to hear the selected note") and that "My part" has its own volume slider, but that help page does not name Garritan. — [Playing and Practicing Music](https://help.makemusic.com/hc/en-us/articles/360026213774-Playing-and-Practicing-Music) — **NEW**
- Garritan sounds are **NOT USABLE** for a new app: they are MakeMusic/Garritan commercial samples, not a redistributable set. No public redistribution grant was found.

**TonalEnergy — multi-sampled, library not named; developer describes the design goal**
- Google Play, updated 16 December 2026, still says: "The high quality multi-sampled instrument sounds for symphonic instruments are unique among all other tuning applications." The instrument list includes "Soprano, Alto, Tenor, and Baritone Saxophone." The listing does not name a sample library or a recording session. — [Google Play](https://play.google.com/store/apps/details?hl=en&id=com.sonosaurus.tonalenergytuner) — **ALREADY COVERED** for the multi-sampled claim; the December 2026 listing check is new confirmation that the claim is unchanged
- The company site says: "Ever wish you had a high quality, in-tune sound for reference and comparison purposes? The Tone Generator ... provides you with a library of sounds including symphonic winds, guitar, organ, orchestral strings and saw/square/sine wave sounds." No source library is named. — [tonalenergy.com](https://www.tonalenergy.com/) — **NEW** as a fetched quote; the feature itself was already known
- The Android user guide describes the Tone Generator and transposition (alto sax selects Eb) and does not name a sample source. — [TE Android user guide](https://www.tonalenergy.com/tet-user-guide-android) — **ALREADY COVERED**
- In October 2014, the developer account "sonosaurus" wrote on the Loopy Pro forum: "I finally decided to make the TET symphonic wind instrument suite freely downloadable inside ThumbJam! ... Since they were designed to be a consistent tonal reference, you need to supply your own human expression during sustain in the form of shake or finger vibrato and volume swell." — [Loopy Pro forum](https://forum.loopypro.com/discussion/6022/tonalenergy-tuner-symphonic-wind-instruments-now-in-thumbjam) — **NEW**. This is a developer statement about design intent. It does not name who played the saxes or which library the files came from.
- The same developer, Jesse Chappell, writing as Sonosaurus in 2009 about ThumbJam (a sibling app, not TonalEnergy), said ThumbJam's instruments were "multi-sampled exclusively for this app" and credited specific players for strings: "Zoe Keating recorded the cello samples, Steve Bingham recorded the violin, and Todd Matthews recorded the double bass." No saxophonist is named. — [Loopers Delight archive](https://loopers-delight.com/LDarchive/200912/msg00432.html) — **NEW**, and it is about ThumbJam, not a statement that TonalEnergy uses those same files
- A 2014 user post listed TonalEnergy's tone-generator instruments, including Alto, Baritone, Soprano, and Tenor Sax, stored as .wav plus .flot / .flotpatch files inside the app bundle. The same user wrote that ThumbJam's built-in Flute, Oboe, Tenor Sax, and Trumpet were "vastly superior to their TonalEnergy counterparts." That is a user opinion, not a vendor statement. — [Loopy Pro forum](https://forum.loopypro.com/discussion/4566/hack-import-tonalenergy-instruments-22-into-thumbjam) — **NEW**; secondary; **NOT USABLE** (extracting those files would be copying someone else's app assets)
- TonalEnergy's samples are **NOT USABLE** for a new app. No license to redistribute them was found.

**iReal Pro — developer says the synth uses an SF2 he built; no sax voice**
- On the official iReal Pro forum, 4 December 2020, user "massimobio" wrote: "The midi synth in the app uses sf2 soundfonts and the one currently in the app is one I have build sample by sample myself." He was looking for commercial jazz-drum soundfonts and later wrote that he was "building a new soundfont from scratch." — [iReal Pro Forums](https://forums.irealpro.com/threads/better-sounds-for-ireal.12220/page-2) — **NEW**
- The About page identifies the maker as Massimo Biolcati, "a jazz bassist based in New York City," leading Technimo. — [iReal Pro About](https://www.irealpro.com/about/) — **NEW**. The forum handle "massimobio" matches that name; the forum post itself does not print the full name.
- A staff administrator wrote in January 2020: "The iRealSounds.sf2 file belongs to us but we allow users to use it for their personal use. It is NOT to be resold." — [iReal Pro Forums](https://forums.irealpro.com/threads/garageband-and-ireal-b.2076/page-2) — **NEW**; **NOT USABLE**
- Official help, updated in 2026, says the Mixer lets you change each backing-track instrument's sound, with examples limited to guitar, piano, acoustic bass, and fretless. No saxophone sound is named. — [Customize your backing tracks](https://www.irealpro.com/learn/customize-your-backing-tracks/); [Mixer help](https://technimo.helpshift.com/hc/en/3-ireal-pro/faq/194-mixer---change-playback-instrument/) — **NEW**
- Official help: "iReal Pro does not include melodies or lyrics." — [Melody and lyrics](https://technimo.helpshift.com/hc/en/3-ireal-pro/faq/128-melody-and-lyrics/) — **NEW**

**EarMaster — sampled instruments claimed; library not named**
- The current mobile product page lists, among reasons to use EarMaster, "sounds from sampled instruments." It does not name a library. — [EarMaster for mobile](https://www.earmaster.com/products/ear-training-sight-singing/earmaster-for-mobile.html) — **NEW**
- EarMaster 6 user guide (2012): the MIDI Devices tab is used to "manage SoundFonts," and the MIDI Instruments tab is used to "Define the instrument sounds used throughout the program." The guide does not name the bundled SoundFont. — [EarMaster 6 User Guide](https://www.earmaster.com/download/earmaster6_userguide_en.pdf) — **NEW**
- EarMaster 7 quickstart says Preferences cover "vocal range, instrument sounds, notation style, sound devices." No library is named. — [EarMaster 7 Quickstart](https://www.earmaster.com/download/em7_gettingstarted_en.pdf) — **NEW**
- App Store release notes for 7.10.2 (October 2026) include "Fine-tuning of several instrument sounds" and new clap sounds "using multiple samples." No sax library is named. — [EarMaster App Store](https://apps.apple.com/us/app/earmaster-music-theory/id1105030163) — **NEW**
- Wikipedia says: "The sounds played by the software are produced by a SoundFont playback engine and cover the complete set of General Midi (GM) sound presets." That sentence has no citation on the Wikipedia page. Treat it as secondary and unverified against a current official manual. — [Wikipedia: EarMaster](https://en.wikipedia.org/wiki/EarMaster) — **NEW**, secondary
- EarMaster hosts a General MIDI instrument list that includes "65 - Soprano Sax, 66 - Alto Sax, 67 - Tenor Sax, 68 - Baritone Sax." The page is a GM catalog, not a statement that EarMaster's current engine is only GM. — [EarMaster GM list](https://www.earmaster.com/wiki/music-technology/list-of-general-midi-instruments.html) — **NEW**

**Tomplay — recorded backing tracks, not a named sax sample library**
- The saxophone catalog page says: "It's the end of poor quality MIDI sound! All our saxophone sheet music contains backing tracks recorded by us using professional musicians." — [Tomplay saxophone sheet music](https://tomplay.com/instrument/saxophone-sheet-music) — **NEW**
- The online sax tuner page repeats: "All our scores contain accompaniment backing tracks, expertly recorded by professional musicians." The tuner itself is described as listening through the microphone. The page does not say the tuner plays a sax reference tone. — [Tomplay sax tuner](https://tomplay.com/tools/tuner/saxophone) — **NEW**
- App Store notes for Tomplay 7.3 say the in-app tuner can "tune by ear using a keyboard with piano sounds." That names piano, not saxophone, and does not name a piano library. — [Tomplay App Store](https://apps.apple.com/us/app/tomplay-sheet-music/id1054809074) — **NEW**
- A 2020 CafeSaxophone user wrote that Tomplay's play-along "does not sound like a real saxophone play more like an electronic instrument," while calling the backing tracks good. That is secondary user opinion. — [CafeSaxophone](https://cafesaxophone.com/threads/tomplay-online-play-along.28991/) — **NEW**, secondary
- Tomplay's recorded tracks are **NOT USABLE** for a new app.

**tonestro, Yousician, Saxotools, Saxplained, Functional Ear Trainer — source not documented**
- tonestro's current US App Store listing for "Learn Saxophone" describes live mic feedback, a tuner, and "specially composed background music with play alongs." It does not mention ear-training pitch playback and does not name a sound source. — [tonestro App Store](https://apps.apple.com/us/app/learn-saxophone-tonestro/id1447013289) — **NEW** check of the current listing. The earlier note that the listing mentioned "pitch playback for ear training" was **not** found on the page fetched on 2026-12-19. A July 2026 Preply article uses the phrase "Pitch playback for ear training" under Tonal Energy, not under tonestro. — [Preply](https://preply.com/en/blog/best-saxophone-learning-apps/) — **NEW** correction
- tonestro help: "tonestro listens through the microphone of your phone or tablet while you play your own instrument." It does not describe playing a reference sax tone. — [tonestro Help](https://www.tonestro.com/help/how-does-tonestro-hear-me-play/) — **NEW**
- Yousician's homepage says: "Go acoustic or electric. Learn with an acoustic or electric guitar, bass, ukulele or piano." Saxophone is not listed. — [yousician.com](https://yousician.com/) — **NEW**
- Yousician support: "You can switch between guitar, piano, ukulele, bass and singing curricula." — [Yousician Support](https://support.yousician.com/hc/en-us/articles/204399231-How-to-change-between-instruments) — **NEW**
- SaxoTools' site says the app plays back scores ("During playback, the current note's name lights up") and has ear-training exercises. It does not say what sound is played. — [saxotools.com](https://www.saxotools.com/) — **NEW** beyond the earlier listing-only note
- Saxplained's site timed out on fetch. Search results describe saxplained.com as tutorials, sheet music, and merch, plus a YouTube channel. No app listing and no sound-source statement were found. — [saxplained.com](https://saxplained.com/); [Saxplained YouTube](https://www.youtube.com/@Saxplained) — **NEW**, incomplete because the site did not load
- Functional Ear Trainer's mobile app (Kaizen9 / Serhii Korchan) lists "Sound Plugins" in version history. The iOS listing does not name the sample source. — [Functional Ear Trainer App Store](https://apps.apple.com/us/app/functional-ear-trainer/id1088761926) — **NEW**
- The plugin site plugins.kaizen9.com returned only a welcome line and a contact address, with no instrument list and no credits. — [plugins.kaizen9.com](https://plugins.kaizen9.com/) — **NEW**

### Inferences
- The only sax-specific named source in this set is Samplemodeling, and musictheory.net used it by rendering audio files under a permission, then locking those files down. That is a model of licensing, not a library a new app can reuse.
- MakeMusic's Garritan statement is about score playback (accompaniment and the student's written part), which can include a sax part. It is not a statement that SmartMusic is a sax ear-training tone generator.
- TonalEnergy is the clearest "play a sax reference note" product, and the developer has said those wind sounds were built as a steady tonal reference. The recording credit is still missing.
- iReal Pro's developer statement is about the backing-band soundfont. It does not claim a sax tone, and official help says the app does not play melodies.

### Gaps
- No TonalEnergy, ThumbJam, EarMaster, tonestro, Saxotools, Tomplay, or Functional Ear Trainer page named the sax sample library or the player.
- The Tenuto App Store listing does not repeat the Samplemodeling credit. The credit is on the musictheory.net FAQ and legal pages, which describe "our site or apps." Whether every Tenuto build still uses those same rendered files was not verified inside the app.
- Whether current MakeMusic Classroom practice playback still uses the same Garritan set named in 2020 and in the 2025 Compose help was not confirmed on a practice-app page that names Garritan.
- Saxplained.com did not respond, so its pages were not read directly.
- Current EarMaster 7/mobile manuals were not found as public PDFs that name the soundfont. The EM6 guide is from 2012.

## Do support docs or "about" screens credit sound designers?

### Takeaway
musictheory.net is the only product in this set whose public FAQ and legal pages credit the instrument makers by name, including Samplemodeling for saxophones. TonalEnergy's developer credited string players for ThumbJam, not for the TonalEnergy sax set. EarMaster, tonestro, Tomplay, iReal Pro, Saxotools, and Functional Ear Trainer support pages checked here do not credit a sax sound designer.

### Cited Findings
- musictheory.net FAQ and Legal pages credit MDA Piano (Paul Kellett), Maestro Concert Grand (Mats Helgesson), Salamander Grand Piano (Alexander Holm), Samplemodeling, and Embertone, as quoted above. — [FAQ](https://www.musictheory.net/faq); [Legal](https://www.musictheory.net/legal) — **NEW**
- Jesse Chappell credited Zoe Keating, Steve Bingham, and Todd Matthews for ThumbJam strings, and did not credit a sax player in that 2009 note. — [Loopers Delight](https://loopers-delight.com/LDarchive/200912/msg00432.html) — **NEW**
- tonestro's About page names four founders and says "Two music teachers in our team make all courses and songs in-house." It does not credit a sound designer or a sample library. — [tonestro About](https://www.tonestro.com/about/) — **NEW**
- iReal Pro's About page names Massimo Biolcati and Nikolett Pankovits. It does not credit a sample designer. The soundfont claim is on the forum, quoted above. — [iReal Pro About](https://www.irealpro.com/about/) — **NEW**
- EarMaster's mobile page says "sounds from sampled instruments" and "free email support from qualified in-house staff." No sound designer is named. — [EarMaster mobile](https://www.earmaster.com/products/ear-training-sight-singing/earmaster-for-mobile.html) — **NEW**
- SaxoTools credits "Paul" for video lessons. Playback sound is not credited. — [saxotools.com](https://www.saxotools.com/) — **NEW**
- Tomplay credits "professional musicians" for backing tracks, without names. — [Tomplay saxophone catalog](https://tomplay.com/instrument/saxophone-sheet-music) — **NEW**

### Inferences
- Credits, when they exist, sit on legal/FAQ pages rather than on App Store "about" text. Tenuto's store listing mentions that saxophone sounds were added and does not name the library.
- A missing credit is not evidence that the sound is synthesized. It only means the source is not documented.

### Gaps
- In-app About or Credits screens were not opened, because the apps were not installed. A credit that exists only inside an app would have been missed.
- ThumbJam's current site blurb says instruments were "multi-sampled exclusively for this app" and does not list player credits on the homepage fetch via search. The 2009 mailing-list note remains the player-credit source found.

## Are there interviews (podcasts, MusicRadar, Sound On Sound, company blogs) about how the tones were made?

### Takeaway
No interview found in this pass describes how any of these apps recorded or synthesized a saxophone reference tone. Interviews and company posts that do exist talk about pitch detection, play-along recordings, or product history. The closest developer statements are forum posts, not interviews: Sonosaurus on the TonalEnergy wind suite, Massimo Biolcati's forum account on iReal Pro's soundfont, and MakeMusic's Greg Dell'Era on Garritan.

### Cited Findings
- tonestro founder interviews found in search describe microphone listening and pitch/rhythm feedback. A 2022 profile quotes Christoph Huber: the software "hört über das Smartphone-Mikrophon beim Proben mit und berechnet in Echtzeit, ob die Töne richtig oder falsch gespielt wurden." It does not describe how example tones or backing tracks were made. — [DIE MACHER](https://diemacher.at/der-antrieb-zu-helfen-hat-sich-tief-eingepraegt-2/) — **NEW**. This page was seen in search results and was not fully fetched; the quote is from the search excerpt.
- A 2018 brutkasten interview says the phone microphone records each played note and the app scores pitch and rhythm. It does not name a playback sample source. — [brutkasten](https://brutkasten.com/artikel/tonestro-investment) — **NEW**, search excerpt
- An October 2025 podcast listing for Christoph Huber describes a signal-processing algorithm for pitch and timing. The episode audio was not transcribed here. — [Apple Podcasts listing](https://podcasts.apple.com/at/podcast/christoph-huber-tonestro-so-knackten-sie-mit-echtzeit/id1513415839?i=1000733612416) — **NEW**, listing only
- Sonosaurus's 2014 forum post, quoted above, is the only developer statement found about how the TonalEnergy wind sounds were meant to be used. — [Loopy Pro](https://forum.loopypro.com/discussion/6022/tonalenergy-tuner-symphonic-wind-instruments-now-in-thumbjam) — **NEW**
- Greg Dell'Era's 2020 forum comment is the MakeMusic statement about Garritan. — [MakeMusic forum](https://help.makemusic.com/hc/en-us/community/posts/360038174514-The-new-smartmusic-is-a-joke-compared-to-the-old-one-Please-discuss) — **NEW**
- No MusicRadar or Sound On Sound interview about these apps' sax tones was found in the searches run.

### Inferences
- Public storytelling around these products is about listening to the student, not about building the reference tone. That matches why earlier listing-only research found no sources.

### Gaps
- Podcast audio was not transcribed. A spoken credit could exist in the tonestro episode and would have been missed.
- No interview with Jesse Chappell, Hans Jakobsen / EarMaster, Massimo Biolcati, or the musictheory.net developer about sample recording was found.

## Do job posts or patents describe the audio pipeline?

### Takeaway
Patents and grant descriptions found here cover listening, scoring, tuning displays, and accompaniment-following. They do not describe where a saxophone reference tone comes from. No job post found for these companies described a sample-recording or tone-engine pipeline.

### Cited Findings
- Yousician patents located in search cover harmonic feedback, skill estimation, score scrolling from a live audio signal, and a tuner display. US 11,211,039, assigned to Yousician Oy, describes a digital tuner that receives an audio signal and displays waveform segments. It does not describe generating instrument tones. — [Google Patents US11211039B2](https://patents.google.com/patent/US11211039B2/en); [US10235898](https://patents.justia.com/patent/10235898); [US9767705](https://patents.justia.com/patent/9767705) — **NEW**. These pages were retrieved; the tuner patent text was read. They are **NOT USABLE** as a tone source.
- MakeMusic's 2009 Form 10-K says SmartMusic patents covered accompaniment that follows a live performance, user control, and repertoire file features. It does not describe a sax sample library. — [MakeMusic 2009 Form 10-K](https://www.makemusic.com/wp-content/uploads/2012/12/2009Form10-K.pdf) — **NEW**, historical
- An Austrian FFG project record for fun.music IT GmbH, "Digitaler Musikcoach" (2019–2020), describes multi-criterion audio analysis of wind instruments, onset detection, and digital accompaniment music. It does not name a sample library or a synth. — [FFG project database](https://projekte.ffg.at/projekt/71a6493e-f36b-1410-85fe-00d3c07d99bb) — **NEW**, search excerpt; page not fully fetched
- A search for TonalEnergy / Sonosaurus patents did not return a tone-engine patent. — search only; absence is a gap, not a proof that no patent exists
- A search for tonestro audio-engineer or sound-designer jobs returned no such posting. LinkedIn, via search excerpt, showed a 2023 customer-support hire. — [LinkedIn tonestro](https://at.linkedin.com/company/tonestro) — **NEW**, search excerpt

### Inferences
- For this product category, patents are a poor place to look for sample credits. The protected ideas found here are detection and feedback.

### Gaps
- USPTO and Google Patents were not searched exhaustively by assignee for EarMaster ApS, Technimo, Tomplay, musictheory.net, or Kaizen9.
- Careers pages were not opened one by one. A closed or unindexed job post could have been missed.
- Privacy nutrition labels and SDK lists were not collected for every app. TonalEnergy's Google Play data-safety section, fetched with the listing, does not mention audio libraries.

## For apps that are not sax-specific, do they even play sax tones, and of what quality according to users?

### Takeaway
Yes for EarMaster, Tenuto/musictheory.net, TonalEnergy, SmartMusic/MakeMusic Cloud (as score playback, including a sax part), and the Functional Ear Trainer mobile app (via sax sound plugins). No for Yousician, which does not offer saxophone, and no for iReal Pro, which plays a backing band and does not include melodies. User comments on EarMaster tenor and on the Functional Ear Trainer alto plugin say those sax sounds did not sound like a saxophone. Those comments are secondary. musictheory.net's own description is the strongest quality clue for a non-sax app: one dynamic and a gentle vibrato, rendered from Samplemodeling.

### Cited Findings

**They do play sax**
- TonalEnergy lists soprano, alto, tenor, and baritone saxophone. — [Google Play](https://play.google.com/store/apps/details?hl=en&id=com.sonosaurus.tonalenergytuner) — **ALREADY COVERED**
- Tenuto 2.1.1 added saxophone sounds to the ear trainers. — [Tenuto App Store](https://apps.apple.com/us/app/tenuto/id459313476) — **NEW**
- musictheory.net says woodwind and brass examples, including saxophones, used Samplemodeling, at a single dynamic with gentle vibrato. — [FAQ](https://www.musictheory.net/faq) — **NEW**
- A 2018 EarMaster Pro 7 user wrote that with the tenor keyboard sound selected, the result "sounds nothing like a saxophone." Moderator Quentin replied: "The Tenor sax does sound good in EarMaster, so maybe something is not configured right." — [EarMaster forum](https://www.earmaster.com/forum/viewtopic.php?p=11359) — **ALREADY COVERED**; re-fetched and quoted here
- EarMaster's moderator, in 2019, said users can choose among "100+ built-in sounds." — [EarMaster forum](https://www.earmaster.com/forum/viewtopic.php?t=5462) — **NEW**
- MakeMusic's 2020 statement says Garritan plays "MIDI accompaniments and My Part." A sax part in a method book would therefore be played back. Current help lets the student hear a selected note and set "My part" volume. — [MakeMusic forum](https://help.makemusic.com/hc/en-us/community/posts/360038174514-The-new-smartmusic-is-a-joke-compared-to-the-old-one-Please-discuss); [Playing and Practicing Music](https://help.makemusic.com/hc/en-us/articles/360026213774-Playing-and-Practicing-Music) — **NEW**
- Functional Ear Trainer Android sound plugins included Alto Saxophone, Tenor Saxophone, and Baritone Saxophone, published by "FET Plugins." A search excerpt of the Alto Saxophone Google Play page quoted users: "The saxophone sound really is poor"; "it sounds more like an accordion than an alto saxophone"; "The sound does sound like a screeching accordion." The plugin developer replied in 2017: "I will come back to this plugin in the future." — search excerpt of [Alto Saxophone Plugin](https://play.google.com/store/apps/details?hl=en&id=com.kaizen9.fet.sounds.altosax) — **NEW**, secondary user reviews. The Play page itself returned 404 when fetched on 2026-12-19.
- AppBrain says the Tenor Saxophone plugin "was removed from Google Play Feb 15, 2026," last version 2.0.2, 6.42 MB, and quotes the old listing: it is a sound plugin for Functional Ear Trainer and needs the "Sound Plugins" purchase. The source of the samples is not stated. — [AppBrain](https://www.appbrain.com/app/tenor-saxophone-*plugin*/com.kaizen9.fet.sounds.tenorsax) — **NEW**
- Chrome-Stats, via search, listed the same FET plugin catalog and marked the publisher's Android plugin apps as removed. Dates on third-party trackers conflict (AppBrain: 15 Feb 2026; Chrome-Stats search excerpt: 22 Mar 2026). — [Chrome-Stats FET Plugins](https://chrome-stats.com/a/RkVUK1BsdWdpbnM) — **NEW**, secondary
- The iOS Functional Ear Trainer listing still shows version history that includes "Sound Plugins" (3.24.0, May 2025). It does not list which instruments, and it does not say whether the Android sax plugins still exist on iOS. — [App Store](https://apps.apple.com/us/app/functional-ear-trainer/id1088761926) — **NEW**

**They do not play a sax reference tone, or that is not documented**
- Yousician's site and support article list guitar, piano, ukulele, bass, and singing. Saxophone is absent. — [yousician.com](https://yousician.com/); [Yousician Support](https://support.yousician.com/hc/en-us/articles/204399231-How-to-change-between-instruments) — **NEW**. Third-party pages that say Yousician teaches saxophone contradict the official pages and were not used as evidence.
- iReal Pro does not include melodies, and the Mixer examples are rhythm-section sounds. — [Melody and lyrics](https://technimo.helpshift.com/hc/en/3-ireal-pro/faq/128-melody-and-lyrics/); [Customize backing tracks](https://www.irealpro.com/learn/customize-your-backing-tracks/) — **NEW**
- Tomplay plays recorded arrangements, and users can hear the sax part of a score. The company describes those tracks as recorded by professional musicians. A 2020 user said the sax play-along sounded electronic. The in-app tuner reference described by Tomplay is piano. — [Tomplay catalog](https://tomplay.com/instrument/saxophone-sheet-music); [Tomplay App Store](https://apps.apple.com/us/app/tomplay-sheet-music/id1054809074); [CafeSaxophone](https://cafesaxophone.com/threads/tomplay-online-play-along.28991/) — **NEW**
- tonestro's current sax listing describes play-alongs and a tuner, and the help center describes listening to the student's horn. A dedicated "play this pitch for ear training" feature was not found on the pages checked. — [App Store](https://apps.apple.com/us/app/learn-saxophone-tonestro/id1447013289); [Help](https://www.tonestro.com/help/how-does-tonestro-hear-me-play/) — **NEW**
- SaxoTools says it has ear-training exercises and score playback. The sound used is not documented. — [saxotools.com](https://www.saxotools.com/) — **NEW**
- Saxplained appears to be video tutorials with scrolling notation. Whether those videos use a real sax performance was not verified, because the site did not load. — [Sax on the Web thread](https://www.saxontheweb.net/threads/saxplained-blessing-or-curse.397630/) — **NEW**, secondary

**Older EarMaster quality context, labeled as historical**
- In 2009–2011, EarMaster staff said sound quality depended on the computer's MIDI synth, recommended routing MIDI to an external sampler, and wrote that Fluid GM "complies with the GM standard that EarMaster uses." Staff also wrote that many setups used "very low-quality synths." — [EarMaster forum, sound quality](https://www.earmaster.com/forum/viewtopic.php?t=1094); [EarMaster forum, Fluid GM](https://www.earmaster.com/forum/viewtopic.php?t=1411) — **NEW**. This describes EarMaster 5-era behavior, not a confirmed description of the 2026 app.

### Inferences
- For a sax ear-training tutor, the relevant competitors that actually emit a sax-like reference tone are TonalEnergy, Tenuto/musictheory.net, EarMaster, and possibly Functional Ear Trainer's sax plugins. SmartMusic and Tomplay can play a sax part inside a piece. Yousician and iReal Pro are the wrong comparison for sax timbre.
- User complaints about EarMaster and the FET alto plugin are evidence that a labeled "saxophone" sound can still fail a player's ear. They do not identify the sample library.
- musictheory.net's choice of one dynamic and gentle vibrato is a documented design choice for ear-training playback, and it matches the TonalEnergy developer's comment that reference winds were kept steady so the player adds expression.

### Gaps
- No controlled listening test of these apps was done. Quality comments are user posts and one moderator reply.
- Whether the 2026 EarMaster tenor sound is the same sound the 2018 user heard is unknown. The October 2026 notes say several instrument sounds were fine-tuned, without naming saxophone.
- Whether iOS Functional Ear Trainer still offers sax sounds after the Android plugins disappeared from Google Play was not confirmed.
- Tomplay's current sax-part playback quality was not re-checked by listening; the only quality comment found is from 2020.

## Is there any public statement that would change a recommendation to ship sliced University of Iowa notes?

### Takeaway
No. None of these companies says it uses University of Iowa saxophone samples, and none offers a licensable sax tone that a new app could ship. The named commercial sources (Samplemodeling, Garritan, Tomplay recordings, iReal Pro's soundfont, TonalEnergy's bundled samples, musictheory.net's rendered files) are closed. Iowa remains an independent free source, with two limits confirmed on the official pages: the soprano set published there is ff only, and there is no Iowa tenor sax. Iowa alto, on the official alto page, is listed at pp, mf, and ff, with and without vibrato.

### Cited Findings
- No fetched page from TonalEnergy, tonestro, Yousician, MakeMusic, iReal Pro, EarMaster, Tomplay, Saxotools, Functional Ear Trainer, or musictheory.net mentions University of Iowa samples.
- Iowa's collection page says the recordings "may be downloaded and used for any projects, without restrictions" and that they are used by "application developers." — [Iowa MIS](https://theremin.music.uiowa.edu/mis.html) — **NEW** re-check of the terms already noted in the sample-library research
- Iowa soprano page, fetched 2026-12-19: Michael Giles, November 1997, anechoic chamber, 16-bit/44.1 kHz. The file list is ff only, vibrato and non-vibrato, chromatic single notes from Ab3 through E6. Filenames say "stereo" while the format line says mono. — [Iowa soprano](https://theremin.music.uiowa.edu/MIS-Pitches-2012/MISBbSopranoSaxophone2012.html) — **NEW** confirmation; the ff-only soprano limit was already in the sample-library notes
- Iowa alto page, fetched 2026-12-19: the same player and session. The page lists vibrato and non-vibrato files at pp, mf, and ff, and zip files including `AltoSax.NoVib.ff.zip`, `AltoSax.NoVib.mf.zip`, `AltoSax.NoVib.pp.zip`, and the matching vibrato zips. — [Iowa alto](https://theremin.music.uiowa.edu/MISaltosaxophone.html) — **NEW**. This corrects the earlier sample-library note that treated Iowa sax as ff only. That earlier note matched the soprano page, not the alto page.
- A third-party pack index lists Iowa woodwinds as flute, alto flute, bass flute, oboe, Eb clarinet, Bb clarinet, bass clarinet, bassoon, Bb soprano saxophone, and Eb alto saxophone. Tenor is not listed. — [CLR Music Iowa packs](https://clr.fm/music/packs/iowa-instrument-samples/) — **NEW**, secondary index; consistent with the official pages fetched
- Samplemodeling's license, quoted above, forbids using its samples as a sound library or sample-based product and forbids distributing individual samples. musictheory.net separately forbids redistributing the audio files it generated. — [Samplemodeling EULA](https://www.samplemodeling.com/wp-content/uploads/2023/10/EULA-Samplemodeling.pdf); [musictheory.net Legal](https://www.musictheory.net/legal) — **NEW**; **NOT USABLE**
- iReal Pro staff: the soundfont "belongs to us" and "is NOT to be resold." — [iReal Pro Forums](https://forums.irealpro.com/threads/garageband-and-ireal-b.2076/page-2) — **NEW**; **NOT USABLE**

### Inferences
- Shipping sliced Iowa notes is still the practical free path for soprano and alto, and the apps studied here do not publish a better documented free source. Tenor still needs another source, because Iowa does not publish a tenor set.
- Iowa alto can support dynamics practice (pp/mf/ff) if those files are used. Iowa soprano, as published on the soprano page, cannot, unless another recording is added.
- Copying tones out of TonalEnergy, Tenuto, EarMaster, SmartMusic, or Tomplay would be taking someone else's product audio. Nothing found grants that right.
- The market evidence supports using real recorded notes rather than a generic GM sax: users complained when a labeled sax sound did not sound like a sax, and the one ear-training vendor that named its sax source chose a specialist wind library and rendered steady single-dynamic notes.

### Gaps
- Iowa's "without restrictions" wording is still not a formal SPDX license. That was already noted in the sample-library research and was not re-litigated here.
- The Iowa soprano and alto pages were read; the zip contents were not downloaded, so the alto pp/mf listing was not checked by opening the files.
- No public statement was found that Iowa samples sound good or bad inside a phone speaker. That listening check is still undone.
- MTG / good-sounds remains the free set already identified elsewhere that includes tenor. This pass did not re-research that set, except to note that no app in this list publicly says it uses MTG.

## Per-app status table

| App | Plays a sax tone? | Source named? | Mark | Usable in a new app? |
|---|---|---|---|---|
| TonalEnergy | Yes: soprano, alto, tenor, bari; multi-sampled | No library named. Developer said the wind suite was made as a steady tonal reference. | Multi-sampled claim ALREADY COVERED; developer forum post NEW | NOT USABLE |
| tonestro | Play-alongs and mic feedback documented; reference-tone source not documented. Current listing does not say "pitch playback for ear training." | Not documented | NEW listing check; earlier playback claim not confirmed | NOT USABLE |
| Yousician | No sax course on official pages | Not applicable | NEW | Not a sax tone source |
| SmartMusic / MakeMusic Cloud | Score playback, including "My Part" and hearing a selected note | Garritan named by MakeMusic (2020) and in 2025 Compose help | NEW | NOT USABLE |
| iReal Pro | No melody; backing band only | Developer: SF2 built by him; staff: iRealSounds.sf2 is theirs | NEW | NOT USABLE |
| Saxplained | Not established; site did not load | Not documented | NEW, incomplete | Not a documented tone source |
| EarMaster | Yes: tenor sax selectable; "sounds from sampled instruments" | Library not named | Complaint ALREADY COVERED; sampled-instruments claim and GM/SoundFont history NEW | NOT USABLE |
| Tomplay | Recorded sax part in arrangements; tuner reference described as piano | "Professional musicians"; no library name | NEW | NOT USABLE |
| Saxotools | Playback and ear training advertised | Not documented | NEW beyond listing | NOT USABLE |
| Functional Ear Trainer | Mobile sax plugins existed; tenor plugin reported removed from Google Play in 2026 | Not documented | NEW | NOT USABLE |
| Tenuto / musictheory.net | Yes: saxophone added in 2015 | Samplemodeling "The Saxophones," permission, redistribution forbidden | NEW | NOT USABLE |

## Method notes
- Searches and fetches were done on 2026-12-19. Store listings change; the TonalEnergy Google Play page said it was updated 16 December 2026, and the tonestro App Store page showed version 7.28.
- User forums and store reviews are labeled secondary. They are used only for whether a sax sound exists and how listeners described it.
- Search-result excerpts are marked when the page itself was not fully fetched.
- No app binary was inspected, so in-app credits, bundled soundfont names, and actual timbre were not verified by listening.
