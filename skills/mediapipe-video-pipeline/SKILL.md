---
name: mediapipe-video-pipeline
description: "Pitfalls building a Python + OpenCV video analysis pipeline on MediaPipe Tasks"
---

# MediaPipe video pipeline (Python, OpenCV)

One concern: turning a video file into trustworthy per-frame face/hand features. Not for live camera apps or JS/Android.
Tags: [D] primary docs, [S] primary source code, [X] third-party reference, [P] paper, [J] own judgement or unverified (test before trusting). Ids in `references/sources.md`.

## 1. Running mode and timestamps
- Use `RunningMode.VIDEO` for files. `detect_for_video(img, timestamp_ms)` requires an int ms timestamp, "monotonically increasing for adjacent calls" [S1]. Docs describe VIDEO as every frame, no drops; LIVE_STREAM drops frames when busy [D1].
- Guard: `ms = max(ms, last_ms + 1)`. Give each landmarker its own call but the same ms. Create a fresh landmarker per video; tracking state carries across calls [J].
- Tracking assumes neighbor frames. Sampling every Nth frame is allowed but a big gap re-triggers detection and raises jitter [J]. Sample at >= 10 fps for speech [J, project choice].

## 2. OpenCV sampling and clocks
- `CAP_PROP_POS_MSEC` = "current position of the video file in ms" [D3]. Read it after `grab()`, before `retrieve()`. The generic docs say `retrieve()` "decodes" [D3], but on the FFmpeg backend `grabFrame()` itself runs `avcodec_send_packet`/`avcodec_receive_frame` and `retrieveFrame()` only does the pixel-format conversion (sws_scale to BGR) [S5]. So `grab()` skips the conversion, not the codec decode; skipped frames still cost decode time. Other backends may differ; measure.
- Next-sample rule: `next_t += step`, not `next_t = t + step`. The latter adds up to one frame interval per sample and drifts the rate (30 fps source, 10 fps target gives about 7.5 fps) [J].
- Never trust `POS_MSEC` blindly: some containers or backends return 0 or a constant. Fallback: `frame_idx / fps`, with `fps = CAP_PROP_FPS` sanity-checked (0, NaN, 1000, 90000 are bad) [J]. Assert `t` strictly rises; if not, switch to the fallback and warn.
- VFR phone video: PTS timestamps are right, `idx/fps` is wrong. Prefer PTS, fallback second [J].
- `retrieve()` returning False on one frame must `continue`, not end the run, unless `grab()` also fails [J].
- Rotation: `CAP_PROP_ORIENTATION_AUTO` rotates by file metadata, FFmpeg and AVFoundation only [D3]. Check `CAP_PROP_ORIENTATION_META`; portrait phone clips can arrive sideways, and face models degrade past roughly 45 deg roll [J].
- Convert BGR to RGB (`cv2.cvtColor`) before `mp.Image(SRGB)`. Downscale long edge to about 720 to 960 px before inference; CPU cost is per pixel [J].

## 3. Head pose from the facial transformation matrix
- Enable `output_facial_transformation_matrixes=True`. Matrix = "canonical face to detected face", 4x4 [D1]. Proto: uniform scale + rotation + translation, last row `[0 0 0 1]` [S3].
- Layout trap: native storage is column-major [S2]. The Python `to_numpy()` transposes to a row-major (rows, cols) array [S4]. So `M[row][col]` indexing on the Python result is correct; do not transpose again. Caveat: this is the current `from_ctypes` path on master [S4]; older wheels used a different binding. Runtime self-check on your installed version: `M[3]` should be about `[0,0,0,1]` and the translation in `M[:3,3]`; if the translation is in `M[3,:3]` the array is transposed. Empty result is `np.empty((0,))` [S4]; check `.size >= 16`.
- Scale lives inside the 3x3. Normalize columns (divide by their norm) before extracting angles [J].
- Angles: with ZYX order, `pitch = atan2(R[2][1], R[2][2])`, `yaw = atan2(-R[2][0], hypot(R[2][1], R[2][2]))`, `roll = atan2(R[1][0], R[0][0])` [J]. Sign: the model space is right-handed with +Y up and the face looking toward +Z, so positive rotation about X is nose down [J, partly S3, verify]. Do not trust any sign table: tilt your head up on a recorded clip, print pitch, and pin the sign in a test.
- Pitch is relative to the camera. A laptop below eye level adds a constant offset, so use per-speaker deltas from a baseline, never absolute degrees [J].
- Pose is a canonical-model fit, not ground truth. Independent evaluations found MediaPipe landmark dispersion rises with lighting and large yaw/pitch [P1]; no paper found quantifies MediaPipe jitter or pose error in degrees on speech video [P-gap]. Treat 5 deg as noise until measured on your own footage.

