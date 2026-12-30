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
