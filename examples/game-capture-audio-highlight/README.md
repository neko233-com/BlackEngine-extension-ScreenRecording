# Developer-only synthetic capture and game-mix local highlight

A bounded own-game audiovisual composition, not an installed PCM mixer module or new recorder API. Uses the existing exact immutable 13-generation CaptureTap/Graph/Adapter/GameRecording/Distribution/Highlight/ClipExport/Video graph and their codec dependencies. The actual stock Engine PCM render authority is **two** source files at exact public BlackEngine commit `1558e4e68275c2cbeeebab86e145c3b45819e302`, tree `4bc6c57d9acc8bcc2c743fa51954e71f0d5356e0`, with exact Git blobs and SHA256 in EngineAuthority.json. That owner is not a separately nameable installed package. No Engine product sources are vendored here; the developer helper reads precisely those files into a new caller-owned scratch, with their existing local import intact.

Two synthetic padded 2×2 HUD leases are copied before release at relative PTS0/50000µs, each duration50000µs. The actual CPU mixer emits two 2400-frame stereo PCM16LE blocks at 48k, full exact signed byte checks and immediate detached Q31LE witness (lossless left shift16) before the reused mix buffer can change. Own nonmusical impulses are at audio indices10/2400/2401; no user audio or mic. Existing Recorder, post-roll mark, ClipExport PCM conversion, Video MJPEG/PCM mux and Distribution atomic-new AVI+manifest are the sole owners. Invalid stale source and a one-frame gap refuse; gap leaves no output; existing destination remains exact. Clip publication is non-consuming, and the pair is only per-file atomic, not a multi-file transaction.

## Actual first-run proof

Official Wang1.0.11 CWANG=0 Apple ARM64: canonical staged acquisition reproduced the prior exact official v3 lock (13 clean Git generations), strict1027/46 zero, one test each Source/WBC/native, no failures/skips/unsupported. Three independent bounded RIFF checks prove exact prior two JPEG payloads, complete AVI chunk/index structure, full 19200B PCM16LE stereo (4800 frames) and manifest fields. Identical outputs each mode: AVI20900B SHA256 `887dcff27a21902401e1cd3b56ccce2b952954f44da7d5f4bb1f7167f65d63d9`; manifest737B SHA256 `e0548dd3a80fdb841897b716a93231926deba9f8e54fbf9be1daef5e89632b15`; complete PCM SHA256 `8ba629aa185bcf36d05e45848b444876e4a6240d1fd54640b494bdb891438d30`. PriorVideoOnly.avi is the earlier own synthetic 1552B actual reference, not a third-party recording. No JPEG decoder repeated; exact prior encoded bytes compared.

[Actual receipt](QualificationReceipt.json), SHA256 `c356fae2d99f1bbb93464445d55263338ded24ff80bd8578d7b181879348502a`; [Acquisition receipt](AcquisitionReceipt.json), SHA256 `4af65cad9abe108daa8037a47dcbf2ae10418628aa265f50ceb9a7488514bcf5`. Historical actual scripts Acquire.py `f154de913ac01fb77a10d585fe46753c5530ce982bf8965f2ffb6201dbd43ab4` and RunActual.py `b71f2ab7c63a27d7225e4dd7bfff53e8420a12b2e8e62dae4651dccf7cf2f315`; the published reproduction scripts differ solely by caller-selected official compiler path (same required binary SHA), not a repeated actual run.

## Reproduce in owned scratch

Requires an existing BlackEngine Git clone containing the immutable commit above and the exact stock Apple ARM64 Wang1.0.11 binary SHA256 `da1e03b7ec26f5a51114ba8cb23aaad987791f16a361fcdc2c4cd2a0422f9f9b`.

```sh
python3 MaterializeProjection.py <existing-engine-clone> <new-scratch>
cd <new-scratch>
export WANG_OFFICIAL=<absolute-exact-wang-binary>
python3 Acquire.py
python3 RunActual.py
```

The canonical developer Git acquisition uses public exact named staged installs, reproduces the official lock (not a hand-edited lock), and checks clean generations and required source bytes. Tests are transport-disabled. The exact reference data, source projection, output sandboxes and logs stay caller-owned. No desktop/GPU/device/audio provider or OS capture, runtime external codec, live network stream/account, Steam or production-performance claim.
