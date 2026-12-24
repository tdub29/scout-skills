---
name: speech-fluency-measurement
description: "Valid speech delivery metrics from ASR word timestamps and audio"
---

# Speech fluency measurement

One concern: turning word timestamps plus audio into delivery numbers that mean what the literature says they mean. Use it when building, tuning or auditing a speech grader (orator in `speech-grading/`), or when someone asks whether a pace, pause, filler or pitch number is "good".

For listener-outcome evidence and grading decisions, read
[speech-delivery-evidence](../speech-delivery-evidence/SKILL.md). The 2026-11-17
corrections below distinguish measurement conventions from validated quality bands.

Evidence grades: **Strong** = meta-analysis or several concordant studies. **Moderate** = one solid empirical study or benchmark. **Weak** = secondary citation, small or single-domain study. **Judgement** = my own reasoning, no direct source. Source keys point to `references/sources.md`.

## 1. Define the measures before you threshold them

- **Speech rate** = units over total time, pauses included. **Articulation rate** = syllables over phonation time, with silent pauses at or above the pause threshold removed. They answer different questions; never report one under the other's name. [S4 de Jong & Wempe 2009; S1 de Jong & Bosker 2013] Moderate.
- Use **syllables**, not words, for articulation rate. Words vary in length, so WPM confounds vocabulary with tempo. Count syllables from the transcript (dictionary or rule count) when you have one; the intensity-peak plus voicing method of de Jong & Wempe is the validated audio-only fallback. An onset-strength peak count is not that method and is unvalidated. [S4] Moderate; the onset-peak point is Judgement.
- Phonation time = total time minus silent pauses at or above the threshold. Do not subtract every inter-word gap; gaps under the threshold are part of articulation. [S1, S4] Moderate.
- The three fluency families are **speed**, **breakdown** (silent and filled pauses) and **repair**. In L2 studies, perceived fluency correlated with speed and pause frequency (absolute r about .59 to .62), pause duration (about .46), repairs (about .20), and composites (about .72 to .76). [S2 Suzuki, Kormos & Uchihara 2021, meta-analysis of 22 studies] Strong for associations in those samples. Marginal correlations do not identify score weights, incremental validity or universal cutoffs.

## 2. Silent pauses

- **Minimum silent pause: 200 to 300 ms window.** On hand-measured pauses inside AS-units, 250 to 300 ms maximised the link between pause counts and L2 proficiency (vocabulary); for perceived-fluency ratings no optimum appeared, and above 300 ms counts become confounded with pause duration. [S1] Weak (single study, funded by Pearson Language Testing, a test vendor). An independent 2025 study found 200 ms best for monologue (proficiency and perceived fluency) and for dialogue proficiency, 350 ms for dialogue perceived fluency. [S3] Moderate. S3 supports the window, not 250 ms over 200 ms; picking 250 on ASR timestamps is Judgement (see section 5).
- Pause durations are trimodal: brief under 200 ms, medium 200 to 1000 ms, long over 1000 ms, and long pauses appear only in spontaneous speech. Thresholds can create false differences between styles or speakers. [S5 Campione & Véronis 2002, about 6000 pauses, 5 languages] Moderate.
- Pause durations are skewed: summarise with the median or mean of log duration, never a raw mean or ANOVA on raw ms. [S5; S1 uses mean log duration] Moderate.
- **Location matters more than count.** Within-clause silent pause rate had the strongest correlation with L2 fluency ratings (Experiment 1), and manipulating location changed ratings for L1 and L2 speech. [S6 Kahng 2018 (online 2017)] Moderate. Learners differ from native speakers chiefly by pausing mid-clause rather than at clause ends. [S7 Tavakoli 2011] Moderate.
- Mid-clause means **inside a clause** (or AS-unit), not "not at a sentence end". A pause at a clause boundary inside a long sentence is an end-clause pause. Sentence punctuation from ASR is a poor proxy. [S6, S7 define by clause] Moderate; the ASR-punctuation point is Judgement.
- Two Dutch phonetic-manipulation experiments found similar effects of pause and speed changes on native and non-native fluency ratings. [S8 Bosker et al. 2014] Moderate for those experiments; this does not validate one rubric across languages, tasks, populations or listener outcomes.
- Fluency measures partly reflect a personal speaking style carried over from the L1, not only skill; correcting for L1 behaviour helped most for syllable duration. When scoring someone's improvement, compare with their own baseline, not a population norm. [S9 de Jong et al. 2015] Moderate for the style effect; the baseline rule is Judgement.

