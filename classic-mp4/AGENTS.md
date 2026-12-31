# classic-mp4

- Wang 1.0.11; BlackEngine >=0.5.0. Independently upgradable package with exact v3 lock.
- Use the sole public GameRecording.Clip and Av finite MP4 mux. Do not add queue, parsers, encoder/decoder, or raw-to-encoded correspondence claims.
- Single local stock create-new atomic writer only; no overwrite, delete, path traversal, external service or physical capture. Prewrite failures never consume clip; postwrite ACK partial is explicit.
- Keep tiny exact fixture and distinct installed qualification; no hidden legacy fallback or runtime external codecs. See README.md.
