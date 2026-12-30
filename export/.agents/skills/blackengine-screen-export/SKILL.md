---
name: blackengine-screen-export
description: Export a detached BlackEngine game screenshot to real bounded PNG bytes and explicitly new local file, never overwrite or use desktop capture.
---

Use GameRecording.Screenshot for an owned tight crop, then
ScreenExport.EncodeScreenshot or ExportScreenshotNew. Check the returned
Ok/Error and digest. Only a simple portable .png leaf in caller-owned
sandbox root is accepted. Cap <=4M pixels and <=8MiB output. Do not
substitute a new codec, native driver, or path workaround.
Test in fresh isolated project roots with official Wang1.0.11 and exact
wang.lock. The independent Python fixture validates PNG CRC/filters and
straight RGBA; Python is maintainer only, not runtime.

## Data-only 0.2.0
Use exact explicit RGBA8 data/dimensions/stride and integer crop, not GameRecording nominal types. Qualify actual generated two-row WangImage+ByteCodec lock. Root and export external combined graph use same immutable named ref/commit; old export0.1 tag held, never retag. Verify no mutation/no clobber, independent PNG bytes; no device claim.
