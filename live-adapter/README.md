# Own-game VP8 live queue adapter (stable bounded source)

Independent version0.1.0, exact official Wang1.0.11, BlackEngine >=0.5.0.
Uses immutable GameRecording0.2, actual AV0.7 (BT.601 limited I420 + genuine
intra VP8) and Streaming0.3 named queue owner. No copied codec, collection,
provider or transport. Exact direct immutable tags acquired separately when
same-origin revisions differ; generated v3 lock is authoritative.

- `Create(record, LiveConfig)` requires both explicit selected live and
  explicitly video-only route. Exact armed session/source/feed/name/epoch,
  queue epoch, fixed aligned16 tight RGBA8 geometry, QIndex 0..63 and bounded
  bytes/pixels/slots. No OS/source authentication or audio permission.
- `Offer` checks active exact source/clock and packet identity/track, strict
  source sequence, monotone relative capture time, no PTS overlap. PTS uses
  microseconds (timescale1e6), RTMP milliseconds explicitly floor µs/1000;
  equal/collapsed or out-of-u32 range including end refuses before queue.
  Nonvideo input explicitly refuses, no hidden mix/reconstruction.
- Actual RGBA→I420→intra VP8 directly delegates to stable AV. Pressure is
  explicit drop-newest with count, source observation consumed but accepted
  queue sequence unchanged; next admitted keyframe reports discontinuity.
  No implicit retry, no unbounded encoded queue, no hidden codec fallback.
- `Lease(record)` returns existing detached Streaming lease. `ValidateLease`
  must be called by caller immediately before send. `Ack(record, sequence)`
  only after the caller's explicit transport confirmation; stale recorder
  rearm/close retires queue, no replay. No secret or automatic network send.
  Caller owns any detached old bytes and must discard them on authority loss.

## Actual package scope

Official Wang1.0.11 Mac ARM64 CWANG=0 strict ownership zero 800 functions /
33 modules, two cases each Source/WBC/native all pass, no unsupported or skip.
Exact 16x16 synthetic own-game RGBA source frames, real VP8 encode and decode,
1-slot pressure drop source seq2, queue seq1/2, PTS0/66666us, discontinuity,
caller ack, explicit video-only/audio refusal, µs→ms collapse refusal,
active source/epoch rearm and revocation. Initial unpublished 17-argument
Create API passed Source but WBC refused scalar register graph; replacement
immutable nominal `LiveConfig` preserves every field and guard, final actual
all modes. Old evidence copy initially discovered as extra stale test by
root scan; moved outside the package, no product/test changes or deletions,
then exact clean scope actual. Six-row real generated v3 lock SHA256
`f4c41241017792112b5250655d614b7d0baf484a53229ca3845b793c35d7e902` unchanged
with offline Git-only check. [LiveAdapter0.1.0](https://github.com/neko233-com/BlackEngine-extension-ScreenRecording/releases/tag/live-adapter-v0.1.0) actual pure2×3 and independent installed1×3; [raw localhost](https://github.com/neko233-com/BlackEngine-extension-ScreenRecording/tree/3dec6752f9f36b6e64e12ca743a6a48745194ddd/examples/game-live-loopback) actual native VP8 16×16 two frames PTS0/66ms, explicit 33ms pressure drop and real peer ACK/final EOF; [secure localhost](https://github.com/neko233-com/BlackEngine-extension-ScreenRecording/tree/1409dae70427bee7689774c87af9f591e5932772/examples/game-live-secure-loopback) actual independent eight exact tag graph strict895/39 and native TLS1.3 same frames, cumulative ACK and reciprocal close notification, cancel before media. No physical capture, audio streaming, external broadcast or production performance.
Raw exact branch proof before stable tag; secure exact tag proof after release.
No OS capture, GPU/provider, physical device, real-time latency or external
broadcast. Secure composition is a separate fixture, not a portable secure backend.
