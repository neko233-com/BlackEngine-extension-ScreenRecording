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
