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
