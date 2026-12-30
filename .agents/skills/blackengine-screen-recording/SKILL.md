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
