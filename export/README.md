# BlackEngine game screenshot export

Separate reusable source subpackage, own version0.2.0, requiring BlackEngine
>=0.5.0 and official Wang1.0.11. Explicit data-only RGBA8 API, no dependency on
the game recorder nominal type. The sole codec authority is immutable
WangImage v0.3.0 `978f85ecee029534fbc6a439889ff5a9a31a6683`, whose transitive
ByteCodec is locked at `e5fda831df8bcdfb8f518cdf58fb2223ad042fce`. The actual official generated v3 lock SHA256 `6ada55cc86e651d8527748fb15056f90f690fc81cee7c616f7bb509372f2c4b4` contains exactly these two rows, no GameRecording dependency.

`EncodeScreenshot(data,width,height,stride,cropX,cropY,cropWidth,cropHeight,maxPixels,maxOutputBytes)`
accepts caller-owned detached, top-down, straight RGBA8 bytes with exact
stride and byte count. Checks full frame geometry and source byte capacity,
then copies only the checked integer crop rows into independent tight RGBA,
ignoring source padding. The caller explicitly admits game capture authority
before calling: for example use a successful `GameRecording.Screenshot`
packet with Video, token zero, and exact source/session provenance; pass its
own Data, Width, Height, Stride and crop `(0,0,Width,Height)` or a smaller
integer crop. No cast/nominal borrowing, desktop capture, resampling, or
provider access in this subpackage. Source input remains unchanged.

`ExportScreenshotNew(data,width,height,stride,cropX,cropY,cropWidth,cropHeight,name,maxPixels,maxOutputBytes)`
performs one explicit local atomic-new PNG write through official Wang
FileSystem. Name must be a bounded portable ASCII single leaf ending in
lowercase .png, under an already-owned private sandbox root. Rejects path
separators, traversal, absolute names, extra dot and reserved Windows device
stems. No directory creation, overwrite or automatic sharing. Exact typed
streaming SHA256 precedes publication. Returns explicit error, dimensions,
byte count and digest. Underlying atomic-new writer enforces sandbox and
destination custody; historical source/WBC POSIX modes0644, native0600 in the
same private scratch, so no uniform ACL promise.

Limits: input <=4,194,304 pixels, <=16 MiB incl padding, dimensions <=8192,
stride <=32768; output <=8 MiB and caller pixel/byte budget may be smaller.
No video/audio mux, GPU/device/OS capture, upload or broadcast claim.

## Previous immutable development scope (0.1.0 held, not a release)

Exact old tag `export-v0.1.0` remains immutable at20c2c69d. Its package-local
strict and two cases × three modes were actually green, exact 78-byte PNG
SHA256 `a66df038bbf268cf3ab27ef2d08d37a23c97c0bc8d3cdae55d530d81308f53b6`,
independent CRC/zlib/filter decode exact 1×2 RGBA `0a141e2855667788`.
However external installed graph [52797488616](https://github.com/neko233-com/BlackEngine/actions/runs/52797488616)
refused the grouped same-origin root+subdir different-tag install: Wang1.0.11
requires one exact named ref/commit per origin in a grouped install. Raw
artifact SHA256 `df932a7e7e9357f7df50dfb8bca602151b27dd66d197e9ff16d1df386c589501`.
No old release record, no retry/retag. Current data-only API intentionally
decouples that root dependency; actual external integration must select both
root and subpackage at the same shared immutable ref/commit before release.

## Current 0.2.0 scoped actual qualification

Official Wang1.0.11 Mac ARM64 stock0, exact verified installed dependency
cache copied into a fresh owned home; actual resolver generated two-row v3
lock, transport-disabled locked reread. Strict zero (340 functions/15
modules). Both tests Source/WBC/native 2/2 each, no unsupported/skip. Exact
strided crop includes padding and alpha, invalid stride, geometry, short
input/budgets and input unchanged controls. All three newly published
78-byte PNGs byte-identical with independent CRC/zlib/filter decode
`0a141e2855667788`, SHA256
`a66df038bbf268cf3ab27ef2d08d37a23c97c0bc8d3cdae55d530d81308f53b6`.
Atomic-new no clobber and invalid-leaf refusal preserved. Raw SHA256: strict
`74c14cc21da33ce629adaf90db5e245f58eabbb7157e6542f9c5345df5f39021`,
Source `c6f703f3ff5639b307d2ab6be6bcebdedbb985b48ba6d2707a2b49a53dbdb3bc`,
WBC `751e396b8b5f6db46c1506401b15292af94f9d604a6ec4b1e342ca53c3b702a6`,
native `19c63bc2197e3321046fb428d41ce079e2d64a3faf788bc16ea5c81cfe2155ec`.
External combined root/subpackage exact same immutable ref qualification actual. Actual shared-ref external Linux x64 [52805281939](https://github.com/neko233-com/BlackEngine/actions/runs/52805281939): strict zero376/17, representative 1/1 each Source/WBC/native and caller marker, four v3 rows lock SHA256 `978deebd5ef4b465db57575426fd03cd36d906920a9e3245b07765a0856eaa98`, archive SHA256 `4ceeeff6e96edc1c43dd7aae742de1671066760274533f5bedc596e6fcde5374`. Root and export use same immutable shared v0.2.0 source, component tag export-v0.2.0 readback same. No physical/GPU/OS/codec video scope.
