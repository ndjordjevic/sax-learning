# Recorded-sample sources of real saxophone notes (soprano first; alto, tenor) for a distributed ear-training app

Context note: written middle B on a Bb soprano sounds concert A4 (440 Hz); on Eb alto written B sounds concert D4; on Bb tenor written B sounds concert A3. Sample sets are usually labelled by concert pitch, so the app needs a transposition map.

## 1. Free / open sets: contents and licenses

### Takeaway
Only three free sets give real soprano single notes with terms that allow shipping inside an app: University of Iowa MIS (soprano and alto, ff only, vib + non-vib, "without restrictions"), the MTG/good-sounds Freesound packs (soprano/alto/tenor/baritone, CC BY 3.0) and the MTG Solo Sax SFZ built from them (CC BY 4.0). Philharmonia has a saxophone set, but its "not as is" rule makes shipping raw single notes risky. Weresax (alto) and Bear Sax (baritone) are CC0 but have no soprano.

### Cited Findings
**University of Iowa Electronic Music Studios (MIS)**
- Saxophones offered: Bb Soprano and Eb Alto only. No tenor or baritone. — [Iowa MIS index](https://theremin.music.uiowa.edu/MIS.html)
- Terms: the page gives no formal license. It says the files "may be downloaded and used for any projects, without restrictions" and asks: "Please let me know if these have been helpful in your research and music projects." — [Iowa MIS index](https://theremin.music.uiowa.edu/MIS.html)
- Soprano: Michael Giles, Nov 1997. Chromatic Ab3–E6 (31 notes). **ff only**. Two full sets, "With Vibrato" and "Without Vibrato" (e.g. `SopSax.vib.ff.Ab3.stereo.aiff`). AIFF at 16-bit/44.1 kHz. The spec table says mono, but the file names say stereo. Neumann KM 84 at 5 ft, recorded in an anechoic chamber. Zips: `SopSax.vib.ff.stereo.zip`, `SopSax.nonvib.ff.stereo.zip`. The page says these "freely available recordings have been used by countless musicians and in over 270 research papers." — [Iowa soprano page](https://theremin.music.uiowa.edu/MIS-Pitches-2012/MISBbSopranoSaxophone2012.html)
- Alto: Michael Giles, Nov 1997. Chromatic Db3–Ab5. ff only, vib and non-vib. AIFF 16/44.1. Same mic setup. — [Iowa alto page](https://theremin.music.uiowa.edu/MIS-Pitches-2012/MISEbAltoSaxophone2012.html)
- The general page says pre-2011 sessions used pp/mf/ff chromatic scales, but the sax pages list ff only. Recordings from 2011 on are 24/96. — [Iowa MIS index](https://theremin.music.uiowa.edu/MIS.html)
- A third-party description calls the Iowa soprano/alto duo "public domain". — [search summary citing NI blog](https://blog.native-instruments.com/5-free-saxophone-libraries-for-kontakt/)

**MTG / Good-sounds (Universitat Pompeu Fabra)**
- Zenodo dataset: 12 instruments, including sax soprano, alto, tenor and baritone. Recorded by 15 professional musicians at the UPF/Phonos studio as mono FLAC, 48 kHz, 32-bit, with 1–4 mics per session. "Each instrument's full set of playable semitones was recorded several times with different tonal characteristics." — [Zenodo 820937](https://zenodo.org/records/820937)
- Labels: `klass` = good-sound / bad (a note with a defined flaw) / scale-good / scale-bad / minor. Other fields: dynamics (p, mf, f…), a manual attack onset, and a 0–10 musician rating table. These labels suit later "good vs bad tone" features. — [Zenodo 820937](https://zenodo.org/records/820937)
- **License conflict:** the Zenodo description says "This work is licensed under the Creative Commons Attribution-NonCommercial 4.0 International License", while the record's Rights field says CC BY 4.0. A newer version of the record exists. — [Zenodo 820937](https://zenodo.org/records/820937)
- The same recordings are on Freesound as packs by user MTG (e.g. "Sax Soprano single notes"). Sound 359692 (soprano C#6) is licensed **Attribution 3.0 (CC BY 3.0)** and labelled as recorded for good-sounds.org. — [Freesound MTG 359692](https://freesound.org/people/MTG/sounds/359692/)
- **MTG Solo Sax (SFZ)** has soprano, alto, tenor and baritone. It is built from Freesound MTG packs 20251, 20239, 20247 and 20253. Samples are trimmed, looped, 24-bit/48 kHz mono FLAC, 110 MB, programmed in SFZ v2 by kinwie. 2 velocity layers (baritone 3) and 3 round-robins across neighbouring keys. It has CC1 vibrato control, breath and key-click noises, and non-looped presets. License **CC-BY-4.0**. — [GitHub MTG.SoloSax](https://github.com/sfzinstruments/MTG.SoloSax/); [sfzinstruments woodwinds](https://sfzinstruments.github.io/woodwinds/mtg_solo_sax)

**SFZ Instruments catalogue (woodwinds)**
- Saxes listed: Bear Sax (1926 Conn baritone, Karoryfer, CC0-1.0); MTG Solo Sax (S/A/T/B, CC-BY-4.0); Weresax (alto, Karoryfer, CC0-1.0); and the commercial VG Alto (634 MB), VG Soprano (397 MB; players Ivan Borodzhiev, Petr Momchev, Andrea Sanchez) and VG Tenor (424 MB). — [sfzinstruments.github.io/woodwinds](https://sfzinstruments.github.io/woodwinds)
- Weresax: alto sampled chromatically over its standard range. 256 24-bit WAV samples, 20 presets, 188 MB, vibrato controls with 9 parameters. Also includes an accordion and a synth. No soprano. — [Karoryfer Weresax](https://shop.karoryfer.com/pages/free-weresax)

**Philharmonia Orchestra samples**
- The library "includes all standard orchestral instruments, as well as guitar, mandolin, banjo…". Terms: "You are free to use these samples as you wish, including releasing them as part of a commercial work. The only restriction is that they must not be sold or made available 'as is'". — [Philharmonia](https://philharmonia.co.uk/audio-sound-samples/)
- A GitHub mirror lists `saxophone.zip` (type not stated). It adds "(i.e. as samples or as a sampler instrument)" and "licensed under a Creative Commons Attribution-ShareAlike 3.0 Unported License." — [skratchdot/philharmonia-samples](https://github.com/skratchdot/philharmonia-samples/)

**NSynth (Google Magenta)**
- 305,979 four-second notes (held 3 s, then 1 s decay) from 1,006 instruments in commercial sample libraries. MIDI pitches 21–108, velocities 25/50/75/100/127, **16 kHz**. The reed family has 14,866 notes (14,262 acoustic). License: "Creative Commons Attribution 4.0 International (CC BY 4.0)". — [NSynth](https://magenta.tensorflow.org/datasets/nsynth)

**GM SoundFonts (GM program 65 = soprano sax)**
- FluidR3 (Frank Wen) and FluidR3Mono (Michael Cowgill) are MIT. MuseScore_General is MIT, built on FluidR3, and has some public-domain and CC0 parts. GeneralUser GS v2.0 uses a custom permissive license, and its author says he "cannot be fully certain where all the samples originated". — [search summary](https://musescore.org/en/node/36796); [Debian copyright for MuseScore_General](https://people.debian.org/~tg/sf/MuseScore_General_Full.copyright); [GeneralUser GS 2.0 license](https://scancode-licensedb.aboutcode.org/generaluser-gs-2.0.LICENSE)

### Inferences
- For a soprano "written middle B" reference tone, **Iowa SopSax nonvib/vib ff A4** is the simplest legally clean choice. It is a real player, in an anechoic room, with both vibrato and straight versions. Its limits are that it is ff only, from 1997, and mixed only from 16/44.1.
- MTG/good-sounds via Freesound (CC BY 3.0) or the MTG Solo Sax SFZ (CC BY 4.0) is the best free source covering all three of the user's horns (soprano, alto, tenor), with a credit line in the app. Use the Freesound/SFZ copies rather than the Zenodo dataset because of the NC wording there.
- Philharmonia: shipping individual raw notes in a note-player app is close to "made available as is / as samples". Avoid it, or ask the orchestra.
- NSynth is CC BY but 16 kHz, so it sounds dull for a realism-focused app. Its sources and instrument names are anonymised, so it is better as ML training data than as reference tones.
- GM SoundFont soprano patches are legally easy (MIT) but are generally weak, looped GM sounds. They work only as a fallback.

### Gaps
- No pp/mf sax layers were found in Iowa, and dynamics per note in the MTG packs were not verified.
- The Philharmonia sax type (alto?) and its articulations were not checked inside the zip.
- I did not read the full text of the Weresax and Bear Sax licenses (CC0 per the sfzinstruments listing only).
- Not researched for lack of time: VSCO 2 CE, Sonatina, Virtual Playing Orchestra, Versilian VCSL (likely no soprano sax), RWC (research-only license reported elsewhere), McGill MUMS, Pianobook. Check before use.

## 2. Commercial libraries: EULAs on use inside an app

### Takeaway
The commercial EULAs found (Native Instruments, VSL, Spitfire) allow sounds in *music productions* and forbid distributing individual samples or using them "in … software" as playable sounds. Rendering one isolated note per pitch and shipping it as an app asset is effectively redistributing the samples. None grants that by default, so a written licence from the vendor would be needed.

### Cited Findings
- **Native Instruments Sound License, §3.7:** samples "can be used for commercial or non-commercial music and audio productions"; use "as a sound library for any kind of synthesizer, virtual instrument, sample library, sample-based product or other musical instrument is strictly prohibited"; "Individual samples, sound sets or audio loops may not be distributed (commercially or otherwise) standalone"; they "may not be repackaged in whole or in part as audio samples, sound libraries or sound effects." §3.1 also bars use "for purposes of data mining" and/or "training artificial intelligence technologies." This covers Session Horns (Pro). — [NI EULAs](https://www.native-instruments.com/en/pages/end-user-license-agreements)
- NI community: developers have asked about using NI sounds in monetized games and apps, and no official answer was found. — [NI community thread](https://community.native-instruments.com/discussion/41262/question-about-using-native-instruments-assets-in-monetized-games)
- **Vienna Symphonic Library:** "You may use the Software on any commercial music release"; "Multimedia and Game Music use of the Software is restricted to use within the musical compositions themselves." §3(a) forbids anyone to "distribute, sublicense … transfer the Software or the Sounds it contains." §3(g) restricts use "in a sampler, microchip, computer, software, game console or any sample playback device." — [VSL license](https://www.vsl.co.at/legals/license)
- **Spitfire (incl. LABS):** sounds are royalty free in commercial recordings. "It is not permitted to use the sounds to create another sample library, or something that can be construed as such." — [Spitfire support](https://support.spitfireaudio.com/en/articles/11815239-are-spitfire-audio-sample-libraries-royalty-free-and-can-i-use-them-on-commercial-recordings)

### Inferences
- A tutor app that plays one isolated, exposed note per pitch on demand works like a "sample-based product". This most likely breaches the NI §3.7, VSL §3(a)/(g) and Spitfire terms even if notes are rendered and processed. Rendered *musical phrases or play-along tracks* are closer to the permitted "productions" use.
- NI's anti-AI-training clause also rules out using its libraries to train a generative sax model.

### Gaps
- I did not retrieve EULA text for Best Service/Chris Hein Horns, Embertone, Impact Soundworks, Orange Tree, 8Dio, Garritan Jazz & Big Band, VG Trumpet SFZ, Zero-G or Vir2 MOJO 2. They are expected to follow the same pattern; verify before contacting vendors.
- Whether any vendor sells an "interactive / app redistribution" licence was not found and would need a direct inquiry.

## 3. Style / tone variety and dynamics layers (for later features)

### Takeaway
The free sets have almost no style variety: Iowa is ff only (vib/non-vib), and MTG has 2 velocity layers. Commercial libraries offer articulations (bends, doits, stabs) and character options (vintage/mellow soprano), but their licences block in-app use.

### Cited Findings
- Iowa: ff with vibrato vs without vibrato is the only variation. — [Iowa soprano](https://theremin.music.uiowa.edu/MIS-Pitches-2012/MISBbSopranoSaxophone2012.html)
- MTG Solo Sax: 2 velocity layers (bari 3), vibrato via CC1, breath and key-click noises. — [GitHub MTG.SoloSax](https://github.com/sfzinstruments/MTG.SoloSax/)
- Good-sounds: notes played "several times with different tonal characteristics", with p/mf/f fields and good/bad labels. — [Zenodo 820937](https://zenodo.org/records/820937)
- Vir2 MOJO 2 Soprano: 8 GB+, with Sustains, Staccato, Stabs, Bend Down, Octave Run Down & Up, Doits. — [Plugin Boutique](https://www.pluginboutique.com/products/10590-MOJO-2-Soprano-Saxophone)
- Zero-G Sax Supreme vintage soprano was recorded in an anechoic chamber. A Sound on Sound review says it fits "if a vintage, mellow, soprano sound is what you're after, rather than something with more bite". — [SOS review](https://www.soundonsound.com/reviews/zero-g-sax-supreme)

### Inferences
- Features such as dark vs bright, classical vs jazz, or growl/subtone are not available from free recorded sets. They would need commissioned recordings (a hired player, which gives the cleanest licence), physical modelling or synthesis, or processing such as EQ for dark/bright.

### Gaps
- No free set with subtone, growl or classical-vs-jazz takes was found.

## 4. Quality / realism reports

### Takeaway
User reports point to modelled instruments (Sample Modeling/SWAM) as the most convincing for phrases. For single sustained reference notes, a well-recorded real sample is adequate. I found little formal user feedback on the free sets.

### Cited Findings
- Sample Modeling's soprano was its first SWAM-engine instrument. A forum user called Sample Modeling "by far, the most convincing and versatile sax library" (undated opinion). — [SOS Sample Modeling review](https://www.soundonsound.com/reviews/sample-modeling-solo-winds-brass); [Gearspace thread](https://gearspace.com/threads/sax.1028721/)
- Iowa files are widely used: "countless musicians and … over 270 research papers". — [Iowa soprano](https://theremin.music.uiowa.edu/MIS-Pitches-2012/MISBbSopranoSaxophone2012.html)

### Inferences
- The best route is to prototype with Iowa (soprano/alto) plus MTG (tenor), listen, then decide whether to commission a player for multi-dynamic, multi-style notes.

### Gaps
- No direct user reviews of how the Iowa or MTG sax notes sound were found. Their quality must be judged by listening.
