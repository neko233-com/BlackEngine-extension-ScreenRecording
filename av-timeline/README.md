# Own-game VP8 + caller-preencoded Opus timeline (actual development source)

Version0.1.0, stock Wang1.0.11, BlackEngine >=0.5.0. Uses exact stable
GameRecording0.2, AV0.7, Audio0.9 and Streaming0.3. The v3 lock is real;
seven immutable installed Git generations, acquisition of Audio0.9 separately
from prior exact seeded graph, transport-disabled get unchanged.

- `Create(record, Config)` requires explicit selected preencoded Opus and
  exact armed session/source/feed/sourceId/capture epoch. Tight aligned16
  RGBA8 video, bounded pixel/packet/queue slots and bytes, mono/stereo coded
  audio selection. No OS or external permission authority is granted.
- `OfferVideo` validates source identity/sequence/capture/PTS/duration; direct
  stable BT.601 limited conversion and intra VP8 encoding. `OfferOpus` needs
  an actual detached own-game GameAudio Q31 packet as sample/timestamp/owner
  witness plus independently supplied preencoded Opus bytes. Audio0.9 validates
  bounded TOC/frame structure and exact 48k frame duration. Coded TOC mono or
  stereo flag must match the raw packet/config in this intentionally narrow
  admission (general Opus streams may use other channel coding choices).
  No PCM→Opus encoding, decoded correspondence/content authentication, voice
  or microphone admission. No fallback or omitted audio.
- Video PTS/DTS uses exact µs (scale1000000); audio exact sample ticks at
  48000. Packet starts are globally increasing in rational time: compare
  videoµs×48 with sampleIndex×1000 (24h cap), video before audio at equal
  time, first packet from each track starts at zero. No rounded-ms collapse
  or drift; exact per-track end/sequence/capture, gaps explicitly indicated.
  Caller must offer in this order; this is not a reordering or jitter buffer.
- Pressure returns zero without consuming source/timeline/queue sequence or
  overwriting the detached lease. Caller may retry exact packet; if caller
  deliberately skips, next accepted sequence/time gap is explicit (not
  reconstructed). No hidden drop or audio silence insertion. One existing
  typed queue owner, one detached lease and caller-controlled exact ack.
  `ValidateLease` must be checked immediately before sink acceptance.
- `Finish(record, allowGaps)` only succeeds with both tracks admitted,
  identical exact rational end, no pending packets/lease, and explicit opt-in
  if a gap was accepted. `Cancel` retires queue but is not completion. Stale
  rearm/close invalidates the owner and old detached sink bytes must be
  discarded. No container mux or network publisher, external service,
  physical provider, encoder performance or production claim.

## Actual package qualification

Stock official Wang1.0.11 Mac ARM64 CWANG=0 strict ownership zero, 1138
functions/52 modules; three exact cases per Source/WBC/native, no failed,
skipped or unsupported. Two real 16×16 VP8 frames with independent Wang
VP8 decode, caller supplied known preencoded mono TOC packet `f8fffe` (960
48k samples; framing only, not decoded audio), exact alternating track
scales, malformed/duration/coded-channel/mic refusal, pressure retry without
cursor advance, stale generation, rational 961 samples = 20020+5/6µs vs
video20020µs, accepted explicit gaps, and exact endpoint mismatch refused
regardless of gap opt-in. Actual explicit aligned two-track completion.
Lock SHA256 `cb469e0b7f1e810d2523978632ed2489ce4757a9f3b5475d24673c8febeeea68`;
actual private raw receipt SHA256
`7e3041ca2c914769c7f67e1673cbc736815e4c31e4a6961bccc384de9824ce39`.
Independent installed external qualification pending; no tag claim yet.