## 4. Blendshapes
- 52 scores in [0, 1], not calibrated across people [D1]. Left/Right refer to the subject's face; a mirrored image swaps them [D1]. Never flip frames.
- Use per-speaker baselines and deltas, not absolute thresholds. Resting faces differ.
- Gaze trap (naming from ARKit; MediaPipe source only lists the names and indices 13 to 16 [S6], so semantics are [J], corroborated by Unity's ARKit enum text: InLeft "left eyelids consistent with a rightward gaze", OutLeft "leftward", InRight "leftward", OutRight "rightward" [X1]): `In` means toward the nose, `Out` away, per eye, and Left/Right is the subject's own face [D1]. "Rightward" in [X1] is not stated as subject vs image; confirm on a clip. Looking to the subject's right fires `eyeLookInLeft` and `eyeLookOutRight`. Averaging `InLeft` with `InRight` halves a full lateral glance to about 0.5. Take `max` of the two per direction, or compute `(OutRight + InLeft) - (OutLeft + InRight)` as signed horizontal gaze. Up/Down pairs are same-direction, so mean is fine.
- Gaze blendshapes are relative to the head, not the camera. Head turned away with eyes forward reads "on camera". Combine with yaw [J].
- `max` over a short window biases upward with noise. Use median, or a smoothed signal, before comparing to baseline [J].

## 5. Jitter and smoothing
- Raw landmarks and blendshapes jitter frame to frame [P2 context, J]. Smooth before thresholding: One Euro filter (adaptive low-pass) per scalar, or a median of 3 to 5 samples. Keep a hysteresis band (enter at X, leave at X minus margin) so runs do not chatter.
- Require a minimum duration (multiple frames) for every event; one frame is never an event.
- Smooth the features, not the timestamps. Do not interpolate across a missing face longer than about 0.3 s.

## 6. Normalization by face size
- Landmarks x, y are normalized by image width and height [D2]. Distances in normalized units are anisotropic on non-square frames: multiply x by W and y by H before `dist` [J, bug class].
- Face width from the two cheek landmarks (234, 454) shrinks with yaw. Prefer inter-ocular distance (landmarks 33 and 263) or face height (10 to 152), and cap the yaw you accept [J].
- Hand z has the wrist as origin [D2], so it is not comparable to face z. A hand in front of the camera can project onto the face in 2D. Instead require hand size (wrist to middle-finger MCP, in pixels) to be comparable to face size, or use hand world landmarks (meters) [J].

## 7. Number of people and hands
- `num_faces` and `num_hands` are maximums, default 1 [D1][D2]. With `num_faces=1` the chosen face is arbitrary among several; the speaker may not be it. Docs: "Temporal smoothing is applied when numFaces is set to 1" [D1], so `num_faces>=2` gives up that smoothing; expect more jitter and smooth yourself (section 5). Use `num_faces>=3` only when several people can appear, then pick the speaker: largest face, or closest to the previous track center, or highest mouth motion while audio is active [J].
- Hands are not linked to faces. Assign a hand to a face by wrist proximity, else a second person's hand is scored against the speaker. Handedness labels refer to the subject [D2].
- Re-check baselines when the selected face index changes.

## 8. Low light, occlusion, glasses
- Expect lower face presence in low light and large pose angles [P1]. Report `face_visible_pct` and skip a cue when below a floor (60% is a project choice, not from a source).
- Glasses glare, hair, mask, hand over face (the thing you want to detect) all drop landmarks. A face-touch event can itself cause the face to vanish, so count "hand present, face lost" as a candidate, not as non-touch [J].
- Lower `min_face_detection_confidence`/`min_face_presence_confidence` (default 0.5 [D1]) only after checking false positives on empty frames.

## 9. Models and performance
- Models are not in the pip wheel. Download `face_landmarker.task` and `hand_landmarker.task` from the `storage.googleapis.com/mediapipe-models/...float16/latest/` URLs [D1][D2]. "latest" moves: pin the file hash in your repo notes [J]. Face bundle: detector 192, landmark 256, blendshape model [D1].
- Raise a clear unavailable error when deps or models are missing.
- CPU: two models per frame dominates. Sample at 10 fps, downscale, run hands only when the face cue needs it, close landmarkers in `finally` [J].

## 10. Sync with ASR timestamps
- Video clock (PTS from `POS_MSEC`) and ASR clock (audio extracted by ffmpeg) can start at different offsets (container `start_time`, edit lists, trimmed audio) [J]. Expose one `offset_s` parameter and compute it once from `ffprobe` stream start times.
- Join by time window on the shared axis, not by index. ASR word ends have tens to hundreds of ms error; use windows >= 0.5 s [J].
- Keep video `t` relative to the first sample consistently on both sides.

## Checklist before shipping
1. Timestamps strictly increase; fallback tested on a VFR clip.
2. Sampling rate measured, not assumed (frames per second of output).
3. Pitch sign pinned by a recorded head-up clip.
4. Distances in pixel space; normalizer stable under yaw.
5. Gaze uses direction-aware pairs.
6. Features smoothed; events need min duration and hysteresis.
7. Multi-person clip tested (num_faces, speaker pick, hand assignment).
8. Offset between ASR and video clocks measured on one real file.