## 3. Multi-speaker audio: gaps between turns are not pauses

- Turn-transition gaps are a different phenomenon: across 10 languages, polar-question response means fell within about 250 ms on either side of the cross-language mean of 208 ms. These are response distributions, not optimal meeting gaps. [S10 Stivers et al. 2009] Strong descriptive evidence for that action type.
- Rule: diarize first, zero the gap at every turn start, and compute pace only over the target speaker's own turn spans. Long inter-turn latencies carry social meaning (perceived knowledge, confidence) but belong to a separate "response latency" metric, never the pause count. [S10; S11 2023 Languages study on inter-turn pauses] Moderate.

## 4. Filled pauses (um, uh)

- um and uh behave like words: speakers use uh for a short coming delay and um for a longer one. [S12 Clark & Fox Tree 2002] Strong (large corpora, highly cited). Hearing uh helped listeners recognise the next word; um had neither a helpful nor a harmful effect. [S13 Fox Tree 2001] Moderate.
- Natural conversation carries fillers routinely; disfluency rises with planning difficulty, and fillers pattern differently from repeats and restarts. [S14 Bortfeld et al. 2001] Moderate. Secondary sources cite overall disfluency rates of roughly 2 to 6 per 100 words. [S14 via secondary] Weak.
- Listeners are highly sensitive to hesitations, but there is little evidence fillers are intentionally produced. [S15 Corley & Stewart 2008, review] Moderate.
- Do not treat every filler as a fault. L2 fluency associations do not establish a universal filler penalty. [S2] Christenfeld (1995) directly manipulated filled pauses: listener judgments depended on comparison and task, and filled versus equal-duration silent pauses did not differ significantly in eloquence. See [listener-outcome evidence A14](../speech-delivery-evidence/references/acoustics.md). Flagging clusters or locations is an unvalidated detector choice, not a demonstrated quality boundary.
- **Vanilla Whisper drops fillers.** Its intended transcription style removes them. [S16, citing prior work; S17] Moderate. On AMI, Whisper large-v2's insertion error rate (IER, which counts omitted words of any kind, not fillers alone) was 11.77 vs 2.26 for the authors' own verbatim fine-tune. [S16 CrisperWhisper 2024] Weak (developer benchmark of its own model). Explicit, acoustically precise filler labels cut fine-tuned Whisper WER on L2 speech by 11.3% relative. [S17 2025] Moderate. A filler rate from stock Whisper or faster-whisper is a **lower bound**; say so in the report or use a verbatim model.

## 5. ASR timestamp accuracy and what it does to pauses

- Whisper has no native word timestamps; DTW over cross-attention attaches the leading space, so pauses get folded into the next word's timing. [S16] Moderate. A 2026 benchmark reports Whisper words timed about 150 ms early. [S18 FA-Bench] Weak (abstract only, preprint).
- WhisperX (VAD plus phoneme forced alignment) improves this but still trails a classic aligner: word boundaries within 50 ms were 82.4% for WhisperX vs 89.4% for MFA on TIMIT, and 67.4% vs 84.9% on conversational Buckeye; median shift about 24 to 30 ms vs about 13 ms. Scored only on words WhisperX recognised correctly, so real ASR output does worse. [S19 Rousso et al. 2024; S20 WhisperX] Moderate.
- Consequence: ASR boundary errors can change pause classification near any floor. A **250 ms** floor is a measurement convention, not a universally validated correction for ASR. Validate alignment and pause labels for the recording/task; forced alignment can reduce errors but does not guarantee a valid 200 or 250 ms decision. Judgement built on S1, S16, S19; [meta-analytic threshold comparison A07](../speech-delivery-evidence/references/acoustics.md).
- Word durations from ASR inflate phonation time when pauses are absorbed into words, which deflates articulation rate. Recompute phonation from an energy or VAD mask when audio exists. Judgement built on S16.

