# Sources (read 2026-11-10)

Tier 1 = primary docs/source. Tier 2 = papers. All fetched via WebFetch (page text, summarized by a small model; quotes are as returned).

## Tier 1
- D1 https://developers.google.com/edge/mediapipe/solutions/vision/face_landmarker/python (ai.google.dev 301s here). Read: option defaults (numFaces 1, confidences 0.5, outputs False), VIDEO "every frame, no drops", 52 blendshapes in [0,1], Left/Right are subject's, mirrored input inverts, matrix "canonical to detected face", model URL, bundle input sizes.
- D2 https://developers.google.com/edge/mediapipe/solutions/vision/hand_landmarker/python. Read: num_hands default 1, confidences, tracking IoU, handedness is subject's, landmark x/y normalized, z relative to wrist, world landmarks in meters, model URL.
- D3 https://raw.githubusercontent.com/opencv/opencv/4.x/modules/videoio/include/opencv2/videoio.hpp. Read: CAP_PROP_POS_MSEC, POS_FRAMES, ORIENTATION_AUTO/META (FFmpeg and AVFoundation only), grab()/retrieve() comments. Note: grab() comment does not say whether it decodes; "decodes" sits on retrieve(). docs.opencv.org pages returned 403.
- S1 mediapipe/tasks/python/vision/face_landmarker.py (raw.githubusercontent). Read: detect_for_video "timestamps should be monotonically increasing for adjacent calls", ms required; num_faces "maximum number of faces", default 1.
- S2 mediapipe/framework/formats/matrix_data.proto and mediapipe/tasks/c/components/containers/matrix.h: column-major by default.
- S3 mediapipe/modules/face_geometry/protos/face_geometry.proto: pose_transform_matrix = "mapping from the static canonical face model to the runtime face", 4x4 with uniform scale, rotation, translation; last row [0 0 0 1]; mesh in right-handed metric 3D space. No handedness/axis comment on the pose matrix itself (so axis signs are [J]).
- S4 mediapipe/tasks/python/components/containers/matrix_c.py: to_numpy reshapes (cols, rows) and transposes, returns (rows, cols) row-major; empty -> np.empty((0,)).

- S5 https://raw.githubusercontent.com/opencv/opencv/4.x/modules/videoio/src/cap_ffmpeg_impl.hpp (verifier, 2026-11-10): grabFrame calls av_read_frame then avcodec_send_packet/avcodec_receive_frame (or avcodec_decode_video2 on old builds); retrieveFrame only converts via sws_scale to BGR24 (and hw-to-system copy).
- S6 mediapipe/tasks/cc/vision/face_landmarker/face_blendshapes_graph.cc: kBlendshapeNames lists eyeLookInLeft (13) and eyeLookOutLeft (15) etc.; no semantics given.
- X1 https://docs.unity3d.com/Packages/com.unity.live-capture@4.0/api/Unity.LiveCapture.ARKitFaceCapture.FaceBlendShape.html: ARKit enum descriptions (In/Out vs leftward/rightward gaze). Apple's own pages returned no body text via fetch. miniface.org disagrees (looks mislabeled).
- Verifier added: face doc says temporal smoothing applies only when numFaces is 1; hand z origin is the wrist [D2]; matrix_data.proto default COLUMN_MAJOR; face_landmarker.py from_ctypes calls matrix_c.to_numpy() per matrix.

## Tier 2 (papers; arXiv search "MediaPipe face mesh landmark jitter head pose estimation accuracy", 1 query, 5 abstracts read, 3 cited)
- P1 arXiv 2507.18248, Frajtag, Svaco, Suligoj, "Evaluation of facial landmark localization performance in a surgical setting". Abstract only: MediaPipe landmark detection tested over head positions and lighting; dispersion rises from imprecise detection of some landmarks; no numbers retrieved. Occlusion not covered.
- P2 arXiv 2604.24609, O'Brien et al., "Evaluation of Pose Estimation Systems for Sign Language Translation". Abstract only: MediaPipe Holistic about 10 BLEU vs 11.5 best; occlusion and temporal stability analyzed; no jitter numbers retrieved. Used only as context that jitter is a measured concern.
- arXiv 1710.00925 (Ruiz et al., Hopenet): landmark-free pose; read as search snippet only, not cited for a rule.
- P-gap: no retrieved paper measures MediaPipe FaceLandmarker jitter or pose error in degrees on speech video. Rules about thresholds (5 deg noise, 10 fps, 0.5 s windows) are judgement.

## Not verified
- Axis sign of pitch from the matrix: no primary comment; pin with a recorded test.
- Blendshape In/Out: MediaPipe gives names only; semantics rest on ARKit convention plus [X1]; whether "rightward" is subject's or image's side is not stated in a primary source.
- Older mediapipe wheels' matrix layout (pre-ctypes binding) not checked.
- Model Card PDF for Face Mesh V2 not read.
- Fresh-lens verifier pass run 2026-11-10 (one lens).
