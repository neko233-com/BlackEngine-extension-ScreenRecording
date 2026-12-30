# Developer-only synthetic game A/V timeline to finite WebM

Composes the exact immutable GameRecording0.2, Timeline0.1.1, Wang AV0.8,
Audio0.9, Streaming0.3 and optional avmux0.1 components. No duplicate encoder,
queue, muxer, product change or tag mutation. The input uses two synthetic
16×16 own-game RGBA frames and two explicit preencoded Opus packets (`f8fffe`,
20ms each, mono 48k, zero pre-skip and zero discard padding). Raw game Q31 PCM
is a metadata witness only; no relation between its content and the supplied
Opus packets is proved, no PCM-to-Opus encoder or live audio claim.

Four detached encoded leases transfer to bounded caller-owned mux inputs;
queue ack is after that local memory acceptance, not publication or network
ack. Exact rational endpoints, no gap or trim, wrong audio coverage is
refused before output. Local output `synthetic.webm` is explicit atomic-new;
a second write is refused and original bytes remain unchanged. Nothing is
uploaded or broadcast; no device, OS/GPU capture, external network, physical
or real-time throughput evidence.

## Actual qualification

Official stock Wang1.0.11 CWANG=0 on macOS ARM64; nine exact clean installed
Git generations, real generated v3 lock SHA256
`c81b2957234d713b673bf35576abaee5db96ad6cb77f72f2f2b836f003930a55`.
Strict 1278 functions / 57 modules, no diagnostics; source marker and one
representative each Source/WBC/native, no failed/skipped/unsupported. All
three generated WebM outputs exactly 483 bytes, SHA256
`c3dc2fbe80bf2950f2e494c5c2717bb5e6ad4ebba1b45930b624a955749fe6b0`.
Independent finite EBML parser and developer-only pinned FFmpeg actual
verified two VP8 packet hashes and both decoded I420 frames (768 bytes),
video PTS 0/20000 microseconds; two supplied Opus packets decoded to 1920
mono sample frames (3840 bytes signed PCM16LE), exact parity against a
separately assembled Ogg stream, audio sample PTS 0/960, 40ms total.
No codec content correspondence with the raw game PCM witness. [Actual
qualification receipt](QualificationReceipt.json), SHA256
`ab5b84103d99053f4182e6ff008b449100e147e46af3a2e53e6ba61445fbf4ea`.

## Reproduce in owned scratch

Use exact official Wang1.0.11 and the checked-in immutable dependency graph.
When distinct source revisions share an origin, acquire each named ref
separately using the official installer; do not group differing selectors
or edit the lock. Verify exact v3 pins and clean Git generations; then use
Git-only PATH with transport disabled for local get/check/test. For each
backend use a fresh owned scratch copy or move the prior `synthetic.webm`
output to a new evidence filename; the test intentionally refuses overwrite.

```sh
wang check . --ownership --json
wang run .
wang test Main.wang ExactGameTimelineFiniteWebm --exact --strict -j1 --result-json
# Move the owned output to a new evidence name before each subsequent mode.
wang test Main.wang ExactGameTimelineFiniteWebm --exact --strict -j1 --wbc --result-json
wang test Main.wang ExactGameTimelineFiniteWebm --exact --strict -j1 --native
python3 VerifyGameWebm.py <reviewed-ffmpeg-path> <owned-output.webm>
```

The independent developer oracle requires the exact reviewed macOS ARM64
FFmpeg binary SHA256
`591260c945d0eef150e3bf82b0ef988bd36a9cecc18ff05d6679617159f0a95e`;
it is never installed or required by the product/codec/runtime. The test
creates tiny synthetic output only, not checked into this example.
