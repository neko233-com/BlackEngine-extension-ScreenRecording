---
name: blackengine-av-timeline
description: Compose bounded own-game VP8 frames and explicitly caller-supplied preencoded Opus packets into one exact ordered playback/export-sink lease timeline; no actual mux or broadcast.
---

Use the exact stable GameRecording, AV, Audio and Streaming Git lock. With a
live armed recorder, `AvTimeline.Create(record, Config)` selects explicit
preencoded Opus and exact source/feed/common epoch/queue generation, aligned
RGBA8 geometry and mono/stereo coded audio. Offer actual detached game video
through `OfferVideo`; offer raw GameAudio metadata witness and caller-supplied
preencoded packet through `OfferOpus`. Audio validates TOC duration matching
48k sample count; raw bytes do not prove encoded content correspondence.
Order exact times (videoµs×48 vs audioFrames×1000), video first on tie;
pressure leaves state unchanged, caller may retry. Explicit gap receipt,
`Lease`, `ValidateLease`, and `Ack` only on sink acceptance; never discard
missing audio silently. `Finish(record, allowGaps)` requires both tracks,
identical rational end and drained queue; `Cancel` not success. No PCM codec,
actual mux, mic mix, physical capture, external endpoint or auto-publish.
Maintain bounded synthetic tests: `wang check . --ownership` then
`wang test . --strict -j1` with separate `--wbc` and `--native` scope.
