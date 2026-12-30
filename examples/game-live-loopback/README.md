# Developer-only own-game raw localhost RTMP proof

This fixture uses the independently installed `live-adapter` source at exact
3304eee04403eb9577058db357fd941a74145d91/tree
1d5b86e9d067f10f13cb1ac54fac4b30b949cfd4 and immutable GameRecording0.2,
AV0.7 and Streaming0.3. The checked-in v3 lock is the actual branch-selected
immutable source graph, not a floating update; do not replace it with an
unverified newer revision. Exact seven clean Git generations resolved with
official Wang1.0.11, subsequent transport-disabled get unchanged. The six
prior exact dependency generations were seeded; the new LiveAdapter branch
was actually acquired separately. No additional codec/queue implementation.

`Main.wang` accepts only literal `127.0.0.1:<numeric port>` and `publish` or
`cancel`. It uses synthetic generated 16×16 own-game RGBA bytes only, no user
screen/audio/desktop/window. It refuses external hosts. The separate Python
peer uses a fresh loopback listener per case, exact handshake/AMF/media wire,
real cumulative byte ACK before caller queue acknowledgment, and explicit
sequence end + EOF or cancellation before any media. The FFmpeg executable
is a developer-only independent VP8 decoding oracle passed by explicit path
and SHA256, not a product dependency or automatically installed tool.

## Reproduce in a caller-owned clean copy

Resolve the exact recorded v3 graph (use separate source acquisition for
same-origin different revisions, and no-update/transport-disabled verification
afterward). With exact official Wang1.0.11 and `CWANG=0`:

```sh
wang check . --ownership
wang test . --strict -j1
wang test . --strict --wbc -j1
wang test . --strict --native -j1
wang build . --target native --no-plugins -o ./native-output
python3 VerifyGameLiveRaw.py <native-executable> <ffmpeg-executable> <ffmpeg-sha256>
```

Only the peer may exercise the localhost fixture; it never uploads or uses
credentials. No TLS, hardware, real-time performance, audio mux/stream,
physical capture or actual external broadcast qualification.

## Actual immutable-source proof

Mac ARM64 stock official compiler, strict zero807 functions/34 modules,
independent HUD test 1 each Source/WBC/native, native binary498032 bytes
SHA256 `3464a0b71ae7aa86ed6ed680eb0ffdddb4befad919fcc603697530809f7e4a1d`.
The two localhost synthetic cases actually passed:

- Publish: actual encoded VP8 packets67/96 bytes, PTS0/66666µs (wire0/66ms),
  source frame2 deliberately dropped because one-slot queue had outstanding
  lease; queue sequence1/2 acknowledged only after actual peer byte ACK377/490,
  sequence end100ms ACK507 and actual TCP EOF.
- Independent FFmpeg decoded exactly384 bytes I420 each, SHA256
  `e6ea0ba69e1d8c323fde005b707daea20a3ae401518019436608e79975ed47ac` and
  `8ae009f3a935422b129905cb73c880a20412153a3f060426e9713b9cfe22c7b2`
  match Wang decoding of those exact encoded bytes. This is byte reconstruction
  parity, not display color-management, quality, latency or broadcast parity.
- Cancel: negotiated synthetic publisher, then TCP EOF before any media
  (268 post-handshake wire bytes).

Exact [QualificationReceipt.json](QualificationReceipt.json) SHA256
`774bc6085cd094abefd260d8cd46f974c625feb9859426cc0fd8f9f68ac9d8c9`;
lock SHA256 `19c7eae0be101e667365a840a837fb7e1aad0311918d23776a221c36117a7d0b`.
The root package's earlier exact2×3 pure scope is separate. This fixture's
actual branch source was verified before immutable component tag, no separate
post-tag runtime repetition claimed.
