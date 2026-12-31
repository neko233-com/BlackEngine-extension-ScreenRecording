# classic-mp4

- Wang 1.0.11; BlackEngine >=0.5.0. Independently upgradable package with exact v3 lock.
- Use the sole public GameRecording.Clip and Av finite MP4 mux. Do not add queue, parsers, encoder/decoder, or raw-to-encoded correspondence claims.
- Single local stock create-new atomic writer only; no overwrite, delete, path traversal, external service or physical capture. Prewrite failures never consume clip; postwrite ACK partial is explicit.
- Keep tiny exact fixture and distinct installed qualification; no hidden legacy fallback or runtime external codecs. See README.md.
- Explicit caller trim only (one AAC priming AU and declared final remainder) uses the same witness/file/ACK authority; coded AAC unit count differs from audible raw witness count. Preserve no-trim profile and prior immutable evidence.
- Nonzero window requires caller absolute sample and sequence anchors, inclusive selection cutoff exclusiveEndFloor−1 and exact complete witness endpoints; same stock atomic/ACK authority. Do not slice or infer timelines.
