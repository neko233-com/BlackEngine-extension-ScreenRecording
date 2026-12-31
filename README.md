# BlackEngine Screen Recording Extension

Own-game capture, replay and distribution plumbing without desktop screen
privileges. Requires official Wang 1.0.11 and BlackEngine >=0.5.0;
the extension root has its own package version 0.2.0. Root source uses only
stock Wang, no external SDK, codec or network transport.

## Initial bounded API

- `Create(videoSlots,videoBytes,audioSlots,audioBytes,micEnabled,budget)`:
  explicit limits, aggregate <=64 MiB; video <=4 Mi pixels /16 MiB
  per packet; independent game-audio and optional already-admitted mic lane.
- `Arm(sessionGeneration,sourceGeneration,epochCaptureUs,feedKind,sourceId)`:
  exact own-game source name, clean/HUD/camera feed enum; external
  monotonic epoch in microseconds. Source generation is not OS permission.
- `SubmitVideo`: top-down RGBA8 owned bytes, exact width/height/stride,
  per-track strictly increasing sequence/capture and media PTS in
  microseconds; duration checked, video interval non-overlap is not inferred from increasing start timestamps. The recorder copies bytes before accepting.
- `SubmitAudio`: interleaved signed Q31 little-endian mono/stereo, fixed
  48 kHz, exact integer sample-frame offsets/counts. PTS/duration derive
  once from the rational frame position, not cumulative rounding.
- Ring overwrite drops oldest in that lane only; records explicit packet
  drops, missing source sequence and audio sample gaps. Invalid generation,
  bytes, overlap or time fails before mutation. Input provider never borrows
  ring storage. Bounded packet count does not claim an arbitrary duration.
- `Screenshot`: detached exact integer crop of the latest game frame,
  allowing portrait/landscape region selection. No resampling, OS screenshot,
  file write, or automatic external share.
- `Snapshot` and `Highlight`: detached owned packed bytes, packet-aligned
  time range by inclusive packet-start PTS (not sample-accurate partial packet trim), deterministic tie order video/game audio/mic. Pre/post roll
  uses caller's monotonic now and requires video through the requested end.
  Explicit truncated ring history; budget failure returns no partial clip.
  Label metadata bounded; exact per-packet discontinuities retained.
- `MatchesArmedSource` and `MatchesArmedClock`: read-only exact live identity
  checks for a caller-owned capture adapter, no new permission or rearm.
- `Clip.Peek/Backpressure/Ack/Cancel`: explicit detached packet retry
  and sink acceptance. Backpressure cannot advance the cursor. The caller
  owns the packet and may retry the same token without a second Peek.
  No encoded container, local export, publishing or livestream transmission
  is implied by this contract. `Clip.ReadAt(index)` makes an independent
  detached packet copy with token zero; no cursor advancement or ack authority,
  and out-of-range/closed/canceled reads fail closed.

Separate [data-only screenshot export](export/README.md) package own0.2.0 has current actual strided RGBA crop, PNG encode and atomic-new local file output; no nominal dependency on this root. Current shared immutable external source proof actual, see below.

