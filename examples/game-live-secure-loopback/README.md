# Developer-only own-game secure localhost RTMPS proof

Uses the immutable stable `live-adapter-v0.1.0` at
3304eee04403eb9577058db357fd941a74145d91, GameRecording v0.2.0,
AV v0.7.0, `streaming-v0.3.0`, and `secure-v0.4.0` (ada2af4fe82e355cac23db58a89ced0b7ea60417).
The checked-in lock is actual Wang1.0.11 v3: eight clean Git generations.
The six prior exact dependency generations were seeded in an isolated cache;
LiveAdapter and Secure immutable tags were acquired in separate official
install operations. Transport-disabled verification preserved the exact lock.
Do not float or replace these revisions. No duplicate media implementation.

`Main.wang` accepts only literal `127.0.0.1:<numeric port>`, `publish` or
`cancel`, and a bounded hex synthetic CA. It uses generated 16×16 owned game
RGBA bytes only. The independent Python peer generates temporary local
synthetic TLS certificates and listens exclusively on loopback. It requires
TLS1.3, checks handshake/AMF and encoded wire, actual cumulative peer byte ACK
before adapter acknowledgment, terminal media ACK before reciprocal close
notification, and cancellation before any media. FFmpeg is only an explicit
SHA-verified developer decoder, never a product runtime dependency; OpenSSL
is invoked solely in this local developer certificate fixture.

## Run in a caller-owned clean copy

Resolve the exact recorded v3 graph using the immutable pins (separate
acquisition for distinct same-origin revisions); keep the resolved lock and
verify afterward with Git transport disabled. With stock Wang1.0.11 CWANG=0:

```sh
wang check . --ownership
wang build . --target native --no-plugins -o ./native-output
python3 VerifyGameLiveSecure.py <native-executable> <ffmpeg-executable> <ffmpeg-sha256>
```

Do not use a real endpoint, real CA/credentials, system trust changes, user
screen/audio/capture or external broadcast. No media upload is part of this
fixture. This is native-only secure composition; separate raw fixture and
pure adapter have their own Source/WBC/native qualifications.

## Actual Mac ARM64 stock1.0.11 proof

Strict zero, 895 functions/39 modules; native executable 7,352,016 bytes,
SHA256 `3304efd643d4a320e774147ea65f3925f9ceba6f4cea5362087f82bfb9aba7ee`.
Both synthetic localhost cases actually passed:

- Publish: VP8 packets 67/96 bytes at PTS0/66666µs (wire0/66ms). Source
  frame2 at33333µs deliberately dropped under one-slot queue pressure;
  queue sequence1/2 acknowledged after real peer byte ACK378/491. End100ms
  cumulative ACK508, then reciprocal TLS close-notify. This is not durable
  remote delivery or general external network behavior.
- Independent FFmpeg decoded exactly384 bytes I420 per frame; packet and
  reconstruction hashes match the earlier raw fixture. Exact hashes in
  [QualificationReceipt.json](QualificationReceipt.json), SHA256
  `18dab40e33482019e5795d521f28eabbd37f11500450a501537de97583f7e40a`.
- Cancel: actual negotiated connection, cancellation before any media,
  269 post-handshake wire bytes; no graceful-close claim for cancellation.

Exact lock SHA256 `de452a9705781306078df57298cbfeeb9fa8f8451904ffe743815c2de1b3d1b6`.
No Source/WBC secure execution, physical capture, audio, real frame-rate,
external service, platform broad or Full qualification is claimed. This
fixture does not alter the immutable adapter or secure component releases.
