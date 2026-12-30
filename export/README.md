# BlackEngine game screenshot export

Separate reusable source subpackage, own version0.1.0, requiring
BlackEngine >=0.5.0 and official Wang1.0.11. Exact generated v3 lock
SHA256 `09876d99a59fbb25dada230c32ecee0d2322892d64d822efa7a7bd2a92dd41ff`
selects immutable GameRecording v0.1.0
`6d4a26589ef4c81657c8dd04f86611d86f070620`, WangImage v0.3.0
`978f85ecee029534fbc6a439889ff5a9a31a6683` and its locked transitive
ByteCodec `e5fda831df8bcdfb8f518cdf58fb2223ad042fce`.

`EncodeScreenshot(packet,maxPixels,maxOutputBytes)` accepts a detached
tight RGBA8 screenshot from the own-game recording boundary. Checks
geometry, raw byte count and explicit caller budgets; typed WangImage
produces real PNG bytes preserving straight alpha. Crop is supplied by
the existing GameRecording screenshot API; the exporter does not read
desktop, GPU or microphones.

`ExportScreenshotNew(packet,name,maxPixels,maxOutputBytes)` performs
one explicit local atomic-new PNG write through official Wang
FileSystem. Name must be a bounded portable ASCII single leaf ending
in lowercase .png in an already-owned sandbox root; rejects path
separators, traversal, absolute names, extra dot and reserved Windows
device stems. Never creates directories or overwrites an existing
path. Exact digest uses typed streaming SHA256 before filesystem
publication. Returns explicit error, dimensions, byte count and digest.
Underlying official atomic-new writer enforces sandbox and destination
custody; this adapter is not OS capture permission or a sandbox bypass. Use an application-owned private sandbox root for sensitive exports; actual synthetic POSIX file modes differed (Source/WBC 0644, native 0600 under the same private owned scratch policy), so this adapter does not promise uniform file ACLs.

Limits: <=4,194,304 pixels and <=8 MiB encoded output (official atomic
writer limit), caller can choose smaller limits. Unsupported size fails
closed; no arbitrary full-HD/4K throughput promise. No video encoder,
mux, audio export, screenshots outside owned game targets, automatic
upload, livestream or external publishing. MJPEG/video mux requires
separately actual verified media source.

## Actual qualification

Official Wang1.0.11 Mac ARM64 stock0, exact tag-installed dependencies,
clean source and transport-disabled locked re-read. Strict zero
(369 functions/16 modules root; 372/17 tests). Two exact synthetic
tests independently Source, WBC and native. Real new PNG output in
three fresh owned scratch roots: 78 bytes, exact SHA256
`a66df038bbf268cf3ab27ef2d08d37a23c97c0bc8d3cdae55d530d81308f53b6`,
all three byte-identical. Independent Python standard-library CRC/zlib
filter decode reproduced exact 1×2 RGBA `0a141e2855667788`. Existing
destination refusal retained identical bytes, invalid leaf names
refused. No device, GUI, real capture, video or production claim.

Raw SHA256: strict root `bc23816ac4fe94269959dee89926ba143c84258da6e7d7ac3ae41e3d04a66570`;
test strict `cbf19704b8c434356112ae15bf6c4d5b6d4cb8f948441c39800deb1fef1054ca`;
Source `35ef4761d623893b044028cae71bdde1966198868f95bf831b4c9da2ac7ac9fa`;
WBC `41a6bbfb4fccb8ad0a082d09db231fffbaf5f40d8d76b8e88664ec8b9d36fde0`;
native `19c63bc2197e3321046fb428d41ce079e2d64a3faf788bc16ea5c81cfe2155ec`.

Run tests only in a fresh owned scratch package root: the second case
intentionally refuses if `capture-proof.png` already exists, and leaves
the new fixture for the independent oracle. Do not delete/overwrite a
user's file to run the test.

```sh
wang get .
wang check . --ownership
wang test tests/ScreenExport.test.wang --strict -j 1
python3 tests/fixtures/VerifyPng.py capture-proof.png
```
Use a separate fresh owned path for each other backend.
