# Own-game VP8 + caller-preencoded Opus timeline (stable bounded source)

Version0.1.1, stock Wang1.0.11, BlackEngine >=0.5.0. Exact stable
GameRecording0.2, AV0.8, Audio0.9 and Streaming0.3. Dependency-only AV0.8
repin: source/tests unchanged, official separate named acquisitions and
restored full manifest generated real seven-generation v3 lock SHA256
`371c5fa705ae796b0ee18562005726469ca67cce023f4777fc9c8ecff640587c`.
The prior lock refused conflicting AV pins before regeneration; no manual edit.
Current exact package receipt `1ea9b74cb0333f23c3a85ba557898597fa2acef2db00ac5e90bade4a22f79b6e` and post-tag installed receipt
`8cc1b71773c3afe246c482c49cbe0ecdda32cd62862dd716ae377f65a75bd469`,
external v3 lock `17bfd8102e4d2f631dd002e3dcd591b43f2807f9ddc3f135ba3112877e68eff6`.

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
Historical qualified 0.1.0 source: [A/V Timeline0.1.0](https://github.com/neko233-com/BlackEngine-extension-ScreenRecording/releases/tag/av-timeline-v0.1.0) bounded own-game VP8 plus caller-supplied preencoded Opus TOC/duration only, exact rational 48k sample/µs order, pressure retry and explicit gaps, no silent audio-only/video-only finish. Actual Mac3×3 and representative independently installed exact CameraFeed source1×3, strict1140/54. No PCM audio encoder/decoder, content correspondence, mux, capture or external distribution claim.

External exact immutable branch commit d0461fc4b0e0ce3c348dfd6e3e481c0584f049ed, eight clean generations, all nine package paths exact, installed lock SHA256 `628b01635e0a6acee64d33dbe9779492698529e3f6131f063faa3c07c4631405` and receipt `176d6d61cb31ed002c8234a2360b7950969684486c051d5a74f733460415b92f`.
Stable immutable component tag points to the identical already qualified source; no separate tagged runtime repeat claimed.

## Current 0.1.1 and developer composition

[A/V Timeline0.1.1](https://github.com/neko233-com/BlackEngine-extension-ScreenRecording/releases/tag/av-timeline-v0.1.1) retains the bounded own-game VP8 plus caller-supplied preencoded Opus TOC/duration-only queue, exact rational 48k sample/µs order, pressure retry and explicit gaps, no silent audio-only/video-only finish. Dependency-only AV0.8 repin, source/tests unchanged; actual Mac3×3 strict1167/54 and exact independent post-tag CameraFeed1×3 strict1169/56. [Finite game A/V→WebM composition](https://github.com/neko233-com/BlackEngine-extension-ScreenRecording/tree/ab0ad71c70180e7e182def2810a96b2e0f6e1860/examples/game-av-webm) uses stable avmux0.1 and nine exact installed Git generations; actual strict1278/57 and1×3, same483B atomic-new WebM, two synthetic 16×16 VP8 frames PTS0/20000µs and two supplied Opus packets, 40ms. Independent decoder actual complete I420768B and PCM3840B/1920 samples equal separately framed Ogg source, audio sample PTS0/960. No game PCM→Opus encoder/content correspondence, physical/device/capture, live audio, external broadcast or throughput claim.
