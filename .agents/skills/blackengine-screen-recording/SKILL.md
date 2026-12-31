---
name: blackengine-screen-recording
description: Use the bounded own-game capture, replay and sink contract without OS privileges or premature platform claims.
---

# Engineering rules
Use official verified Wang 1.0.11, stock CWANG=0, and BlackEngine >=0.5.0
declared in adjacent sidecars; own package version is independent. PascalCase
module/type/API names and @Test. No ignored manifest fields. Never borrow a
GPU slot after fence/reuse; copy owned raw data into the bounded recorder.
CaptureUs and PtsUs are signed nonnegative microseconds relative to explicit
EpochCaptureUs; audio retains exact firstFrame/frames at 48kHz Q31LE.
No OS permission claims, real capture, network, external publishing or
unverified encoder fallback. Scope actual tests honestly; never skip red
backends or old platform gates. Keep synthetic fixture sizes tiny.

## Root0.2.0
`Clip.ReadAt(index)` returns detached token0, no cursor/ack; `MatchesArmedSource` and `MatchesArmedClock` inspect exact live admission, no rearm/permission. Separate export data-only package, no nominal dependency. Validate actual shared exact immutable source consumer and current scoped mode receipts, no OS/GPU/codec/broadcast overclaim.

## Distribution0.1.0
[Exact scoped source](https://github.com/neko233-com/BlackEngine-extension-ScreenRecording/releases/tag/distribution-v0.1.0). Choose `LocalHighlight` or `CallerLive` explicitly,
match live recorder session/source/feed/epoch before Mark/Take, use relative signed
µs and bounded pre/post-roll; pending is not ready, stale/truncated/cancel refuse.
`CallerLive` is detached raw clip backpressure/ack only, never broadcast. For
`LocalHighlight`, use exact Segment/Highlight config, explicit caller-owned portable
AVI/JSON names. `PublishLocal` prepares both bytes before atomic-new each file,
AVI first and JSON last; a manifest collision returns partial digest/bytes, never
delete or overwrite the AVI or retry silently. Configure root+Highlight+Segment+Video
using exact v3 lock and separate same-origin distinct-ref acquisition; no copied
nominal types or legacy fallback. Actual Mac4×3 and independent installed HUD1×3
[receipt](https://github.com/neko233-com/BlackEngine/actions/runs/52828496036); use fresh test output leaves between modes. No physical recording
or external upload, no multi-file atomicity.

## Scoped actual video-only live qualification

[LiveAdapter0.1.0](https://github.com/neko233-com/BlackEngine-extension-ScreenRecording/releases/tag/live-adapter-v0.1.0) actual pure2×3 and independent installed1×3; [raw localhost](https://github.com/neko233-com/BlackEngine-extension-ScreenRecording/tree/3dec6752f9f36b6e64e12ca743a6a48745194ddd/examples/game-live-loopback) actual native VP8 16×16 two frames PTS0/66ms, explicit 33ms pressure drop and real peer ACK/final EOF; [secure localhost](https://github.com/neko233-com/BlackEngine-extension-ScreenRecording/tree/1409dae70427bee7689774c87af9f591e5932772/examples/game-live-secure-loopback) actual independent eight exact tag graph strict895/39 and native TLS1.3 same frames, cumulative ACK and reciprocal close notification, cancel before media. No physical capture, audio streaming, external broadcast or production performance.

## Scoped actual two-track timeline

[A/V Timeline0.1.1](https://github.com/neko233-com/BlackEngine-extension-ScreenRecording/releases/tag/av-timeline-v0.1.1) retains the bounded own-game VP8 plus caller-supplied preencoded Opus TOC/duration-only queue, exact rational 48k sample/µs order, pressure retry and explicit gaps, no silent audio-only/video-only finish. Dependency-only AV0.8 repin, source/tests unchanged; actual Mac3×3 strict1167/54 and exact independent post-tag CameraFeed1×3 strict1169/56. [Finite game A/V→WebM composition](https://github.com/neko233-com/BlackEngine-extension-ScreenRecording/tree/ab0ad71c70180e7e182def2810a96b2e0f6e1860/examples/game-av-webm) uses stable avmux0.1 and nine exact installed Git generations; actual strict1278/57 and1×3, same483B atomic-new WebM, two synthetic 16×16 VP8 frames PTS0/20000µs and two supplied Opus packets, 40ms. Independent decoder actual complete I420768B and PCM3840B/1920 samples equal separately framed Ogg source, audio sample PTS0/960. No game PCM→Opus encoder/content correspondence, physical/device/capture, live audio, external broadcast or throughput claim.

## Actual capture-to-local-highlight composition

[Capture-to-highlight composition](https://github.com/neko233-com/BlackEngine-extension-ScreenRecording/tree/be11e784de3087435821ceca0dcd13abd7b08f99/examples/game-capture-highlight) independently installed 13 exact stable source graph, actual Linux strict883/44 and representative 1×3, two padded synthetic HUD leases copy-before-release, marked post-roll local new-only AVI1552/manifest722 exact across modes, no overwrite or stale rearm. First isolated Graph seed failed before runtime; actual direct official app Graph lock then separate Capture/Adapter resolved, no manual lock. No physical GPU/device, user media, audio or external share.

## Exact caller-clocked cadence (scoped actual)
Use ResolveVideoCadence for rational 1–240 fps grid metadata and
CreateVideoCadencePacer for one dedicated serial Recorder video writer, newly
armed at its empty cursor, with exact source/feed/session/epoch. Submit early
returns NotDue without copying; late chooses current interval and records
source sequence skips, separate from replay eviction. Commit pacer sequence
only after Recorder accepts; stale/mixed writer refuses. Same Recorder object
and nonreused session/source identity are caller responsibilities. Audio clock
unchanged. Validate on the exact current Wang 1.1.0 target, not the historical
sidecar; installed consumer and physical cadence remain separate. Actual official Mac ARM64 Wang 1.1.0 strict98/3/0 and selected Source/WBC/native3 each (9 actual executions), exact new source/test receipts in README. Historical package/sidecar/old tests unchanged. No timer, wall-clock claim, frame synthesis, codec or network.

## Recorded capture timestamp offset (scoped actual)
Use MeasureRecordedCaptureOffset for structurally valid detached own-game
video/GameAudio packets and a known capture timestamp anchor (video PTS
start, audio first sample or exclusive end). Exact ticks are 48/µs,
1000/audio sample; bounded 24h. CompareRecordedCaptureOffsets requires
same clock identity and non-stale order/anchor within a track; signed
media/capture/offset distances are second minus first. Different track
positions are explicit, not simultaneous physical measurements. No hardware
clock, drift/latency proof, resampling, payload copy, device or network.
Official Mac ARM64 Wang 1.1.0 strict102/3/0 and selected 3 each Source/WBC/native passed (9 actual), exact hashes and scope in README. Old tests not rerun; historical sidecar/tags retained. No installed-consumer or other-target qualification.


## Detached clip metadata (scoped actual)
Use Clip.InspectAt for metadata/gaps/byte-count inspection without copying
payload or granting a sink token; ReadAt/Peek only when actual detached
bytes are required. InspectAt does not consume, and cancellation stops new
inspection. A returned metadata snapshot does not prove payload integrity
or live source authorization. Official Mac ARM64 Wang 1.1.0 strict105/3/0 and new selected 3 each
Source/WBC/native passed (9 actual). Prior tests not rerun; exact hashes
and scope in README. Original manifest and historical sidecar retained;
no installed-consumer or other-target claim.


## Clip backing release (scoped actual)
Cancel when finished with a detached clip to release its owned backing
references. Current OwnedPayloadBytes/OwnedHeaderCells differ from historical
Count/ByteCount; no RSS or allocator reclamation claim. Consumed but open
clips retain indexed data. Previously detached packet copies remain valid;
new reads/inspection/ack refuse after cancel. Official Wang 1.1.0 Linux x64 Dot cloud native (not Kiri) strict106/3/0,
three new cases each Source/WBC/native passed (9 actual), exact hashes
and scope in README. Prior tests not rerun, no physical/RSS/allocator or
installed-consumer/other-target claim.
