# Screen recording CFR video export (development source)
Data only: official Wang 1.0.11 and BlackEngine>=0.5.0. Exact WangImage0.3.0
RGBA-matte baseline JPEG encoder and WangAV0.5.0 MJPEG/AVI mux; no raw frame
mislabel, audio conversion, real capture or stream transport.

`Encode` accepts same-geometry top-down strided owned RGBA frames, explicit
integer crop, relative-zero exact rational CFR PTS/durations, contiguous source
sequences and zero per-frame gaps. Bounded source+audio work and encoded
bytes; failure returns empty output. No implicit frame/audio resampling,
partial output or implicit disk write. Explicit video-only requires zero declared
source audio packets and empty PCM; audio mode requires declared source audio
and separately mixed explicit PCM16LE mono/stereo 48k beginning clip frame
zero, with exact floor sample count. Caller is responsible for truthful source
packet count, provenance and clip admission; no capture authority is granted.
Actual game Clip.ReadAt integration and independent installed source
qualification are pending, as are physical capture/codecs/broadcast.

## Actual package-local qualification
Official Wang1.0.11 Mac ARM64 stock0, exact immutable AV `v0.5.0`
`b4ac7ef707a6b0d207f99723d2263844a941a1b1`, WangImage `v0.3.0`
`978f85ecee029534fbc6a439889ff5a9a31a6683`, actual v3 generated
four-row lock SHA256 `86cfc449162204b1a4cb48f4920e8d03dac29eb1e1d2366f0e133de032910f75`
including exact transitive ByteCodec and WangJson; verified copied dependency
cache, transport-disabled locked get. Strict zero450 functions/25 modules;
2 exact original cases each Source/WBC/native, no skipped/unsupported.
Independent bounded RIFF/stream/index/PCM oracle on real two-frame AVI output
all modes byte-identical: video-only 1632 bytes
`3eb7febddefa2a37416fc1425bf298f788b11efc66a14d560aae11d400bf66b6`,
MJPEG+PCM mono 8186 bytes
`3761c824851aa9aee87a182aa32307eaef57914dc59ed4ccde456aa66e1b18ae`,
exact 3203 interleaved sample frames at48k for two 30000/1001 fps frames.
No hidden audio dropping; malformed timing/sequence/gap/audio count/bytes
refused before encoded output. Raw SHA256 strict
`64e422e4802d1fac7fc59d0b694e0b5ed5a46278d176c4df4e65887d320490ae`,
Source `805fb9b5c7afd907bb077d4de46a0dcc8c4cef0ee40b09a3ef35fba484d28ba5`,
WBC `a212b6df4b75aaf59e62e38e7b1fcfd8e459b34c7674c5314e4af633d04d298a`,
native `19c63bc2197e3321046fb428d41ce079e2d64a3faf788bc16ea5c81cfe2155ec`.
Current independent actual GameRecording Clip.ReadAt caller and raw Q31
conversion source dependency will be qualified separately before stable tag.
No physical/GPU/device, realtime encoder, browser, network or broadcast claim.

## Explicit local AVI publication
`ExportAviNew(frames,ptsUs,durationUs,sequence,missing,config,pcm16,name)`
validates a portable ASCII lowercase `.avi` leaf and config output cap≤8MiB
before `Encode`, leaving its pure 64MiB bound unchanged. Typed streaming
SHA256 before official `FileSystem.write_byte_buf_new_atomic_result`, no
overwrite, directories or upload. Use a caller-owned private sandbox; no
filesystem ACL promise. Actual final strict zero546 functions/26 modules,
new affected `LocalAviNewNoClobber` one case each Source/WBC/native, exact
prior 1632-byte AVI SHA256
`3eb7febddefa2a37416fc1425bf298f788b11efc66a14d560aae11d400bf66b6`
all three output roots, over-cap/path/device-name refusal and changed-content
same-name refusal retains existing exact digest. Raw SHA256 strict
`a0cb89bc8c95f90dd36f4410a2cb14ee288986f850e8c53dd1e17f4cb79627df`,
Source `59561f7303fac91b1f4dabc870152d3a05dae4b3e2a8fb6e265cb1ef339b4ff1`,
WBC `98ddfeb9bd30551c10c9d7f23614197a8e7d7a625c1014cbced68009e8ee0b47`,
native `2ad86ff09559b1a117edae413d2189f6a7eee0a9364475f5e491837bf848ea04`.
Prior two encoding cases exact previous source witness, unchanged Encode
implementation; not a repeated final aggregate. Current external caller
qualification and stable source release still pending.
