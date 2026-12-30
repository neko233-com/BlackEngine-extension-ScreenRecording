# Own-game replay and distribution adapter (development source, actual package scope)

Own version 0.1.0, exact Wang 1.0.11, BlackEngine >=0.5.0. Composes the
immutable GameRecording0.2, Highlight0.1, ClipExport0.1 and Video0.1 source
contracts; no duplicate frame ring, encoder, PCM converter or provider.

1. Select `LocalHighlight` or `CallerLive`, bind exact active session, source,
   feed and epoch using `Create`. No desktop/provider authority is granted.
2. `Mark` uses caller-relative microseconds and explicit pre/post-roll and
   packet/byte bounds. `Take` waits for actual post-roll coverage, refuses
   clock regression, stale source or truncated pre-roll. `Status`: 0 invalid,
   1 idle, 2 pending, 3 detached, 4 local write terminal, 5 cancelled/stale.
3. `CallerLive` gives the caller the existing detached raw clip and its own
   backpressure/ack lease; no local export in this route, no network/codec
   or automatic posting. Caller may explicitly cancel its owned clip.
4. `LocalHighlight` uses existing Segment/Highlight configuration and exact
   selected CFR interval within the mark. `PublishLocal` prepares bytes and
   digests first, then atomically creates each new local leaf independently:
   AVI first, JSON last. Manifest reports `mediaState=published-new-only`.
   If the media write fails neither is created by this call. If the manifest
   write fails after media success, return `MediaCreated=true`,
   `ManifestCreated=false`, exact digest/size and error; leave AVI intact.
   Do not interpret a pair as a multi-file transaction, no cleanup/overwrite.
   Captions remain metadata-only. No audio drop or fabricated source.

Use `wang get .` with the exact lock, `wang check . --ownership`, then `wang test . --strict -j1` and WBC/native variants in separate fresh
caller-owned fixture directories. Package root discovery is required for the
installed graph. Independent external source qualification remains pending. No OS capture, GPU, hardware encoder,
external broadcast, real platform/latency or Full qualification.

## Actual package scope

Official Mac ARM64 Wang1.0.11, strict ownership zero (809 functions / 40
modules), compiler-discovered four cases. Source4/4, WBC4/4 (two original
passes; two local-file cases initially hit retained Source-created output
leaves, then exact affected cases passed in clean owned leaves; prior bytes
were moved to private evidence, not deleted), native4/4. Source and fixture
unchanged between runs. Raw all three mode outputs identical: AVI 1552 B
SHA256 `cb2547ee46726874109b66a7a84607d620eea00b553753e206c9ee2a119695a5`;
JSON 717 B SHA256 `245b8f8a34284aa5e1b33b05b85f89bed4e243c01538d73c55bcd839783b836a`.
Independent RIFF/JSON confirms two 1×2 frames and exact 100000µs interval,
media digest/size and published state. On a second-file collision the same
AVI bytes were created and the original `a1b2` two bytes remained. Exact
real generated nine-row v3 lock SHA256
`36befdfd4a448b88c91364f8d4f64381003f55c50f4aa292a8a6fa36d023641e`;
separate immutable Highlight acquisition then full-manifest offline get.
No hardware capture, actual external broadcast, multi-file atomicity or
complete game runtime/physical target claim.
