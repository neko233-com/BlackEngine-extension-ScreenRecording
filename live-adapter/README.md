# Own-game VP8 live queue adapter (development source, actual package scope)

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
with offline Git-only check. Independent external installed consumer and
actual synthetic localhost receiver pending separate proof. No OS capture,
GPU/provider, physical device, realtime latency, secure or external broadcast.
