# Other free/open recorded saxophone sample sources

Research date: 19 December 2026. Scope: free/open recorded sax samples that earlier research may have missed, with licenses that allow shipping isolated notes inside a free or paid web/mobile ear-training app. Soprano first, then alto and tenor. No samples were downloaded. Primary pages were read where they loaded; where only a search snippet or a filtered search result was available, that is stated.

Product constraint used below: isolated real notes, exactly in tune at A=440, legally shippable in a free or paid app. A research-only or NonCommercial license is marked NOT USABLE for a paid app.

License texts quoted from the official deeds/legal codes:

- CC BY 4.0 deed: “Share — copy and redistribute the material in any medium or format for any purpose, even commercially.” Attribution is required. — [CC BY 4.0 deed](https://creativecommons.org/licenses/by/4.0/)
- CC BY 4.0 legal code, Section 2(a)(1): the license is “worldwide, royalty-free, non-sublicensable, non-exclusive, irrevocable” and allows the user to “reproduce and Share the Licensed Material, in whole or in part” and to “produce, reproduce, and Share Adapted Material.” Section 3 requires attribution, a license notice, and an indication if the material was modified. — [CC BY 4.0 legal code](https://creativecommons.org/licenses/by/4.0/legalcode)
- CC0 deed: “You can copy, modify, distribute and perform the work, even for commercial purposes, all without asking permission.” — [CC0 deed](https://creativecommons.org/publicdomain/zero/1.0/)

## TinySOL / OrchideaSOL from IRCAM: saxophones, horns, single notes, license, tuning, sample rate

### Takeaway
TinySOL includes alto saxophone only: 99 isolated ordinario notes, concert C#3–A5, pp/mf/ff, 16-bit/44.1 kHz mono. The Zenodo record licenses TinySOL as CC BY 4.0, which allows commercial shipping with attribution, but a 2020 paper by the same authors says TinySOL is “free for non-commercial usage.” OrchideaSOL and FullSOL also contain only alto sax among the saxophones; their audio is under the IRCAM Forum license, which is non-commercial by default and does not allow shipping the sounds inside an app. No soprano or tenor sax was found in SOL, TinySOL, or OrchideaSOL.

### Cited Findings
- TinySOL is “a dataset of 2913 samples, each containing a single musical note from one of 14 different instruments,” and the 14th is “Alto Saxophone.” The other instruments are Bass Tuba, French Horn, Trombone, Trumpet in C, Accordion, Contrabass, Violin, Viola, Violoncello, Bassoon, Clarinet in B-flat, Flute, and Oboe. No soprano, tenor, or baritone sax is listed. — [TinySOL Zenodo 3685367](https://zenodo.org/records/3685367)
- The sounds “were originally recorded at Ircam in Paris (France) between 1996 and 1999, as part of a larger project named Studio On Line (SOL).” TinySOL “purely consists of sounds played in the so-called ‘ordinary’ style, and in absence of mute.” — [TinySOL Zenodo 3685367](https://zenodo.org/records/3685367)
- Audio: “WAV files, sampled at 44.1 kHz, with a single channel (mono), at a bit depth of 16.” Clips last “between two and ten seconds.” Pitch names use “the American standard pitch notation” and “A4 has a fundamental frequency of 440 Hz.” — [TinySOL Zenodo 3685367](https://zenodo.org/records/3685367)
- Tuning process: some pitches “were never recorded (about 1% of the whole dataset)” and were filled by digital transposition, tagged “R” for resampled. Some pitches “were slightly out of tune in comparison with the A440 tuning standard” and were digitally corrected, tagged “T”. “N” means the note “is distributed exactly as it was recorded.” — [TinySOL Zenodo 3685367](https://zenodo.org/records/3685367)
- Zenodo conditions: “TinySOL is offered free of charge under the terms of the Creative Commons Attribution 4.0 International (CC BY 4.0) license.” The Rights field says “Creative Commons Attribution 4.0 International.” The same page says “TinySOL is the only subset of SOL which is released under a Creative Commons License.” — [TinySOL Zenodo 3685367](https://zenodo.org/records/3685367)
- Conflict: the OrchideaSOL paper says “TinySOL: a small subset of SOL including only ordinario sounds, free for non-commercial usage.” — [OrchideaSOL paper, arXiv 2007.00763](https://arxiv.org/html/2007.00763v1)
- Official TinySOL metadata (version 6 CSV on Zenodo) lists 99 Alto Saxophone rows, abbreviation ASax, technique ordinario. Pitches run from C#3 (MIDI 49) to A5 (MIDI 81), 33 unique pitches, no missing semitone in that span. Dynamics: 33 pp, 33 mf, 33 ff. — [TinySOL_metadata.csv](https://zenodo.org/records/3685367/files/TinySOL_metadata.csv?download=1)
- Of those 99 alto files, 97 are marked “Needed digital retuning” FALSE. Two are TRUE: `ASax-ord-C#3-pp-N-T11d.wav` (tuned down 11 cents) and `ASax-ord-A3-mf-N-R100d.wav` (resampled down 100 cents). — [TinySOL_metadata.csv](https://zenodo.org/records/3685367/files/TinySOL_metadata.csv?download=1)
- Concert C#3–A5 matches the usual sounding range of an Eb alto (written Bb3–F#6). TinySOL does not say whether the labels are concert or written; the MIDI numbers and the alto range make concert labeling the consistent reading. — [TinySOL_metadata.csv](https://zenodo.org/records/3685367/files/TinySOL_metadata.csv?download=1)
- An unofficial Hugging Face mirror, not an official release, reports the same 99 alto notes, 44.1 kHz / 16-bit / mono WAVs, and states “TinySOL is made available under the Creative Commons Attribution 4.0 International license (CC BY 4.0).” It also says “TinySOL is the only part of SOL released under a Creative Commons license.” — [Hugging Face dronefreak/TinySOL](https://huggingface.co/datasets/dronefreak/TinySOL)
- mirdata’s TinySOL loader lists Alto Saxophone and sets `LICENSE_INFO = "Creative Commons Attribution 4.0 International Public License."` — [mirdata tinysol.py](https://github.com/mir-dataset-loaders/mirdata/blob/master/mirdata/datasets/tinysol.py)
- OrchideaSOL is “a dataset of 13265 samples, each containing a single musical note from one of 14 different instruments,” again ending with “Alto Saxophone.” Same 44.1 kHz / mono / 16-bit WAV format. Pitch convention: “A4 has a fundamental frequency of 440 Hz.” Missing or out-of-tune pitches were digitally resampled or tuned, tagged R or T. — [OrchideaSOL Zenodo 3740399](https://zenodo.org/records/3740399)
- OrchideaSOL audio: “The OrchideaSOL audio data can be used for creative purposes insofar at the use complies with the Ircam Forum License.” Metadata is CC BY 4.0. “The audio data for OrchideaSOL is not directly downloadable on Zenodo. Rather, it can be downloaded for free after registering to the Ircam forum.” — [OrchideaSOL Zenodo 3740399](https://zenodo.org/records/3740399)
- Conflict on the same OrchideaSOL Zenodo page: the Rights field says “Creative Commons Attribution 4.0 International,” while the description and Conditions of Use put the audio under the Ircam Forum License and only the metadata under CC BY 4.0. — [OrchideaSOL Zenodo 3740399](https://zenodo.org/records/3740399)
- Official OrchideaSOL v2 metadata lists 377 Alto Saxophone files. Techniques include ordinario (99), slap_pitched (46), ordinario_high_register (42), double_tonguing (33), flatterzunge (33), sforzato (31), bisbigliando (29), aeolian (26), and smaller counts of discolored fingering, key click, harmonic fingering, slap unpitched, blow without reed, and kiss. 45 of 377 alto files are marked as needing digital retuning; 41 alto paths carry an R resample tag. The ordinario subset is the same 99 notes as TinySOL: C#3–A5, pp/mf/ff, 2 retuned. Instruments in the file are Bass Tuba, French Horn, Trombone, Trumpet in C, Accordion, Guitar, Harp, Contrabass, Viola, Violin, Cello, Bassoon, Clarinet in Bb, Flute, Oboe, and Alto Saxophone. No soprano or tenor. — [OrchideaSOL_metadata.csv](https://zenodo.org/records/3740399/files/OrchideaSOL_metadata.csv?download=1)
- The paper’s instrument history: SOL phase 2 “was planned to include more instruments and doublings; yet, only Tuba, Harp, Guitar, Alto Sax and Accordion were eventually accomplished.” Original SOL was “sampled at 48 kHz with resolution of 24 bit”; the public TinySOL/OrchideaSOL distributions are 16-bit/44.1 kHz. — [OrchideaSOL paper](https://arxiv.org/html/2007.00763v1)
- Orchidea project page: TinySOL is “A collection of orchestral instruments in ordinario playing style.” OrchideaSOL “requires a free subscription to Ircam Forum.” FullSOL “requires a Premium subscription to Ircam Forum.” — [Orchidea datasets](https://www.orch-idea.org/datasets/)
- IRCAM Forum collection page lists OrchidsSOL as “Premium only,” plus OrchideaSOL, FullSOL, and TinySOL, without restating licenses. — [IRCAM Forum SOL collection](https://forum.ircam.fr/collections/detail/sol-instrumental-sounds-datasets/)
- IRCAM Forum licence, Article 2: the grant is “a personal, non-assignable, non-exclusive, and non-transferable right to use the software.” “The right of use applies to non-commercial use. Any commercial use must be covered by a separate agreement with IRCAM.” Exceptions include live performance, and Premium subscriptions “for all music and sound production activities” or for education/research. — [IRCAM Forum licence](https://forum.ircam.fr/legal/contrat-de-licence-forum-ircam/)
- Same licence, Article 4: “IRCAM software may not be rented, sold, or exchanged, in whole or in part, without IRCAM's authorization.” “Any copying of software provided by IRCAM is prohibited, except for the purpose of transferring it from one personal computer to another.” The English page says the contract takes effect 24 November 2025 and that “the French version shall prevail.” — [IRCAM Forum licence](https://forum.ircam.fr/legal/contrat-de-licence-forum-ircam/)

### Inferences
- **TinySOL alto: NEW, and the only IRCAM set that can plausibly be shipped**, if the Zenodo CC BY 4.0 grant is treated as controlling. It adds a second free alto source with three dynamics (pp/mf/ff), which Iowa’s earlier research write-up treated as ff-only. It does not help soprano or tenor. It is 16-bit/44.1 kHz, so it is usable but not high-resolution. Two of 99 notes were digitally altered; prefer the 97 “N” files, or re-check pitch after any processing.
- The 2020 paper’s “non-commercial” sentence conflicts with the Zenodo CC BY 4.0 grant. For an app, the distribution record is the stronger source, but the conflict should be treated as unresolved until IRCAM or the authors confirm that the CC BY grant covers commercial redistribution of the audio. Do not treat the paper sentence as silently overridden.
- **OrchideaSOL: NOT USABLE** for a free or paid app. Audio is under the Forum license: personal, non-transferable, non-commercial unless a separate agreement or a Premium “music and sound production” subscription applies, and copying/redistribution is restricted. Shipping isolated notes inside an app is redistribution. Download also requires Forum registration, which this research did not do. The extended techniques would have been useful later (flutter, slap, bisbigliando), but the license blocks that use.
- **FullSOL / OrchidsSOL / Studio On Line: NOT USABLE.** Premium or Forum-licensed, same alto-only sax coverage in the public descriptions, and not a Creative Commons release.
- **Soprano and tenor: not present** in these IRCAM sets. TinySOL does not answer the soprano-first need.

### Gaps
- The Zenodo TinySOL page does not name the player, the microphone, or whether vibrato was used. Those details were not found on the Orchidea or Forum pages either.
- Whether the two digitally altered alto notes still sound natural was not checked, because the WAVs were not downloaded.
- The IRCAM licence page is written for “software.” Whether IRCAM treats SOL audio files as “software” under that contract was not stated on the pages read. The OrchideaSOL Zenodo record nevertheless points audio users to that licence.
- No primary page was found that reconciles the paper’s “non-commercial” wording with the Zenodo CC BY 4.0 grant.

## Other university or conservatory collections besides Iowa

### Takeaway
No other university collection found here offers a licensed, full chromatic soprano, alto, or tenor set comparable to Iowa. Eastman sflib has only 17 sparse sax notes and no license. CCRMA hosts a partial soprano/alto/tenor set with no license on the directory pages. McGill MUMS has chromatic sax notes but is already covered and has no open redistribution license. CNMAT, Vienna, and the Royal College did not yield a free shippable note library. Iowa itself, already covered, currently lists soprano and alto at pp, mf, and ff, which is broader than the earlier “ff only” note.

### Cited Findings
- Iowa MIS terms, reconfirmed on the official index: recordings “may be downloaded and used for any projects, without restrictions.” Pre-2011 files are 16/44.1 chromatic scales at pp, mf, and ff. — [Iowa MIS index](https://theremin.music.uiowa.edu/MIS.html) — **ALREADY COVERED**
- Current Iowa alto page lists chromatic scale files and zips for vibrato and non-vibrato at pp, mf, and ff, performer Michael Giles, November 1997, anechoic chamber, 16 bit / 44.1 kHz. Range labels run Db3–Ab5. — [Iowa alto page](https://theremin.music.uiowa.edu/MISaltosaxophone.html) — **ALREADY COVERED**, with a content correction: pp and mf are listed, not only ff.
- Current Iowa soprano page lists vibrato and non-vibrato scale files at pp, mf, and ff, same performer and date, range labels Ab3–E6. — [Iowa soprano page](https://theremin.music.uiowa.edu/MISsopranosaxophone.html) — **ALREADY COVERED**, same pp/mf/ff correction. A separate 2012 pitches page still lists individual ff files only. — [Iowa soprano 2012 pitches](https://theremin.music.uiowa.edu/MIS-Pitches-2012/MISBbSopranoSaxophone2012.html)
- Eastman: GitHub mirror `scottericpetersen/sflib` is “the historical ‘sflib’ from the Eastman Computer Music Center (ECMC, now EARS), a collection of instrumental sound samples collected and/or performed and recorded by former director Allan Schindler and his students.” “All samples are 44.1k/16-bit.” The README states no license. — [sflib README](https://github.com/scottericpetersen/sflib)
- GitHub API for that repo reports `"license": null`. Top-level folders include `wind` and `prosonus`. — [GitHub API sflib](https://api.github.com/repos/scottericpetersen/sflib)
- The `wind` folder listing contains 229 files, of which 17 are sax notes, not a chromatic set: alto `as4`, `cs4`, `d5`, `fs4`; baritone `b2`, `cs2`, `fs2`; bass `cs2`, `gs1`; soprano `as5`, `d5`, `ds6`, `fs5`; tenor `a3`, `cs4`, `d3`, `f3`. — [GitHub API sflib/wind](https://api.github.com/repos/scottericpetersen/sflib/contents/wind)
- Sibley finding aid for the Allan Schindler Collection says “There are no restrictions on the use of the Collection,” and also “Requests for reproductions of material protected by U.S. Copyright Law and its revisions will be granted only upon presentation of the written permission of all associated copyright holder(s).” Series 5 describes SFLIB media as “raw soundfiles compiled by Dr. Schindler.” That sentence is about the archival collection, not a software/sample license for the GitHub mirror. — [Allan Schindler Collection finding aid](https://www.esm.rochester.edu/sibley/files/Allan-Schindler-Collection.pdf)
- CCRMA directory `dsp2008/sound-library/sax/` lists five `SaxLeonard-ff-*.wav` files (Ab4, C4, Eb3, F3, F4), soprano files at Ab4, Ab5, Bb3, Bb4, Bb5, C4, C5, C6, Db4, Db5, Eb4, Eb5, F4, F5, G4, G5, and two phrases. The listing has no license text. The same filenames appear under `mir2014`. — [CCRMA dsp2008 sax](https://ccrma.stanford.edu/workshops/dsp2008/sound-library/sax/); [CCRMA mir2014 sax](https://ccrma.stanford.edu/workshops/mir2014/audio/Instrument%20Samples/sax/)
- CCRMA `saxalto` listing shows a handful of alto files such as `AltoSax-B4-p.wav`, `AltoSax-Cs4-p.wav`, `AltoSax-Ds3-p.wav`, not a full chromatic set, and no license text. — [CCRMA mir2014 saxalto](https://ccrma.stanford.edu/workshops/mir2014/audio/Instrument%20Samples/saxalto/)
- The CCRMA workshop index page returned HTTP 403, so no license page behind the listing was read. — [CCRMA mir2014](https://ccrma.stanford.edu/workshops/mir2014/)
- McGill MUMS is already covered. A third-party index of Vol. 3 lists chromatic bass, baritone, tenor, alto, and soprano sax notes. That index is not a McGill license page. — [ninshu.bar McGill vol. 3 index](https://ninshu.bar/data/sample-cds/mcgill_vol3.txt) — **ALREADY COVERED**
- A 1991 Sound on Sound review describes McGill Vol. 3 as “Piano, Percussion and Saxophones” and says the sax samples are usable raw material. It does not grant a redistribution license. — [SOS McGill review](https://www.muzines.co.uk/articles/mcgill-university-master-samples/7368)
- No official McGill or Garritan page granting app redistribution of MUMS was found. Forum posts claiming Garritan owns the samples are not a license. — [VI-Control thread](https://vi-control.net/community/threads/mcgill-university-master-samples.114722/)
- CNMAT saxophone pages, as returned by search, are concert and improvisation recordings, not a downloadable chromatic sample library. A later fetch of the saxophone URL returned 404. — [CNMAT saxophone search result](https://cnmat.berkeley.edu/legacy-musical-instruments-method-sound-production/saxophone)
- Vienna Symphonic Library Studio Saxophones is a commercial product covering soprano, alto, tenor, baritone, and bass, list price €299, with articulations including crescendo and diminuendo. It is not a free library. Earlier research already recorded VSL’s restriction on distributing the sounds. — [VSL Studio Saxophones](https://www.vsl.co.at/products/studio/saxophones)
- Search for a Royal College of Music free sax sample library returned no RCM sample-library page. — search, 19 December 2026

### Inferences
- **Eastman sflib: NOT USABLE.** Only 17 isolated sax notes, not chromatic, and the public GitHub mirror has no license. The Sibley “no restrictions” sentence does not clearly license redistribution of those sound files, and the same finding aid withholds copyrighted reproductions without rights-holder permission. The repo also contains a `prosonus` folder, which is a commercial sample-library name; those files were not inspected, but their presence is a further reason not to treat the dump as freely shippable.
- **CCRMA workshop sax files: NOT USABLE** on present evidence. The soprano set is incomplete (about 16 named pitches, not a full chromatic scale), the other horns are even sparser, and no license is posted on the directory listings. They might be copies of some other library, but the filenames do not match Iowa’s `SopSax...` names, and that was not verified by listening or hashing.
- **McGill MUMS: ALREADY COVERED / NOT USABLE** for shipping. Chromatic sax notes exist, including soprano, but no open license allowing redistribution inside an app was found.
- **CNMAT: NOT USABLE.** Performance audio, not isolated chromatic notes, and no sample license found.
- **Vienna Symphonic Library: NOT USABLE.** Commercial, and not an open recorded set.
- **Royal College of Music: no free sax note library found.**
- Iowa remains the university source for soprano. The current official pages list pp/mf/ff for both soprano and alto, so later dynamics work may not need a new recording if those files are real and in tune. That is a correction to the earlier research note, not a new source.

### Gaps
- Eastman 96 kHz sibling repo `sflib96` was named in the README and was not opened.
- CCRMA file provenance, tuning, and any license outside the directory listing were not verified. The parent workshop page refused the fetch.
- Whether Iowa’s newly listed pp/mf sax files are single-note zips or concatenated chromatic-scale AIFFs was not checked by opening the audio. The page lists both scale AIFFs and zip names.
- No Eastman, McGill, CNMAT, or Royal College page was found that states A=440.

## MedleyDB / MUSDB / Mixing Secrets stems: isolated sax, and license for sliced notes

### Takeaway
These collections can contain saxophone audio inside songs, but they are multitrack stems, not chromatic single-note sets. MedleyDB is CC BY-NC-SA 4.0. MUSDB18 has no isolated saxophone stem and is non-commercial. Mixing Secrets and its sax mic-position files are educational/non-commercial. None of them is usable for shipping sliced notes in a paid app.

### Cited Findings
- MedleyDB downloads page: “MedleyDB is offered free of charge for non-commercial research use only under the terms of the Creative Commons Attribution Noncommercial License.” The specific license named is “Creative Commons Attribution-NonCommercial-ShareAlike 4.0 International License.” The page also asks users not to republish the dataset “in full or in part” without consent. — [MedleyDB downloads](https://medleydb.weebly.com/downloads.html)
- MedleyDB description: audio is 44.1 kHz / 16-bit; stems may include bleed; instrument labels follow a taxonomy. The fetched description mentions saxophones only to exclude them from “brass section.” It does not publish a count of saxophone stems. — [MedleyDB description](https://medleydb.weebly.com/description.html)
- MUSDB18 “consists of a total of 150 full-track songs” with stems limited to mixture, drums, bass, “the rest of the accompaniment,” and vocals. There is no saxophone stem. — [MUSDB18 SigSep](https://sigsep.github.io/datasets/musdb.html)
- MUSDB18 Zenodo license text: “MUSDB18 is provided for educational purposes only and the material contained in them should not be used for any commercial purpose without the express permission of the copyright holders.” Sources include Mixing Secrets / DSD100, MedleyDB BY-NC-SA 4.0, Native Instruments stems, and Easton Ellises BY-NC-SA 3.0. Zenodo Rights field: “Other (Non-Commercial).” — [MUSDB18 Zenodo](https://zenodo.org/records/1117372)
- Mixing Secrets FAQ: classroom use is allowed, but contributors’ multitracks may not be packaged “into any kind of commercial teaching product.” Monetized tutorials and commercial research need contributor permission. AI training is refused without individual licenses. — [Mixing Secrets FAQ](https://www.cambridge-mt.com/ms3/mtk-faq/)
- Mixing Secrets library page describes multitrack song projects for mixing practice, 16- or 24-bit / 44.1 kHz WAV. — [Mixing Secrets library](https://cambridge-mt.com/ms3/mtk/)
- Cambridge Library of Mic Positions: “All downloads from this site are provided free of charge for educational purposes only, and the material contained in them should not be used for any commercial purpose without the express permission of the copyright holders.” The sax entry is “Four different saxophones (soprano, alto, tenor, and baritone)” recorded through two five-mic arrays, 40 files. — [Library of Mic Positions](https://cambridge-mt.com/rs2/lmp/)
- The sax mic-position page describes performances by Christian Bolz for comparing microphone positions. It does not describe chromatic single notes. — [Cambridge sax mic positions](https://cambridge-mt.com/rs2/lmp/saxophone-01/)

### Inferences
- **MedleyDB: NOT USABLE.** NonCommercial and ShareAlike, and the audio is song stems. Even a clean sax stem would be a performance, not a chromatic set of isolated reference notes. Slicing notes out of a solo would still be redistribution of NC-SA audio.
- **MUSDB18 / MUSDB18-HQ: NOT USABLE.** No isolated sax stem; sax, if present, sits inside “other.” Educational/non-commercial only.
- **Mixing Secrets multitracks: NOT USABLE.** Educational use, commercial teaching products excluded, and the files are songs rather than chromatic notes.
- **Cambridge sax mic-position files: NOT USABLE.** Educational/non-commercial, and they are mic-comparison performances of soprano, alto, tenor, and baritone, not a note library. They do confirm that real soprano, alto, and tenor recordings exist in that educational set, which does not change the license.

### Gaps
- MedleyDB’s public description page did not list which tracks have a saxophone stem, and the full metadata was not downloaded. That does not affect the license conclusion.
- Whether any Mixing Secrets sax track is an unaccompanied solo was not checked track by track. The license already blocks app redistribution.

## Nottingham, OpenGameArt, Sonniss GDC, Wikimedia Commons, archive.org

### Takeaway
None of these catalogs yielded a chromatic, licensed, isolated sax-note set. OpenGameArt sax hits are tunes or plugin demos. Sonniss allows app synchronization but forbids supplying the sounds themselves, and the free bundles are sound-effect excerpts rather than chromatic libraries. Wikimedia Commons has phrases and a few effects, not chromatic notes. Archive.org searches returned method books and scores, not note recordings. No Nottingham sax sample library was found.

### Cited Findings
- OpenGameArt “Saxophone1” by Tozan is a CC0 music track (`saxophone1.ogg`) plus MIDI, described as a tune. — [OpenGameArt Saxophone1](https://opengameart.org/content/saxophone1)
- Other OpenGameArt sax hits from search are jazz tracks or a Syntheway “Soprano Saxophone Preset Sample” demo of a commercial virtual instrument, not a chromatic note library. — [OpenGameArt jazz sax](https://opengameart.org/content/jazz-saxaphone); [OpenGameArt Saxophus demo](https://opengameart.org/content/soprano-saxophone-preset-sample-of-saxophus-virtual-soprano-alto-tenor-baritone-saxophones)
- Sonniss GDC bundle license v2.0, effective 27 August 2026: commercial use is allowed, and “apps and interactive projects all count,” but “This right does not extend to supplying the sound effects themselves, whether as files or as the output of a device or service, where the sound effects rather than a project of the Licensee’s are what is being supplied.” — [Sonniss GDC license](https://sonniss.com/gdc-bundle-license/)
- Same license, Restrictions (c): the licensee “may not distribute, publish, sub-license or otherwise supply the sound effects as sound effects,” including “as part of a sound effects library, sample pack, asset pack, project template, software development kit or anything similar.” AI training is prohibited. — [Sonniss GDC license](https://sonniss.com/gdc-bundle-license/)
- Sonniss archive FAQ: “These sound effects are licensed for media production (games, film, TV, interactive projects) only.” Resale “as sound effects” is forbidden; use inside a finished app is described as allowed. — [Sonniss GameAudioGDC](https://sonniss.com/gameaudiogdc/)
- A paid Sonniss “Saxophone and Case Bundle” is described as “musical phrases, handling noises, foley, and mechanical sounds,” 717 files, 96 kHz / 24-bit. It is not a free chromatic note library. — [Sonniss Saxophone and Case Bundle](https://sonniss.com/sound-effects/saxophone-and-case-bundle/)
- A secondary blog says the free GDC 2026 bundle includes “instruments like the saxophone.” That is not a track list, and the bundle was not downloaded. — [Bedroom Producers Blog, GDC 2026](https://bedroomproducersblog.com/2026/03/16/sonniss-gdc-2026-bundle/)
- Wikimedia Commons category “Sounds of saxophones” contains two files: `Jazz-Sax.ogg` (24 s) and `Reed phase.ogg` (4.5 s). — [Commons: Sounds of saxophones](https://commons.wikimedia.org/wiki/Category:Sounds_of_saxophones)
- `Reed phase.ogg` is described by a mirror as a “Pattern (or Basic Unit) of 5 notes of Reed Phase, Steve Reich, on soprano saxophone,” not a chromatic set. — [Creazilla mirror of Reed phase](https://creazilla.com/media/audio/15505480/reed-phase)
- Commons `Sax growl.ogg` is a baritone growl, CC BY 3.0, sourced from Freesound. — [File:Sax growl.ogg](https://commons.wikimedia.org/wiki/File:Sax_growl.ogg)
- Commons “Audio files of saxophone music” lists performances and tune excerpts, including tenor and alto pieces, not isolated chromatic notes. — [Commons: Audio files of saxophone music](https://commons.wikimedia.org/wiki/Category:Audio_files_of_saxophone_music)
- Archive.org search for chromatic sax notes returned Paul de Ville’s public-domain method book and a Library of Congress scale score, not recordings of sax notes. — [Universal Method for the Saxophone](https://archive.org/details/universalmethodf00villuoft)
- Search for a Nottingham saxophone sample library did not find one. ccMixter has a “nottingham” tag unrelated to a sax note library. — [ccMixter samples browse](https://ccmixter.org/media/samples/browse)

### Inferences
- **OpenGameArt sax music: NOT USABLE** for reference notes. CC0 on a tune does not create isolated chromatic samples.
- **Sonniss GDC bundles: NOT USABLE** for this feature. Even if a bundle contains a sax phrase, an ear-training screen whose product is “play this reference note” is close to “supplying the sound effects themselves” “as the output of a device or service.” The license also bars redistributing the sounds as a sample pack. No chromatic sax-note inventory was verified.
- **Wikimedia Commons: NOT USABLE** for chromatic notes. The instrument-sound category has phrases and a five-note Reich pattern, not a scale of isolated notes.
- **archive.org: no chromatic sax-note recording found.** Public-domain method books do not supply audio.
- **Nottingham: no sax sample library found.**

### Gaps
- Sonniss GDC track lists were not downloaded, so the exact sax filenames inside each yearly bundle are unknown. The license conclusion does not depend on those filenames.
- Commons search was category-based. A stray chromatic file outside those categories cannot be ruled out, but none appeared in the searches run.
- The Syntheway OpenGameArt upload did not show a license in the search snippet, and its page was not fetched. It is a demo of a commercial plugin, so it is not an open note set.

## Freesound packs by users other than MTG

### Takeaway
The only non-MTG Freesound pack found that is chromatic, single-note, and under a shippable license is totalaj’s alto set, F3 through C#5, CC0, stereo 44.1 kHz. It is incomplete for the full alto range, and the pages do not state A=440 or whether the labels are written or concert. clruwe’s alto notes are CC BY 4.0 but the uploader says some notes are out of tune. Soundchick2711’s alto one-shots are CC BY-NC 4.0. No non-MTG chromatic soprano or tenor note pack was found. MTG packs remain the already-covered chromatic source for all three horns.

### Cited Findings
- MTG “Sax Soprano single notes,” pack 20251, lists chromatic soprano notes. Sound 359692, “Sax Soprano - C#6,” is 48 kHz / 24-bit mono, tagged `tuning reference::442.0`, and the page shows “Attribution 3.0.” — [MTG soprano pack](https://freesound.org/people/MTG/packs/20251/); [MTG 359692](https://freesound.org/people/MTG/sounds/359692/) — **ALREADY COVERED**
- MTG “Sax Tenor single notes,” pack 20247, lists chromatic tenor notes. — [MTG tenor pack](https://freesound.org/people/MTG/packs/20247/) — **ALREADY COVERED**
- totalaj pack “Alto Saxophone notes F3 through C#5,” uploaded 22 August 2021, contains individual alto notes. The pack pages list C#5, C#4, C4, G#3, G3, A#3, C5, A3, B4, B3, F#3, A#4, A4, F4, F#4, G4, G#4, F3, D#4, D4, and E4. That is every semitone from F3 through C#5. One page title “Alto Sax G4” has the description “The G# note played on an alto sax,” so at least one label is inconsistent. — [totalaj pack](https://freesound.org/people/totalaj/packs/32888/); [pack browse page 1](https://freesound.org/browse/tags/?f=tag%3A%22saxophone%22+pack_grouping%3A%2232888_Alto+Saxophone+notes+F3+through+C%235%22); [pack browse page 2](https://freesound.org/browse/tags/?f=tag%3A%22saxophone%22+pack_grouping%3A%2232888_Alto+Saxophone+notes+F3+through+C%235%22&page=2)
- totalaj “Alto Sax C#5,” sound 584383: 4.945 s, 44.1 kHz, 32-bit, stereo. The fetched page text did not include the license badge. — [totalaj 584383](https://freesound.org/people/totalaj/sounds/584383/)
- totalaj “Alto Sax F3,” sound 584364: 7.880 s, 44.1 kHz, 32-bit, stereo. A search snippet of that official sound page includes Freesound’s CC0 sentence: “You can copy, modify, distribute and perform the sound, even for commercial purposes, all without the need of asking permission to the author.” The later full-page fetch of the same URL did not repeat the license line. — [totalaj 584364](https://freesound.org/people/totalaj/sounds/584364/)
- Freesound search for totalaj alto sax, filtered to `license:"Creative Commons 0"`, returned “Alto Sax C#5.” A CC0-filtered search for “alto sax C#4” also returned totalaj “Alto Sax C#5.” — [Freesound CC0 search](https://freesound.org/search/?q=totalaj+Alto+Sax&f=license%3A%22Creative+Commons+0%22)
- clruwe pack “Alto Sax (free jazz)” lists alto note files including eb2, gb2, a2, c3, eb3, gb3, a3, c4, eb4, gb4, and velocity variants. — [clruwe pack 7488](https://freesound.org/people/clruwe/packs/7488/)
- clruwe “Alto Sax c4.wav,” sound 119181: the page shows “Attribution 4.0,” 1.493 s, 44.1 kHz, 16-bit, stereo. The description says: “I called it ‘free jazz’ because some notes are out of tune and edgy in contrast to the others. The collection includes multiple articulations.” — [clruwe 119181](https://freesound.org/people/clruwe/sounds/119181/)
- Soundchick2711 pack “Sax It Up!” is alto one-shots, a loop, and a layered sound. Listed one-shots include G, A, A flat, F, E, E flat, D, C, B, and B flat, with no octave numbers. — [Soundchick2711 pack](https://freesound.org/people/Soundchick2711/packs/40668/)
- Search snippets of the official Soundchick2711 sound pages, including “SaxItUp_AltoSaxophone_OneShot_G” (48 kHz / 24-bit stereo), show “Attribution NonCommercial 4.0.” The later full-page fetch of sound 728603 did not include the license line. — [Soundchick2711 728603](https://freesound.org/people/Soundchick2711/sounds/728603/)
- Freesound CC0 search for alto C# turned up isolated CC0 alto sounds by other users, including rockwehrmann long tones and gaijinbuzz “AltoSax.wav” described as “Middle C,” plus tc630 “C Maj. sax.wav,” a solo rather than a note set. These are not chromatic packs. — [Freesound CC0 alto search](https://freesound.org/search/?q=alto+sax+C%234&f=license%3A%22Creative+Commons+0%22)
- Search for chromatic soprano packs other than MTG returned MTG and Iowa, plus uauaua CC0 soprano clips and multiphonics mirrored from Freesound. Those mirrors describe short jazz phrases and multiphonics, not a chromatic note set. The original Freesound pages for uauaua were not opened. — [MTG soprano pack](https://freesound.org/people/MTG/packs/20251/); [Uncommon Ear uauaua jazz soprano](https://uncommonear.com/t/fd-45007c0c62/free-jazz-soprano-saxophone-08010701-by-uauaua)
- Search for chromatic tenor packs other than MTG returned only MTG packs and VCSL. — [MTG tenor pack](https://freesound.org/people/MTG/packs/20247/)

### Inferences
- **totalaj alto F3–C#5: NEW, license appears usable, musically incomplete.** CC0, if the Freesound CC0 filter and the F3 snippet are right, allows shipping in a paid app with no attribution. The set covers only 21 semitones. If the labels are concert pitch, F3–C#5 is the middle of the alto, missing the low Db3–E3 and the high D5–A5. If the labels are written pitch, the sounding range is a major sixth lower and still not the full horn. Tuning to A=440 is not stated. One title/description mismatch means the labels need a pitch check before use. This is a supplement for alto, not a soprano source.
- **clruwe alto: NEW as a pack, NOT USABLE as reference notes.** CC BY 4.0 would allow commercial use with credit, but the uploader states that some notes are out of tune, the published listing is not fully chromatic, and the example note is only 1.5 seconds. That fails the “exactly in tune” requirement.
- **Soundchick2711: NOT USABLE.** NonCommercial, and the listed one-shots are not a documented chromatic scale. The NC finding rests on search snippets of the official sound pages, because the license badge did not survive the later page fetch.
- **Other CC0 Freesound alto fragments: NOT USABLE** as a note library. Single long tones or a middle C are not a chromatic set.
- **uauaua soprano CC0 clips: NOT USABLE** for chromatic reference notes. They are phrases and multiphonics. This finding is from secondary mirrors, not the Freesound pages.
- **No new soprano or tenor Freesound chromatic pack** was found beyond MTG.

### Gaps
- totalaj license was confirmed by Freesound’s CC0 search filter and by a search snippet of the F3 page. The license badge was missing from the fetched sound-page text, so the CC0 status should be re-read on the live sound page before shipping.
- totalaj tuning reference, written-versus-concert labeling, microphone, and dynamics were not stated on the pack or sound pages read.
- clruwe’s full pack inventory and whether every file is CC BY 4.0 were not checked sound by sound. The c4 page is CC BY 4.0.
- Freesound search is incomplete by nature. A chromatic soprano or tenor pack with an unusual title could have been missed.

## Soprano-specific open sets

### Takeaway
No new shippable soprano chromatic set was found. The soprano sources that remain usable are the already-covered Iowa MIS soprano and MTG/good-sounds soprano. Other soprano hits are incomplete, unlicensed, educational-only, phrases, or commercial.

### Cited Findings
- Iowa soprano: chromatic Ab3–E6, vibrato and non-vibrato, and the current official page lists pp, mf, and ff. Terms: “without restrictions.” — [Iowa soprano page](https://theremin.music.uiowa.edu/MISsopranosaxophone.html) — **ALREADY COVERED**
- MTG soprano single notes on Freesound, CC BY 3.0, tuning reference 442 Hz on the checked sound page. — [MTG 359692](https://freesound.org/people/MTG/sounds/359692/) — **ALREADY COVERED**
- CCRMA lists a partial soprano set, `SopranoSax-ff-*.wav`, with no license on the listing. — [CCRMA dsp2008 sax](https://ccrma.stanford.edu/workshops/dsp2008/sound-library/sax/) — **NOT USABLE**
- Eastman sflib has four soprano files only: `sax.sop.as5.wav`, `sax.sop.d5.wav`, `sax.sop.ds6.wav`, `sax.sop.fs5.wav`, and the repo has no license. — [sflib wind listing](https://api.github.com/repos/scottericpetersen/sflib/contents/wind) — **NOT USABLE**
- Cambridge mic-position files include soprano performances, educational/non-commercial, not chromatic notes. — [Cambridge sax page](https://cambridge-mt.com/rs2/lmp/saxophone-01/) — **NOT USABLE**
- IRCAM SOL / TinySOL / OrchideaSOL have alto sax only. — [TinySOL Zenodo](https://zenodo.org/records/3685367) — **NOT USABLE for soprano**
- sfzinstruments lists VG Soprano Saxophone as Commercial, 397 MB. — [sfzinstruments woodwinds](https://sfzinstruments.github.io/woodwinds/) — **NOT USABLE** as an open set
- Wikimedia `Reed phase.ogg` is a five-note soprano pattern from a composed piece, not a chromatic library. — [Commons Sounds of saxophones](https://commons.wikimedia.org/wiki/Category:Sounds_of_saxophones) — **NOT USABLE**
- Karoryfer’s free list has Bear Sax (baritone) and Weresax, and no soprano library. — [Karoryfer free samples](https://shop.karoryfer.com/pages/free-samples)

### Inferences
- For soprano, this search did not find a third open recorded chromatic set. Iowa remains the A=440-oriented university source; MTG remains the CC BY source, with the already-known 442 Hz reference.
- Written middle B on soprano sounding concert A4 still has to come from Iowa, MTG, a commissioned recording, or synthesis. None of the newly checked catalogs supplied that note under a shippable license.

### Gaps
- CCRMA soprano files were not downloaded, so their tuning and whether they duplicate another library are unknown. The missing license is enough to exclude them for now.
- No primary page was found for a CC0 chromatic soprano library from Karoryfer, Versilian, FreePats, or sfzinstruments.

## Karoryfer and other CC0 sax libraries besides Weresax and Bear Sax

### Takeaway
Karoryfer’s free catalog still has only two saxophones: Weresax and Bear Sax, both already covered, both stated as CC0. No Karoryfer soprano or tenor library was found. FreePats tenor sax is CC0 but is a repack of already-covered VCSL tenor samples. Versilian VCSL tenor and saxello remain the already-covered CC0 tenor source.

### Cited Findings
- Karoryfer free-samples page lists “Bear Sax: A baritone saxophone made in 1926 by Conn” and “Weresax: Tenor sax samples.” It says: “All our free sample libraries are under a Creative Commons Zero license. Older downloads may include a less permissive license, but we changed that and now they are all CC0.” — [Karoryfer free samples](https://shop.karoryfer.com/pages/free-samples)
- The dedicated Weresax page says the opposite about the horn: “we have sampled an alto saxophone” and “Seemingly an innocuous alto saxophone sample library, sampled chromatically across its standard range.” 256 24-bit WAV samples, 188 MB. — [Karoryfer Weresax](https://shop.karoryfer.com/pages/free-weresax)
- sfzinstruments woodwinds lists Weresax as “Alto saxophone sample library,” CC0-1.0, and Bear Sax as baritone, CC0-1.0. — [sfzinstruments woodwinds](https://sfzinstruments.github.io/woodwinds/)
- Weresax GitHub README: “It contains samples of an alto saxophone.” “This sample library is royalty-free for all commercial and non-commercial use.” The GitHub license field is CC0-1.0. — [karoryfer.weresax](https://github.com/sfzinstruments/karoryfer.weresax/) — **ALREADY COVERED**
- Bear Sax README: “samples of a 1926 Conn baritone saxophone,” with sustain, marcato, staccato, subtone, and growl. “Royalty-free for all commercial and non-commercial use.” — [karoryfer.bear-sax](https://github.com/sfzinstruments/karoryfer.bear-sax/) — **ALREADY COVERED**
- FreePats: “Tenor Saxophone,” version 2020-07-17, “Made with samples of the Versilian Community Sample Library,” “Published under the terms of the Creative Commons CC0 1.0 public domain dedication.” — [FreePats saxophone](https://freepats.zenvoid.org/Reed/saxophone.html)
- sample.cloud’s FreePats tenor mapping shows 23 zones and 46 samples, with zone roots that skip some semitones (for example G2–A2, then A#2–B2). That is a sampler map, not proof of a fully chromatic recording. — [sample.cloud FreePats tenor](https://sample.cloud/sounds/ast_01M90ZV1KPFR88E29ABFM2MDBA)
- VCSL winds pack lists tenor saxophone and saxello, CC0, and no soprano or alto. — [sample.cloud VCSL winds](https://sample.cloud/packs/vcsl-winds-organs) — **ALREADY COVERED**

### Inferences
- **Karoryfer: no NEW sax library.** Weresax and Bear Sax are already covered. The free-samples index currently calls Weresax “Tenor sax samples,” while the Weresax page, the GitHub README, and sfzinstruments call it alto. Treat the dedicated library pages as the horn identification, and treat the index line as a labeling error until the sample names are checked. sample.cloud maps Weresax files named `db2` onto MIDI note 49, which is consistent with alto written-pitch filenames mapped to concert pitch, but that mapping was not verified by listening.
- **FreePats tenor: ALREADY COVERED.** It is VCSL tenor, edited and looped, still CC0. It is not a new recording.
- **No new CC0 soprano or alto library** turned up beyond Weresax alto and the already-covered sets.

### Gaps
- Weresax sample filenames and concert pitch were not measured. The alto-versus-tenor conflict between Karoryfer’s two pages is unresolved by listening.
- Older Weresax downloads may still carry a pre-CC0 license, as Karoryfer’s own page warns. The current GitHub license is CC0.

## sfzinstruments, SampleSwap, Freesound, Internet Archive, Wikimedia: chromatic and shippable?

### Takeaway
The sfzinstruments woodwind list has no new open sax beyond the already-covered MTG, Weresax, and Bear Sax; the VG saxes are commercial. SampleSwap’s sax folder is phrases and stabs, and its own license page refuses to guarantee copyright clearance and asks users not to sell individual samples. Freesound’s new usable find is the partial totalaj alto set. Internet Archive and Wikimedia did not yield chromatic shippable notes.

### Cited Findings
- sfzinstruments woodwinds sax entries: Bear Sax CC0-1.0 baritone; MTG Solo Sax CC-BY-4.0, “Soprano, Alto, Tenor and Baritone,” 110 MB; VG Alto, VG Soprano, and VG Tenor marked Commercial; Weresax CC0-1.0 alto. No other sax library is listed. — [sfzinstruments woodwinds](https://sfzinstruments.github.io/woodwinds/)
- MTG Solo Sax GitHub README: built from Freesound packs 20251, 20239, 20247, and 20253; “24 bit, 48 kHz, Mono”; CC BY 4.0 on the SFZ work. — [MTG.SoloSax](https://github.com/sfzinstruments/MTG.SoloSax) — **ALREADY COVERED**
- SampleSwap folder “MELODIC SAMPLES / HORNS SAX TRUMPET BRASS” lists sax items named as melodies, stabs, a scale, and short gestures, for example `alto-sax-melody1.wav`, `sax_scale.wav`, `tenor-sax-ballady.wav`. The folder page says registration is required to download. — [SampleSwap horns folder](https://sampleswap.com/filebrowser-new.php?d=MELODIC+SAMPLES%2FHORNS+SAX+TRUMPET+BRASS%2F)
- SampleSwap license page, updated February 2021: contributors are asked to upload sounds they will “release into the public domain,” but “you do NOT have a guarantee that these sounds are free and clear of any copyright restrictions.” Redistribution: “Please do not sell copies of this collection, or individual samples within the collection.” — [SampleSwap license](https://sampleswap.org/SAMPLESWAP/%20%20LEGAL%20LICENSE%20INFO%20READ%20ME.html)
- Freesound findings are in the Freesound section above. MTG is already covered. totalaj is the new chromatic candidate.
- Internet Archive and Wikimedia findings are in the catalog section above. No chromatic note set was found.
- Philharmonia, already covered, still states: “You are free to use these samples as you wish, including releasing them as part of a commercial work. The only restriction is that they must not be sold or made available ‘as is’ (i.e. as samples or as a sampler instrument).” The woodwind download is offered as a set; the page does not name the sax type. — [Philharmonia sound samples](https://philharmonia.co.uk/resources/sound-samples/) — **ALREADY COVERED / NOT USABLE** for shipping raw notes

### Inferences
- **sfzinstruments: no NEW open sax.** VG libraries are commercial and were not evaluated for an app license.
- **SampleSwap: NOT USABLE.** The files on the public folder listing are phrases, not chromatic single notes; downloads require registration; the site gives no copyright warranty; and it asks users not to sell individual samples. Shipping notes inside a paid app would be selling or distributing those samples.
- **Freesound non-MTG: one partial NEW alto set (totalaj), otherwise no chromatic shippable soprano or tenor pack.**
- **Internet Archive and Wikimedia: no chromatic shippable sax notes found.**

### Gaps
- SampleSwap’s folder listing may be incomplete, and registration was not used, so a chromatic pack behind the login cannot be ruled out. The license page is enough to exclude the collection for a paid app even if such a pack exists.
- VG saxophone EULAs were not read. They are commercial and outside the free/open scope unless a vendor later grants an app license.
- sample.cloud is a secondary host. Its license labels were used only as pointers back to MTG, VCSL, TinySOL, Weresax, Bear Sax, and FreePats.
