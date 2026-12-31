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

For new cadence work, use the exact qualified Wang 1.1.0 target; the current
historical sidecar must not be silently repinned or treated as an installed
1.1.0 qualification. Preserve rational timestamp boundaries, checked integer
ranges, dedicated serial Recorder ownership and commit-only pacing. No
timer sleep, fabricated frames or claim of physical capture cadence. Source,
scripts, fixtures and docs must account for LF/CRLF and final-newline choices;
preserve declared Git text endings and binary bytes.

Capture offset diagnostics compare supplied relative timestamps only. Require
the caller's exact video or first/exclusive-end audio sample anchor, same
session/source/feed/epoch, bounded 24-hour arithmetic, and explicit media
distance. Unknown anchor/mic refuse; never infer physical drift, latency,
actual output clock, synchronization or resampling from these observations.


Use Clip.InspectAt for metadata-only inspection and planning; do not call
ReadAt merely to get frame dimensions or payload byte count. Inspection
never grants sink token, source permission or payload integrity evidence.
Preserve old snapshot/copy/cursor/cancellation semantics.


Explicit Clip.Cancel releases only Clip-owned backing references; historical
Count/ByteCount and existing detached packets stay valid as metadata/copies.
Consumed but open clips preserve indexed reads. Current owned lengths are
not RSS, allocator cache or a measured physical memory release. Serial owner.
