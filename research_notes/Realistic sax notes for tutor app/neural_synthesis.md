# Neural / AI methods for generating realistic saxophone notes (state as of Dec 2026)

Scope: neural and generative-AI ways to make single, in-tune soprano (later alto/tenor) sax reference notes for an ear-training app, with later control of dynamics, articulation, vibrato, style and brightness. Sampling and physical modelling (e.g. SWAM) belong to other researchers. These notes cover only neural/AI routes.

## 1. DDSP (Google Magenta): DDSP-VST, Tone Transfer, pretrained sax models

### Takeaway
DDSP is the most usable neural route for one clean, in-tune note. The synth is driven by an explicit f0 curve plus a loudness curve, so pitch is exact by construction, and dynamics or vibrato are just curve shapes. The catch is maintenance: Magenta's repos are archived. The pretrained sax models are generic "saxophone" (URMP data, mostly alto/tenor-ish), not soprano, and their dataset licence is unclear. Known weaknesses are note onsets and endings and a slightly synthetic timbre.

### Cited Findings
- Magenta archived the DDSP-VST repo (VST3/AU plugin plus desktop app, JUCE) on 9 Oct 2024; it is read-only now. Code is Apache-2.0. Its `repo-init.sh` downloads models, but the README doesn't list which ones. — [GitHub magenta/ddsp-vst](https://github.com/magenta/ddsp-vst)
- DDSP-VST runs on macOS and Windows. Magenta says you can train your own model "with as little as a couple minutes of audio" in its free web trainer. — [Magenta DDSP-VST page](https://magenta.tensorflow.org/ddsp-vst)
- Tone Transfer ran an early DDSP build in tensorflow.js, fully in the browser, used SPICE for pitch extraction, and offered saxophone among its targets. — [Tone Transfer paper (Google Research)](https://research.google/pubs/pub50554); [Magenta Tone Transfer](https://magenta.tensorflow.org/tone-transfer)
- TensorFlow's "Sounds of India" post describes running DDSP on-device with TF.js: WebGL is the most optimised backend, WASM works on low-end phones, and some kernels were rewritten as WebGL shaders. It also mentions training a DDSP model "on 15 minutes of a target saxophone." — [TensorFlow blog](https://blog.tensorflow.org/2020/08/creating-sounds-of-india-with-tensorflow.html)
- There are community pretrained saxophone DDSP models:
  - Cycling74 `ml-ddsp` (Max externals, MIT code) ships cello, double bass, flute, **saxophone**, trumpet and violin as TorchScript, trained on URMP monophonic recordings. Buffer size 128–512 works best, max 1024. Tested only on Mac Intel and M1 via Rosetta. No separate licence is stated for the model weights. — [GitHub Cycling74/ml-ddsp](https://github.com/Cycling74/ml-ddsp)
  - ACIDS `ddsp_pytorch` lists a saxophone model download and runs on CPU. — [GitHub acids-ircam/ddsp_pytorch](https://www.github.com/acids-ircam/ddsp_pytorch)
  - A MATLAB real-time plugin takes its flute, violin, trumpet and saxophone weights from the Tone Transfer demo notebook. — [MathWorks File Exchange](https://www.mathworks.com/matlabcentral/fileexchange/92583-real-time-ddsp-timbre-transfer-in-matlab)
- Quality, from user reports:
  - An incompetech reviewer called the Tone Transfer sax output among the most realistic sax sounds available, but noted the example goes below the instrument's real range at times. — [incompetech review](https://incompetech.com/wordpress/?p=2628)
  - A 2023 paper says the original Tone Transfer models "struggle with note beginnings and endings," which hurts articulation and phrasing, and proposes "Envelope Learning" to fix it. — [arXiv 2310.04811](https://arxiv.org/html/2310.04811v1)
  - A 2021 real-time DDSP plugin paper (MATLAB/JUCE) reported timbre-transfer quality issues. Its user test had only 7 participants and judged the interface, not the audio. — [arXiv 2103.07220](https://arxiv.org/abs/2103.07220v1)
- That 2021 paper also says most such techniques, DDSP included, "are generally not applicable in real-time constraints" without extra engineering. — [arXiv 2103.07220 PDF](https://arxiv.org/pdf/2103.07220.pdf)

### Inferences
- For ear training, DDSP's big advantage is that pitch is an *input*. A constant f0 of 493.88 Hz (A=440, concert B4) gives a perfectly in-tune note, whatever the timbre's flaws. Vibrato is a sinusoid added to f0. Swells and diminuendos are loudness-curve shapes. All of this works offline in Python with no real-time engineering.
- Soprano realism is the weak point. No soprano-specific DDSP model was found. A generic URMP "saxophone" model played at soprano pitches will probably not sound like a soprano. You would need to train your own on 10–20 min of licensed soprano recordings (the trainer accepts minutes of audio). The archived codebase means pinning old TF/Python versions.
- Weak attacks and releases matter less for a sustained reference tone than for phrases, but they would hurt any later "articulation" feature.

### Gaps
- No public list of the models DDSP-VST bundles, so it's unconfirmed whether a sax is among them.
- Licence of the URMP dataset, and therefore of the URMP-trained sax weights, wasn't confirmed. Check before any commercial use.
- No ONNX export of DDSP sax models found. No blind listening test comparing DDSP sax with sampled sax found.

## 2. MIDI-DDSP and other neural MIDI-to-audio / expressive performance models

### Takeaway
MIDI-DDSP is the only open model found that offers note-level expression knobs (vibrato, brightness, attack, volume shape) *and* ships a pretrained saxophone, under Apache-2.0. It is archived (Feb 2024), stuck on Python 3.8 / TF 2.7, and trained on the small URMP set, so expect "good research demo" quality, not sample-library quality. Newer MIDI-to-audio research (2024–2025) mostly targets piano or multi-instrument mixes. Nothing found was a better open solo-sax renderer.

### Cited Findings
- MIDI-DDSP is a hierarchical model: notes, then per-note expression, then DDSP synthesis parameters, then audio. It infers timbre, vibrato, dynamics and articulation. — [arXiv 2112.09312](https://arxiv.org/abs/2112.09312v2); [project page](https://midi-ddsp.github.io)
- Pretrained instruments are violin, viola, cello, double bass, flute, oboe, clarinet, **saxophone**, bassoon, trumpet, horn, trombone and tuba (URMP). Licence Apache-2.0. Install is `pip install midi-ddsp` on Python 3.8 with TF 2.7, and it "cannot be installed on M1 Macbook." Training takes about 18 h on one RTX 8000 and needs 24 GB+ GPU memory. Repo archived 1 Feb 2024. The Hugging Face demo no longer works. The codebase can't train on arbitrary datasets. — [GitHub magenta/midi-ddsp](https://github.com/magenta/midi-ddsp)
- The six per-note controls are `volume`, `vol_fluc`, `vibrato`, `brightness`, `attack`, `vol_peak_pos`. The older PyPI 0.1.1 names them `amplitude_mean`, `amplitude_std`, `vibrato_extend`, `brightness`, `attack_level`, `amplitudes_max_pos`. — [GitHub README](https://github.com/magenta/midi-ddsp); [PyPI 0.1.1](https://pypi.org/project/midi-ddsp/0.1.1)
- The demo page has low/high examples for vibrato and brightness (demos, not verified results). — [MIDI-DDSP note expression demo](https://midi-ddsp.github.io/note_expression_control.html)
- A violin study built on MIDI-DDSP tuned brightness by ear and notes that the controls interact with fingering and string choice, so they're coarse in practice. — [arXiv 2406.18089](https://arxiv.org/html/2406.18089v1)
- Newer MIDI-to-audio work:
  - MIDI-VALLE (July 2025, neural codec LM) is evaluated on piano. — [arXiv 2507.08530](https://arxiv.org/abs/2507.08530v1)
  - CoSaRef (2024) does annotation-free MIDI-to-audio through concatenative synthesis plus generative refinement. — [arXiv 2410.16785](https://arxiv.org/pdf/2410.16785)
  - Spectrogram Diffusion (2022) does multi-instrument MIDI-to-audio. — [arXiv 2206.05408](https://arxiv.org/pdf/2206.05408)
  - PULSE-IT (ISMIR 2025 LBD) is lightweight, expressive wind synthesis (vibrato, slurs, growl), but it is pulse-table DSP, not neural. — [ISMIR 2025 LBD](https://ismir2025program.ismir.net/lbd_403.html); [PDF](https://audiolabs-erlangen.com/content/05_fau/assistant/00_balke/01_publications/2025_DittmarZBSM_PulseIt_ISMIR-LBD.pdf)

### Inferences
- MIDI-DDSP maps neatly onto the app's planned features: soft/loud means `volume`, vibrato on/off means `vibrato`, dark/bright means `brightness`, and articulation means `attack`. It's a good way to *prototype* the parameter space offline, maybe in a Docker container with old TF. The timbre is a generic URMP sax, not a soprano.
- Diffusion vocoders (DiffWave), NSF and WaveNet are building blocks, not products. No pretrained, released sax model of these kinds was found. Using them means training your own model, which isn't realistic for a solo developer.

### Gaps
- No published listening-test numbers for MIDI-DDSP's *saxophone* specifically.
- The Caspe/McPherson/Sandler WASPAA 2025 paper on non-keyboard neural synthesis couldn't be checked in full. — [WASPAA 2025 PDF](https://www.waspaa.com/waspaa25/proceedings/WASPAA2025-290.pdf)

## 3. RAVE (IRCAM) and nn~

### Takeaway
RAVE is a real-time neural timbre-transfer/autoencoder system. It's good for creative sound design, but a poor fit for exact reference pitches, because it has no explicit f0 input; pitch comes from the input audio or the latent. There is a community **soprano** sax RAVE model, but it is CC-BY-NC.

### Cited Findings
- RAVE models export to TorchScript, with a streaming option, and load into nn~ (Max/MSP, Pure Data) for real-time use. — [GitHub acids-ircam/RAVE](https://github.com/acids-ircam/RAVE)
- The Intelligent Instruments Lab on Hugging Face hosts `sax_soprano_franziskaschroeder_b2048_r48000_z20.ts`, trained on a soprano sax improvisation dataset by Franziska Schroeder. It's a modified RAVE v1 (48 kHz, block 2048, 20 latent dims) exported for nn~ streaming. Licence **cc-by-nc-4.0**. — [HF Intelligent-Instruments-Lab/rave-models](https://huggingface.co/Intelligent-Instruments-Lab/rave-models)
- An SMC 2024 paper analyses tenor saxophone in RAVE models. — [SMC 2024 paper](https://smcnetwork.org/smc2024/papers/SMC2024_paper_id91.pdf)

### Inferences
- To get an exact B4 out of RAVE you'd feed in a B4 from some other source (a sine or a sampled note) and hope the pitch survives. Autoencoders often drift or add noise, so the result needs checking with a pitch tracker. The NC licence rules out a commercial app.

### Gaps
- No pitch-accuracy measurements for RAVE sax models found.

## 4. Commercial AI instrument renderers (ACE Studio, Kits.ai, Neutone, others)

### Takeaway
ACE Studio 2.x has an MIDI-driven "AI Saxophone" built from recordings of real players, with articulation controls, and says its instruments are royalty-free. It's the most promising commercial neural renderer for pre-rendering notes offline. Kits.ai has a "Solo Saxophone" audio-to-instrument conversion model. Neutone FX is a free host for real-time timbre-transfer models; no confirmed sax model was found. Shipping rendered *isolated notes* inside a sound-playing app is close to redistributing a sample library, and that case is rarely covered explicitly by "royalty-free for your music" terms.

### Cited Findings
- ACE Studio's AI instruments create "realistic performances from MIDI." One product is "AI Saxophone"; no soprano/alto/tenor variants are listed on the page. Articulations are adjustable. The page says all its AI instruments are "fully licensed and 100% royalty-free for your projects." — [ACE Studio AI instruments](https://acestudio.ai/ai-instruments/)
- Release coverage credits the saxophone source recordings to Bob Magnuson and Carlo Alfonso. The instruments run inside a DAW through the ACE Bridge plugin. ACE's docs call 2.0 "in beta." — [Bedroom Producers Blog](https://bedroomproducersblog.com/2025/12/18/ace-studio/); [ACE docs instrument library](https://docs.acestudio.ai/ai-instruments)
- Reviews are mixed. MusicTech: "the virtual instruments, however, are less impressive." Mixdown: they handle complex phrasing "convincingly so in ensemble mode." — [MusicTech review](https://musictech.com/reviews/digital-audio-workstations/ace-studio-2-review/); [Mixdown review](https://mixdownmag.com.au/reviews/review-ace-studio-2-0/)
- ACE's license page (Korean version) says ACE claims no copyright in user outputs, and outputs may be used commercially unless a specific model, voice or instrument is marked otherwise. — [ACE docs license and copyright](https://docs.acestudio.ai/product-wiki-ko/appendix/license-and-copyright); [ACE support: credit and commercial license](https://support.acestudio.ai/article/47-4-credit-and-commercial-license)
- Kits.ai has a "Solo Saxophone" AI instrument (converts input audio to sax), described as having "reed sounds and breaths." It has semitone-shift pre/post settings. No sax-specific commercial-licence statement was found. — [Kits.ai Solo Saxophone](https://kits.ai/ai-instruments/solo-saxophone); [Kits blog June 2024](https://kits.ai/blog/new-instrument-models-02)
- Neutone FX is a free plugin hosting real-time AI models, mostly timbre transfer. Neutone Morpho is its paid tone-morphing successor. No dedicated sax model was confirmed in the library. — [Qosmo tips](https://qosmo.notion.site/Tips-946e809a8bd54672aa2177be055b70b1); [Neutone Morpho](https://neutone-ai.pages.dev/morpho); [KVR Morpho](https://www.kvraudio.com/product/neutone-morpho-by-neutone)

### Inferences
- ACE Studio: you could write MIDI for every note × dynamic × articulation, render once, and ship the audio. Before shipping, email ACE to confirm that distributing isolated rendered notes inside an app is allowed; "royalty-free for your projects" plausibly means songs. The single generic "saxophone" voice may not be a soprano.
- Kits.ai and Neutone need input audio: you'd sing or play the note and convert it. Pitch then depends on the input and the model, so it has to be checked with a tuner.
- Synplant and Synthesizer V: no sax-relevant neural instrument found (SynthV is a vocal synth). Not researched further.

### Gaps
- ACE Studio's sax pitch range, which sax types it covers, and its price tier weren't confirmed. The English ToS wording on redistributing audio isn't confirmed.
- No user reports (Reddit/KVR) specifically judging the ACE sax were found.

## 5. Text-to-audio / music models (Stable Audio Open, MusicGen, Suno/Udio, ElevenLabs SFX)

### Takeaway
These models are unsuitable for reference tones. They have no exact pitch control, and documented tonal accuracy is poor. MusicGen weights are non-commercial. At most they could make a mood clip or a background demo, never an ear-training reference.

### Cited Findings
- Stable Audio Open 1.0: up to 47 s of 44.1 kHz stereo. Trained on about 486k Freesound/FMA recordings (CC0, CC-BY, CC Sampling+). The model card says it is better at sound effects and field recordings than at music. Licence: Stability AI Community License, with commercial terms at stability.ai/license. — [HF stable-audio-open-1.0](https://huggingface.co/stabilityai/stable-audio-open-1.0)
- Stability's research post says the Community License allows commercial use for entities under $1M annual revenue. Earlier TechCrunch coverage said commercial use was prohibited, so the terms changed over time. — [Stability research post](https://stability.ai/news/stable-audio-open-research-paper); [TechCrunch](https://techcrunch.com/2024/06/05/stability-ai-releases-a-sound-generator)
- A fine-tune of SAO measured key/scale accuracy at 0.21 for base SAO and 0.26 for the fine-tune. The authors call weak tonal accuracy "expected" because the model works on latent audio, not explicit notes. — [HF SAO-Instrumental-Finetune](https://huggingface.co/santifiorino/SAO-Instrumental-Finetune)
- MusicGen code is MIT, weights CC-BY-NC 4.0. The melody conditioning uses a 12-bin octave-invariant chroma, and the paper admits there is no fine-grained control over how closely the output follows the conditioning. — [MusicGen model card](https://facebookresearch.github.io/audiocraft/model_cards/MUSICGEN_MODEL_CARD.html); [arXiv 2306.05284](https://arxiv.org/pdf/2306.05284)
- ElevenLabs sound effects are royalty-free for commercial use on paid plans; the free plan needs attribution. Outputs may not be used to build competing products. Some tiers are "personal use only." — [ElevenLabs musical SFX](https://elevenlabs.io/sound-effects/musical); [ElevenLabs SFX terms](https://elevenlabs.io/sound-effects-terms)

### Inferences
- A text prompt like "soprano saxophone sustained B4" can't guarantee B4, let alone A=440 tuning or the octave (chroma is octave-invariant). Each output would need pitch-tracking, re-tuning and hand curation, at which point a recorded or sampled note is simpler.
- Suno and Udio generate full songs, so they're even less suited to isolated notes.

### Gaps
- No published single-note pitch-accuracy test for any text-to-audio model with sax prompts.
- Suno/Udio output terms not researched; they're irrelevant given the pitch problem.

## 6. Practical comparison and recommendation (pre-render vs runtime)

### Takeaway
Pre-render a curated note library offline and ship compressed audio. Whatever the source (samples, physical modelling, DDSP, MIDI-DDSP or ACE Studio), check every file with a pitch tracker against A=440 and re-tune it if needed. Generating at runtime adds latency, model size, platform and maintenance risk (the Magenta stack is archived), and pitch-drift risk. For a small set of notes × dynamics × articulations it gains nothing.

### Cited Findings (supporting facts already cited above)
- Pitch control:
  - DDSP and MIDI-DDSP take f0 explicitly, so pitch is exact. — [MIDI-DDSP](https://github.com/magenta/midi-ddsp); [Magenta DDSP-VST](https://magenta.tensorflow.org/ddsp-vst)
  - Text-to-audio has weak tonal accuracy. — [SAO finetune](https://huggingface.co/santifiorino/SAO-Instrumental-Finetune)
  - MusicGen chroma is octave-invariant. — [arXiv 2306.05284](https://arxiv.org/pdf/2306.05284)
- Real-time DDSP needs careful engineering: buffers of 128–512 in Max, and WebGL/WASM kernel work in TF.js. — [ml-ddsp](https://github.com/Cycling74/ml-ddsp); [TF blog](https://blog.tensorflow.org/2020/08/creating-sounds-of-india-with-tensorflow.html)
- Licences:
  - Apache-2.0 (DDSP/MIDI-DDSP code).
  - CC-BY-NC (RAVE soprano model, MusicGen weights).
  - Stability Community License (SAO).
  - ACE royalty-free (wording aimed at music projects). — sources above

Comparison:

| Method | Realism (sax) | Pitch accuracy | Expression control | Licence for an app | Effort |
|---|---|---|---|---|---|
| DDSP (pretrained URMP sax) | Medium, generic sax, weak onsets | Exact (f0 input) | Loudness/f0 curves = dynamics, vibrato | Code Apache-2.0; URMP weights unclear | Medium (archived stack) |
| DDSP trained on own soprano recordings | Medium-good if data is good | Exact | Same | Yours if the recordings are licensed | Medium-high |
| MIDI-DDSP | Medium (research demo) | Exact-ish (generated f0 around MIDI note) | Best: vibrato, brightness, attack, volume | Apache-2.0; URMP data caveat | Medium (Py3.8/TF2.7) |
| RAVE soprano model | Variable | Not controlled | Latent only | CC-BY-NC, so no | High |
| ACE Studio AI Sax | Claimed good; reviews mixed | MIDI-driven; verify | Articulations | Royalty-free; confirm redistribution | Low (paid app) |
| Kits.ai / Neutone | Variable | Depends on input | Input-driven | Check terms | Low-medium |
| Stable Audio / MusicGen / Suno / ElevenLabs | Variable | Poor / not controllable | Text only | Mixed; MusicGen NC | Low effort, unusable for reference |

### Inferences
- Recommendation for the MVP: ship pre-rendered files, e.g. OGG/AAC at 44.1 or 48 kHz. Soprano written range is about 32 notes × 3 dynamics × 2 vibrato settings, around 200 short files, a few MB. A runtime model would be tens of MB, with platform-specific inference work and an archived TF dependency.
- If going neural, the best route is MIDI-DDSP or DDSP *offline*, because exact f0 and expression knobs map directly onto the roadmap (soft/loud, vibrato, dark/bright, attack). Expect a recognisably synthetic sax. For realism, real recorded or sampled soprano notes (other researchers' scope) will likely beat today's open neural models.
- A hybrid could work: record or license real soprano notes, then use DDSP trained on them only to make the variants (vibrato depth, swells) that weren't recorded.
- Always run an automated check (e.g. librosa pyin, already in the user's `.venv-demucs`) so every shipped note's median f0 sits within about ±5 cents of its A=440 target.

### Gaps
- No 2025–2026 open model was found that clearly beats DDSP/MIDI-DDSP for solo sax. The field seems to have shifted to song-level generators and piano MIDI-to-audio. This is an absence of findings, not proof.
- No head-to-head blind test of neural sax vs sample libraries vs SWAM found.
