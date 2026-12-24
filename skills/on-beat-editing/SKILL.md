---
name: on-beat-editing
description: Sync cuts, type changes, panel reveals, and actions to audible accents in an edited music track. Diagnose edits that feel off-beat and verify rendered picture against the actual mix.
---

# On-beat editing

Use the soundtrack in the delivered edit. A streaming copy, a BPM grid, or a list of every onset can locate candidates. The intended audible gesture determines the edit.

1. Decode the actual mix and establish its program clock. If using a clean music copy to locate hits, measure its offset in at least two windows of the mix. Recheck after audio edits or remuxing.
2. Audition a short loop at normal speed. Name the selected kick, snare, note, phrase turn, sung word, or rest for each visible change. Separate the selected hits from subsidiary notes. A low-band envelope can expose kick attacks when the full-band waveform is dominated by other instruments. Compare bands and inspect the beginning of the attack before its later amplitude peak.
3. Record the selected cue times individually. Quantize each to the closest displayed frame, or record an intentional lead or lag. If the request is one flip per pulse, map exactly one visible flip to each selected pulse and hold the state between them. Keep the cut, reveal, and graphic as independent events when they serve different hits.
4. Make a short proof with the actual mix. Decode the frame before each change and the first frame where it is visible. For dissolves and fades, specify whether the requested anchor is the start, midpoint, or finish. Compare the observed sequence with the selected hits for omissions and extras.
5. Review the proof at normal speed before extending it, then check the exported picture and audio again. A timestamp receipt establishes alignment, while a visual change and the audible hit establish the perceived effect. State when listening was unavailable.

## Local tools

The helper uses FFmpeg, ffprobe, NumPy, and SciPy. Analyze a bounded passage with the band that contains the intended sound. Inspect the waveform or audition before adopting the hypotheses.

```sh
python scripts/beat_evidence.py scan mix.mp4 --start 0 --length 8 --band 44 150
python scripts/beat_evidence.py audit export.mp4 cues.json
```

`scan` emits possible attacks, peaks and strengths in program seconds. Adjust the band, gap and prominence for the passage. The scan compensates for audio timestamp gaps of 5 ms or more. `audit` maps **observed zero-based displayed frame numbers** to the exported presentation timestamps. Its input is a JSON list such as `[{"label":"kick and type flip","audio_seconds":"0.628","frame":19}]`. The default tolerance is half the distance to the neighboring frame on the side of the cue. For an intentional offset use `offset_seconds` on that row. `audit` checks the clock, so retain decoded frame evidence for what actually changed. Run it for each target export.

## Photo montage to a track

A request like "find 80 photos, show 8 a second, cut to this track" is a fixed-rate montage. Run `scan` on the track first, then let the strongest accents move the nearest cut, so the fixed rate bends to the music. When the user wants to keep editing in DaVinci Resolve or Premiere, deliver an editable timeline (FCPXML or an EDL with the image paths) alongside the render, not only a flattened MP4. Source: @gregisenberg bookmark, 2026-12-01.

## References

- Beat trackers infer a rhythmic grid using tempo and onset evidence. A tracked beat and a local attack answer different questions. [Ellis, Beat Tracking by Dynamic Programming](https://doi.org/10.1080/09298210701653344)
- An onset detector estimates a note beginning, and a peak detector can be biased toward a later point in the same sound. [librosa onset tutorial](https://librosa.org/doc/main/auto_tutorials/01-intro/05-onsets.html)
- Timbral changes and vibrato can add false candidates to spectral-flux detection. [Böck and Widmer, Maximum Filter Vibrato Suppression for Onset Detection](https://www.dafx.de/paper-archive/details.php?id=0oee-99Z88WL7pSo749gcA)