Current scoped [Distribution0.1.0](https://github.com/neko233-com/BlackEngine-extension-ScreenRecording/releases/tag/distribution-v0.1.0) composes a real own-game
pre/post-roll mark with explicit `LocalHighlight` (new-only AVI then new-only
JSON, partial receipt, no multi-file atomicity) or `CallerLive` (detached raw
clip lease only, no network/codec claim). Mac4×3 and independent installed
HUD1×3 [actual receipt](https://github.com/neko233-com/BlackEngine/actions/runs/52828496036), no OS capture or automatic sharing.

Remaining actual integration: capture owned/fenced RenderGraph resource before
slot reuse; encode/mux via separately qualified media interfaces; explicit
local file output, captions/overlay composition and opt-in broadcast sink
with limits. A desktop recorder is a separate wang-screen-recorder
provider. No system speaker/mic permission, physical capture, GPU readback,
GUI, real platform or production performance claim.

## Exact caller-clocked video cadence (scoped source verification)

Use `ResolveVideoCadence(captureUs,numerator,denominator)` for an exact
relative-microsecond frame grid. Admitted rational rates are 1–240 fps,
numerator ≤240000 and denominator 1–1001. Grid boundary k is
floor(k × 1,000,000 × denominator / numerator), computed with quotient and
remainder rather than a potentially overflowing product or accumulated rounded
durations. The most recent interval containing the supplied timestamp is
returned; the final unrepresentable signed-int64 interval refuses.

`CreateVideoCadencePacer(record,VideoCadenceConfig)` binds a dedicated serial
owner to a newly armed, empty video submission cursor and exact source/feed/
session/clock identity. The caller retains that same Recorder and uses
nonreused session/source identity; no cross-instance authority is implied.
`Submit` skips already-emitted intervals without copying, observes late frames
on the current due grid without synthesizing intervening frames, and advances
only after the existing Recorder accepts owned RGBA bytes. A rejected frame can
be corrected/retried; a competing writer or stale/rearmed source refuses.
Grid skips appear as explicit source sequence gaps, distinct from the existing
replay ring's drop-oldest pressure counter. Audio remains on its independent
existing exact sample-clock path. No timer, sleep, physical clock or capture,
synthetic frame duplication, codec or network operation is added.

新的视频节拍为精确有理数微秒网格（例如 30000/1001、60000/1001、
60 和 240 fps），不累积舍入误差。过早帧不复制，延迟帧仅提交当前网格，
跳过帧形成明确序号缺口，与原回放环淘汰旧帧独立；仅在原 Recorder
成功接受后推进。会话/来源或游标变化拒绝，不负责实际时钟、GPU、录屏或
直播。本阶段已完成官方 Wang 1.1.0 Mac ARM64 定向验证（严格检查与三种执行模式各三个新增用例）；未完成安装消费者、物理帧率或全平台验收。

Scoped actual qualification: official Wang 1.1.0 macOS ARM64 compiler
SHA256 `c91f029a0c06ccb59a06b695a1cb67923c8db8f04a6536876f4df45727f9c72c`,
CWANG=0, empty PATH, one worker, exact source Git
`1d95db21ec0dd70d74257f9c6c265939309a08f1` and selected new test Git
`b2e42b9c1cb35fe8e63c20814cc3d59538c8861c`. Strict ownership: 98
functions, 3 modules, zero diagnostics. Three newly added cases passed
Source, WBC and native (3/3 each, 9 actual executions; zero failures,
skipped or unsupported, empty stderr), using the exact existing manifest
and only the affected test in an isolated temporary source harness. Includes
rational boundary/long logical clock, signed overflow refusal, early/no-copy,
late skipped sequence, existing Recorder ring eviction, rejected submission
retry, competing writer and stale source. Raw fixtures are tiny synthetic
2×2 RGBA blocks, not physical frames. Owned scratch removed. Original tests
were not rerun; historical package version/toolchain sidecar and release tags
remain unchanged. No canonical installed-consumer, physical FPS/latency,
actual GPU/OS capture, codec, network or all-target claim.

## Recorded capture timestamp offset (scoped actual)

`MeasureRecordedCaptureOffset(packet,anchor)` reports relative observed
capture time minus the corresponding media anchor, in exact integer ticks of
1/48 microsecond (48 per µs, 1000 per 48 kHz audio sample). The scope is
bounded to a 24-hour packet timeline; all products and signed differences
fit int64. Existing detached video and GameAudio packets are structurally
checked for source identity, format, duration and exact audio sample-clock
mapping. The caller explicitly chooses video presentation start, audio first
sample, or audio exclusive end sample; it must know the actual capture
timestamp meaning. Unknown or wrong anchors and microphone input refuse.
A valid sample never proves source authority, physical presentation time or
that the caller's timestamp matches its declared anchor.

`CompareRecordedCaptureOffsets(first,firstAnchor,second,secondAnchor)`
returns signed second-minus-first media distance, capture distance and offset
difference on the same session/source/feed/epoch identity. Same-track
measurements require the same anchor and advancing sequence/capture/media
time. Cross-track measurements can refer to different media positions;
the supplied media distance discloses that fact instead of pretending they
are simultaneous. These are timestamp observations, not measured hardware
drift, A/V lip sync, callback latency, PPM, clock synchronization or a
resampling command. No new clock, timer, payload copy, sample synthesis,
codec, network or permission. Detached packet metadata remains inspectable
after stop but never authorizes a new source.

时间戳诊断以 1/48 微秒整数 tick 记录，视频用呈现起点，游戏音频须明确
首样本或末样本排他边界；不知道采集时间戳含义则不应提交该诊断。24 小时
逻辑边界保证运算安全。同一 session/source/feed/epoch 内比较两个已录制
包的实际传入时间戳与媒体锚点，明确报告它们相距的媒体时间，不能把不同
时间位置的差值声称为实时音画同步、硬件漂移或延迟实测。仅靠现有数据
结构，无实际设备、采集、重采样或网络行为；当前官方 Wang 1.1.0 Mac ARM64 三项定向测试，在 Source、WBC、Native
分别全部通过。历史测试未重跑，无实际设备或安装消费者验收。

Scoped actual: official Wang 1.1.0 macOS ARM64 compiler SHA256 `c91f029a0c06ccb59a06b695a1cb67923c8db8f04a6536876f4df45727f9c72c`, CWANG=0, empty PATH, one worker. Exact additive source SHA256 `c749847cd66b7ac0272c32219fd84187b8d26945da7c86f02debe7f4b507f134` and new test SHA256 `bb0a3e79fdd9830f932e208664a948e4f8ae27ab63cc9a635e55288d54668df9`. Strict ownership 102 functions/3 modules/0 diagnostics; only three new synthetic tests each passed Source, WBC and native (9 actual executions, zero failed/skipped/unsupported). Fixtures exercise fractional 48 kHz anchors, signed cross-track distances, stale/same-track order and exact logical 24-hour boundary. All four command stderr empty, owned temporary project removed. Prior source exact unchanged prefix; original manifest, historical sidecar, old tests and release tags unchanged; old tests not staged or rerun. No physical capture, latency/drift, device, real media, codec, network, installed-consumer or other-target qualification.

## Qualification

Current root 0.2.0 exact random-read addition: official Wang 1.0.11 Mac ARM64 stock0 strict zero (80 functions/2 modules), all four original-plus-new Source/WBC/native cases pass (no skip/unsupported). Exact private raw SHA256 receipts: strict `38e06ab7c1dbb10c7b778789aa2b497bad69f77b07ce27fb68ad9157188ddd7b`; Source `98277d4054c6dfe83cacfc335648eb5094a2689599a6afc18c5390cc99c0e464`; WBC `37445e8d747414bd1b547cfa8c4de7bce9ebe014e64a75240c9ce4c334c8a64c`; native `119fe199c23f42130f24b0d2f23af08a59ab5c97ab904afc887829100025a8ba`. The final additive source/clock predicates were separately actual strict zero (82 functions/2 modules) and exact fifth affected case each Source/WBC/native, raw SHA256 strict `e9053546fc2ec268da2235ae082fd66bdb853812a5bf39ebed21620cb0f4b938`; Source `1f17c1f50f73a95e8a491fd3015433af23c898b4c9c081e7031f0619d160d273`; WBC `4edabff88311860019fbafbf082502dea85eb897ba5a411ce25ee403ea9be558`; native `2ad86ff09559b1a117edae413d2189f6a7eee0a9364475f5e491837bf848ea04`. Prior four cases retain their exact prior source witness, not a repeated aggregate. Independent installed 0.2.0 proof actual: Actual shared-ref external Linux x64 [52805281939](https://github.com/neko233-com/BlackEngine/actions/runs/52805281939): strict zero376/17, representative 1/1 each Source/WBC/native and caller marker, four v3 rows lock SHA256 `978deebd5ef4b465db57575426fd03cd36d906920a9e3245b07765a0856eaa98`, archive SHA256 `4ceeeff6e96edc1c43dd7aae742de1671066760274533f5bedc596e6fcde5374`. Root and export use same immutable shared v0.2.0 source, component tag export-v0.2.0 readback same. No physical/GPU/OS/codec video scope.

Historical root 0.1.0 actual source/tag [v0.1.0](https://github.com/neko233-com/BlackEngine-extension-ScreenRecording/releases/tag/v0.1.0) and grouped installed Linux witness [52792461195](https://github.com/neko233-com/BlackEngine/actions/runs/52792461195). This is a different immutable source, not a current 0.2.0 claim.

Actual official Wang 1.0.11 Mac ARM64 stock CWANG=0: strict root 78 functions/2 modules, test graph 83 functions/3 modules, zero ownership diagnostics; all 3 original synthetic cases independently passed Source VM, WBC and native (no skip or unsupported). Raw SHA256: root strict 6208e5a7060dcc4746e4c3f2fb4ade13f8a70dcd2a41c192226a9b95c67d951a; test strict 45dd3bfdac929d8ebe25a01dde5001234c31e90daf7fddc48f2fb07e1aa0edf4; source 7edf214d936b114f2975211c59684e59fea67894cba3fbfbaae3e19a28e60565; WBC 6115567d9e318a5d569ce66b82e5526f281599ddec3c13afa9bb84350f91ff1b; native 47b6ec4ebea58bfe9ed76684560bcc569d66e2941a2b3cdf32223f42cc3113f2.
No platform hardware required. Commands from this package root:

```sh
wang check . --ownership
wang test tests/ScreenRecording.test.wang --strict -j 1
wang test tests/ScreenRecording.test.wang --strict -j 1 --wbc
wang test tests/ScreenRecording.test.wang --strict -j 1 --native
```

## 中文

游戏自身画面与音频的录制缓冲、截图裁剪、精彩回放和推流数据边界。
时间统一为微秒，音频保留精确的48kHz采样帧索引；不会请求操作系统
录屏权限，也不会自动上传、分享或直播。编码、容器、真实图形读回和
传输需要后续独立验收。

## Scoped actual video-only live qualification

[LiveAdapter0.1.0](https://github.com/neko233-com/BlackEngine-extension-ScreenRecording/releases/tag/live-adapter-v0.1.0) actual pure2×3 and independent installed1×3; [raw localhost](https://github.com/neko233-com/BlackEngine-extension-ScreenRecording/tree/3dec6752f9f36b6e64e12ca743a6a48745194ddd/examples/game-live-loopback) actual native VP8 16×16 two frames PTS0/66ms, explicit 33ms pressure drop and real peer ACK/final EOF; [secure localhost](https://github.com/neko233-com/BlackEngine-extension-ScreenRecording/tree/1409dae70427bee7689774c87af9f591e5932772/examples/game-live-secure-loopback) actual independent eight exact tag graph strict895/39 and native TLS1.3 same frames, cumulative ACK and reciprocal close notification, cancel before media. No physical capture, audio streaming, external broadcast or production performance.

## Scoped actual two-track timeline

[A/V Timeline0.1.1](https://github.com/neko233-com/BlackEngine-extension-ScreenRecording/releases/tag/av-timeline-v0.1.1) retains the bounded own-game VP8 plus caller-supplied preencoded Opus TOC/duration-only queue, exact rational 48k sample/µs order, pressure retry and explicit gaps, no silent audio-only/video-only finish. Dependency-only AV0.8 repin, source/tests unchanged; actual Mac3×3 strict1167/54 and exact independent post-tag CameraFeed1×3 strict1169/56. [Finite game A/V→WebM composition](https://github.com/neko233-com/BlackEngine-extension-ScreenRecording/tree/ab0ad71c70180e7e182def2810a96b2e0f6e1860/examples/game-av-webm) uses stable avmux0.1 and nine exact installed Git generations; actual strict1278/57 and1×3, same483B atomic-new WebM, two synthetic 16×16 VP8 frames PTS0/20000µs and two supplied Opus packets, 40ms. Independent decoder actual complete I420768B and PCM3840B/1920 samples equal separately framed Ogg source, audio sample PTS0/960. No game PCM→Opus encoder/content correspondence, physical/device/capture, live audio, external broadcast or throughput claim.

## Actual capture-to-local-highlight composition

[Capture-to-highlight composition](https://github.com/neko233-com/BlackEngine-extension-ScreenRecording/tree/be11e784de3087435821ceca0dcd13abd7b08f99/examples/game-capture-highlight) independently installed 13 exact stable source graph, actual Linux strict883/44 and representative 1×3, two padded synthetic HUD leases copy-before-release, marked post-roll local new-only AVI1552/manifest722 exact across modes, no overwrite or stale rearm. First isolated Graph seed failed before runtime; actual direct official app Graph lock then separate Capture/Adapter resolved, no manual lock. No physical GPU/device, user media, audio or external share.


## Actual synthetic game audio and capture to local highlight

[Developer-only audiovisual composition](examples/game-capture-audio-highlight/README.md) first-run official Wang1.0.11 Mac ARM64 strict1027/46, 1×3 and independent RIFF/PCM all green: existing 13-generation handler graph plus exact **test-only** public Engine PCM source projection (not a named installed mixer). Two HUD frames and two stock mixer stereo 2400-frame blocks at common 20fps/48k cadence; local new-only AVI20900B/manifest737B exact across modes, PCM19200B and two previous JPEG payloads exact. Gap/stale/no-clobber controls; no product vendoring, physical capture, mic, live service or external publication.

## Detached clip metadata inspection (scoped actual)

`Clip.InspectAt(index)` returns immutable `RecordedPacketMetadata` for a valid detached clip row: exact session/source/feed/epoch, track/sequence, capture/media timestamps, dimensions or Q31LE sample metadata, explicit gaps and payload byte count. No payload bytes, payload allocation/copy, hashing or sink token. Index lookup is constant work independent of the payload size; the small metadata object is allocated. Unlike `Peek`, inspection does not authorize or advance the sink cursor, and unlike `ReadAt` it does not copy payload. A consumed row remains inspectable until explicit cancellation; invalid/closed/out-of-range returns `End`. An already returned metadata value remains detached after cancellation/rearm; no live authorization or payload proof. Existing Snapshot copies, Peek/ReadAt copies and Ack semantics unchanged. Scoped actual official Wang 1.1.0 macOS ARM64 compiler SHA256 `c91f029a0c06ccb59a06b695a1cb67923c8db8f04a6536876f4df45727f9c72c`, CWANG=0, empty PATH, one worker. Exact additive source SHA256 `760d6dbe83a72ed3edea6c3c9b9d18ea29dee289f525ad1571311034307f4e63`, new test SHA256 `fcbe8773945a9f4837cbb4aa6609796dcb0e47195de2d362f9b22229cdd365c9`. Strict ownership 105 functions/3 modules/0 diagnostics; new three tiny synthetic tests each Source/WBC/native 3/3 (9 actual executions, no failure/skip/unsupported). Verified all three track metadata parity, sink cursor/token unchanged, detached content copy isolation on old packet reads, source rearm and cancellation, index bounds and sequence gaps. All four command stderr empty, owned scratch removed. Old source recovered exactly by removing class and method insertions and separator; old tests not staged or rerun, original manifest/historical sidecar/tags unchanged. No physical capture, device, real media, throughput, installed-consumer or other-target claim.

面向 Agent 的录制包元数据检查，无需复制原始帧数据，不改变消费位置，不授予应答权限。已消费行仍可检查，显式取消后拒绝新检查；既有快照、读取和确认行为保持不变。仅元数据，不证明实际采集、设备或编码。

## Explicit clip backing release (scoped actual)

`Clip.Cancel()` closes the detached clip and releases its own storage and header references, not the Recorder or already returned packet copies. Repeated cancellation is idempotent; `Count` and `ByteCount` remain historical, `Remaining` remains zero and new reads/inspection/ack refuse. A fully consumed but not cancelled clip retains its indexed snapshot so ReadAt/InspectAt continue to work. `OwnedPayloadBytes()` and `OwnedHeaderCells()` report current backing lengths (zero after cancellation), not process RSS or allocator reclamation. No promise about external aliases, allocator caching or arbitrary concurrent owner mutation; use serial clip ownership. Scoped actual official Wang 1.1.0 Linux x64 compiler SHA256 `63412b8b59ceaf38681620231b38f37ca93f5346ed38fa10aa49f06042dce6fc`, Dot cloud native environment (not Kiri), CWANG=0, empty PATH, one worker. Exact source SHA256 `d018ebacbe69bc3e148cde8659fcb52a929b9d6c5c4473c87772b7ddb0bbfa88`, new test SHA256 `00ebac6c18e234f967e6c7ec0da90dcb9e719d3410b85959ff456aac6d1433b1`. Strict ownership 106 functions/3 modules/0 diagnostics; only three new selected synthetic tests each Source/WBC/native 3/3 (9 actual executions, no failure/skip/unsupported). Logical owned payload/header lengths 24/28 to zero, historical counts and detached copy intact, independent Recorder snapshot preserved; consumed-open 16/14 remains available until explicit cancel, then zero. Bad clip already empty and repeated cancel idempotent. All four command stderr empty, owned scratch removed. Prior source exact except narrow Cancel/diagnostic replacement; old tests not staged/rerun, original manifest/historical sidecar/tags unchanged. No measured physical allocation/RSS, actual device/capture, installed-consumer or other-target qualification.

显式取消释放该快照自身的缓冲区及头记录引用；已读取并独立复制的包仍可使用，Recorder 不受影响。历史计数保持不变；已消费但未取消的快照仍能按索引读取。当前拥有的长度归零，不等同于进程 RSS 或分配器实际回收量。
