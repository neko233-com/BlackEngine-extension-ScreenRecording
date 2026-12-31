# ScreenRecording execution plan

## Phase 1: actual bounded data plane
- [x] Explicit owned-game framebuffer/timestamp/source and exact 48kHz Q31LE audio packet boundary.
- [x] Bounded independent replay lanes and drop, sequence, audio gap receipts.
- [x] Detached integer crop screenshot; time-range and pre/post-roll highlight snapshot.
- [x] Retry/ack/cancel sink contract, stale-generation and capacity refusal.
- [x] Official Wang 1.0.11 Mac strict and 3 synthetic cases in all three modes.
- [x] Initial root0.1.0 stable source and exact grouped external tag proof.
- [x] Root0.2.0 detached random-read without cursor/ack effects; strict and four cases each Source/WBC/native.
- [x] Exact read-only live armed source and epoch predicates; strict and affected one case × three modes.
- [x] Separate data-only screenshot export0.2.0; exact real PNG and atomic-new synthetic output, two cases × three modes.
- [x] Current0.2.0 external installed proof and immutable root/export source releases, separate from runtime/device claims.

## Phase 2: actual engine integration
- [x] Scoped capture-adapter0.1.0, Video0.1.0/0.1.1, ClipExport0.1.0 and Highlight0.1.0 source proof; synthetic source/clock/lease, CFR MJPEG/PCM and new-only file/digest scope.
- [x] [Distribution0.1.0](https://github.com/neko233-com/BlackEngine-extension-ScreenRecording/releases/tag/distribution-v0.1.0): own-game marked post-roll, raw caller route and explicit AVI→JSON local pair, exact partial collision receipt. Actual Mac4×3 and [independent installed HUD1×3](https://github.com/neko233-com/BlackEngine/actions/runs/52828496036). No encoded live sink or physical GPU/OS qualification.
- [x] [LiveAdapter0.1.0](https://github.com/neko233-com/BlackEngine-extension-ScreenRecording/releases/tag/live-adapter-v0.1.0) actual pure2×3 and independent installed1×3; [raw localhost](https://github.com/neko233-com/BlackEngine-extension-ScreenRecording/tree/3dec6752f9f36b6e64e12ca743a6a48745194ddd/examples/game-live-loopback) actual native VP8 16×16 two frames PTS0/66ms, explicit 33ms pressure drop and real peer ACK/final EOF; [secure localhost](https://github.com/neko233-com/BlackEngine-extension-ScreenRecording/tree/1409dae70427bee7689774c87af9f591e5932772/examples/game-live-secure-loopback) actual independent eight exact tag graph strict895/39 and native TLS1.3 same frames, cumulative ACK and reciprocal close notification, cancel before media. No physical capture, audio streaming, external broadcast or production performance.
- [x] [A/V Timeline0.1.1](https://github.com/neko233-com/BlackEngine-extension-ScreenRecording/releases/tag/av-timeline-v0.1.1) retains the bounded own-game VP8 plus caller-supplied preencoded Opus TOC/duration-only queue, exact rational 48k sample/µs order, pressure retry and explicit gaps, no silent audio-only/video-only finish. Dependency-only AV0.8 repin, source/tests unchanged; actual Mac3×3 strict1167/54 and exact independent post-tag CameraFeed1×3 strict1169/56. [Finite game A/V→WebM composition](https://github.com/neko233-com/BlackEngine-extension-ScreenRecording/tree/ab0ad71c70180e7e182def2810a96b2e0f6e1860/examples/game-av-webm) uses stable avmux0.1 and nine exact installed Git generations; actual strict1278/57 and1×3, same483B atomic-new WebM, two synthetic 16×16 VP8 frames PTS0/20000µs and two supplied Opus packets, 40ms. Independent decoder actual complete I420768B and PCM3840B/1920 samples equal separately framed Ogg source, audio sample PTS0/960. No game PCM→Opus encoder/content correspondence, physical/device/capture, live audio, external broadcast or throughput claim.
- [x] [Capture-to-highlight composition](https://github.com/neko233-com/BlackEngine-extension-ScreenRecording/tree/be11e784de3087435821ceca0dcd13abd7b08f99/examples/game-capture-highlight) independently installed 13 exact stable source graph, actual Linux strict883/44 and representative 1×3, two padded synthetic HUD leases copy-before-release, marked post-roll local new-only AVI1552/manifest722 exact across modes, no overwrite or stale rearm. First isolated Graph seed failed before runtime; actual direct official app Graph lock then separate Capture/Adapter resolved, no manual lock. No physical GPU/device, user media, audio or external share.
- [x] Exact caller-clocked rational video cadence (1–240 fps, NTSC fractions), checked full-range integer grid, early/no-copy, late explicit skipped sequence, existing Recorder commit-only cursor and stale/mixed-writer refusal. Official Wang 1.1.0 Mac ARM64 strict98/3/0 and selected Source/WBC/native3 each (9 actual executions); exact receipt in README. Installed-consumer/physical cadence remain separate.
- [ ] Independently qualify current installed package/toolchain declaration and other targets for cadence; no historical tag changes or physical FPS claims.
- [x] Recorded capture timestamp offset: exact 1/48µs relative observations for video presentation start or explicitly declared audio first/exclusive-end sample, checked 24h cap, exact source/clock scope and same-track order, explicit signed media/capture distances (not physical drift/latency). Actual official Wang 1.1.0 Mac ARM64 strict102/3/0, three new selected Source/WBC/native cases each (9 actual executions), zero failures/skips/unsupported, old tests not rerun; no device/codec/resampling, installed-consumer or other-target claim.
- RenderGraph own named clean/HUD/camera resource before physical slot reuse, fenced capture owner, bounded asynchronous transfer and backpressure. Exact clock origin shared with audio.
- Actual engine mix and explicitly admitted mic route adapters; integer sample offset preservation, silence/discontinuity handling, drift accounting.
- Local export through qualified encoder/mux and atomic bounded file sink; no pretending a raw packet stream is encoded video.
- Actual screenshot and portrait/landscape crop/resample via qualified image authority; captions/metadata, opt-in HUD/subtitle/camera composition, replay markers.
- Real live sink via separately qualified protocol/codec; explicit user activation, bounded retry/drop, no credentials in public evidence and no automatic posting.
- Agent-friendly Dev capture and replay commands, inspectable selected source/budgets; Release removes debug authority. Distribution staging creates local assets first, separate user authorization for publishing.

## Phase 3: platform and acceptance
Separate stock provider tests from device/capture tests. Prove actual Apple,
Windows, Linux and supported game targets separately; do not claim physical
recording or encoder/device/browser/streaming readiness from pure tests.
Test timestamp/capacity mathematics and tiny deterministic fixtures rather
than creating huge files. Measure real frame latency, capture cadence,
peak owned bytes, dropped frames, A/V drift and real encoded output only
in appropriate verified providers.

Desktop screen recording is a separate wang-screen-recorder authority with
system consent/selection. Never turn game framebuffer admission into desktop
or mic permissions, and never share external media automatically.


Scoped additional actual [synthetic capture and stock-game mix → local audiovisual highlight](examples/game-capture-audio-highlight/README.md): exact two-file public Engine PCM developer projection (not an independently installed module) and existing 13-generation graph, official Mac strict1027/46 and 1×3, independent RIFF/PCM bytes exact, local new-only pair and explicit gap/stale/no-clobber. No physical or live broadcast qualification.

- [x] Detached Clip.InspectAt metadata-only O(1) access: no payload copy or sink token, exact packet parity, cursor/cancel/source-reuse and gap/bounds controls. Actual official Wang 1.1.0 Mac ARM64 strict105/3/0, three selected cases each Source/WBC/native (9 actual), zero failure/skip/unsupported; old tests not rerun, no physical, installed or other-target qualification.

- [x] Explicit Clip.Cancel owned backing release, current payload/header diagnostics, historical Count/ByteCount and existing detached copies preserved, consumed-but-open behavior unchanged. Actual official Wang 1.1.0 Linux x64 Dot cloud native (not Kiri) strict106/3/0 and three selected cases each Source/WBC/native (9 actual), no failure/skip/unsupported; old tests not rerun, current owned logical lengths only, no RSS/allocator or installed/other-target claim.