## 6. Pitch variation (F0)

- Express F0 variation as **SD in semitones** relative to the speaker's median. Listeners equate F0 excursions in semitones across male and female voices for liveliness, as long as voice register does not vary. [S21 Traunmüller & Eriksson 1994] Moderate.
- Reference SDs by liveliness class (European languages): low 2.1, moderate 2.8, high 4.0, very high 4.8 semitones. [S21, a "rough overview" of ten studies, classes assigned by the authors from discourse type, not listener ratings] Weak. Use them as anchors, not validated cut-offs.
- Larger F0 range raised perceived charisma in entrepreneurial speeches. [S22 Niebuhr et al. 2018] Weak (12 speakers). F0 SD in semitones is a usable training target: visual feedback on it raised presenters' pitch variation, and gains persisted. [S23 Hincks & Edlund 2009] Weak (14 students). Reduced F0 variation was the best single acoustic separator of early Parkinson's from healthy speech. [S24 Rusz et al. 2011] Moderate; it shows the measure is sensitive, not where "monotone" starts for healthy talkers.
- Praat's legacy `To Pitch (ac)` (what parselmouth's `to_pitch()` runs) defaults to floor 75 Hz, ceiling 600 Hz. Since 2023 the manual's standard is filtered autocorrelation at 50 to 800 Hz, and it suggests 50 to 600 Hz for low voices and 100 to 800 Hz for high ones, noting 50 to 800 may work for all. Octave errors inflate SD, so use a speaker-fitted range or filtered autocorrelation and drop octave jumps before the SD. [S25 Praat manual] Strong for the defaults; the octave-error step is Judgement.

## 7. Energy dynamics

- No validated listener-rated threshold for loudness variation was found. Treat any energy cut-off as Judgement and keep its weight low.
- Compute energy variation on **voiced frames only**, in dB. A coefficient of variation over all frames inside a speaker's span mostly measures how much silence the span contains, so it double-counts pauses. Judgement.

## 8. Speech rate norms

- Recommended radio news rate is 160 to 180 WPM; BBC fell inside it, Italian and Spanish bulletins ran faster with fewer pauses. [S26 Rodero 2012] Weak (single medium, recommendations from handbooks).
- Tauroza & Allison (1990) put the normal British English range at about 130 to 220 WPM across radio, lectures, interviews and conversation, with prepared, uninterrupted speech slower. [S27 via secondary] Weak. A 2021 corpus put contemporary British English near 198 WPM. [S28] Weak.
- Rate norms depend on genre. A single fixed "ideal" band is Judgement. The descriptive studies above do not justify moving an ideal presentation boundary to 180 WPM. Report compatible speech and articulation measures; use the [genre transfer table](../speech-delivery-evidence/references/acoustics.md) before making a listener-outcome claim.

## Checklist before shipping a fluency number

1. Declare the pause floor and alignment method; 200 to 300 ms conventions are not universal ASR-valid quality cutoffs.
2. Pauses classified mid-clause vs clause-end by clause, not by sentence punctuation.
3. Turn gaps excluded; pace computed over the target speaker's turns only.
4. Articulation rate = syllables over (total time minus pauses at threshold).
5. Filler rate labelled a lower bound when the ASR is not verbatim.
6. F0 SD in semitones with a speaker-fitted pitch range; energy on voiced frames.
7. Do not derive score weights from marginal fluency correlations; report any unvalidated rubric as heuristic.
8. Every threshold in the report names its source or says Judgement.

## Anti-patterns

- Calling words over summed word durations "articulation rate".
- Counting gaps between speakers as hesitation.
- Penalising each um equally regardless of position.
- Mean of raw pause durations.
- Treating a stock-Whisper filler count as complete.
- One WPM band for every genre.
