---
name: blackengine-av-timeline
description: Compose bounded own-game VP8 frames and explicitly caller-supplied preencoded Opus packets into one exact ordered playback/export-sink lease timeline; no actual mux or broadcast.
---

Use the exact stable GameRecording0.2, AV0.8, Audio0.9 and Streaming0.3 Git lock for Timeline0.1.1. No nominal alias workaround or hand-edited lock. With a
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

Separate actual finite developer composition (no mux in the timeline API):

[A/V Timeline0.1.1](https://github.com/neko233-com/BlackEngine-extension-ScreenRecording/releases/tag/av-timeline-v0.1.1) retains the bounded own-game VP8 plus caller-supplied preencoded Opus TOC/duration-only queue, exact rational 48k sample/µs order, pressure retry and explicit gaps, no silent audio-only/video-only finish. Dependency-only AV0.8 repin, source/tests unchanged; actual Mac3×3 strict1167/54 and exact independent post-tag CameraFeed1×3 strict1169/56. [Finite game A/V→WebM composition](https://github.com/neko233-com/BlackEngine-extension-ScreenRecording/tree/ab0ad71c70180e7e182def2810a96b2e0f6e1860/examples/game-av-webm) uses stable avmux0.1 and nine exact installed Git generations; actual strict1278/57 and1×3, same483B atomic-new WebM, two synthetic 16×16 VP8 frames PTS0/20000µs and two supplied Opus packets, 40ms. Independent decoder actual complete I420768B and PCM3840B/1920 samples equal separately framed Ogg source, audio sample PTS0/960. No game PCM→Opus encoder/content correspondence, physical/device/capture, live audio, external broadcast or throughput claim.
