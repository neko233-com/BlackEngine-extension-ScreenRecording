# Developer-only synthetic game capture to local highlight

Existing immutable RenderGraph0.1, CaptureTap0.2.1, capture-adapter0.1,
GameRecording0.2 and Distribution0.1 with its exact local encoder and
manifest dependencies. No duplicated implementation or stable tag change.
The checked-in lock is the actual official Wang1.0.11 v3 graph, 13 separate
clean installed Git generations. The first gate refused a missing direct
Graph slot after isolated Graph seed; exact direct Graph install into the app
before separate Capture/Adapter tag installs corrected the real lock. No
manual lock edit, no fake grouped resolution, no prior source/test change.

The fixture uses an own synthetic named HUD render target, two 2×2 RGBA frame
buffers, explicit padding stride64 (128 bytes each) and synthetic fence
receipts. Wrong clock and pre-fence/old lease refuse. The recorder copies
while lease is live, caller then mutates source bytes and explicitly releases;
retained/crop pixels and padding remain exact. Capture clock is shared at
8000000µs, 20fps, mark pre/post50ms, pending highlight until second frame.
Local portrait MJPEG AVI plus JSON manifest uses the existing Distribution
atomic-new per-file contract; no multi-file atomicity claim. A second mark
with same destination refuses existing media unchanged; rearm invalidates
old mark/lease. Never uses an actual GPU, OS or user content.

## Actual qualification

Official Linux x64 stock Wang1.0.11 CWANG=0 in one corrected free standard
public workflow [52839015830](https://github.com/neko233-com/BlackEngine/actions/runs/52839015830),
strict883/44 zero, one representative each Source/WBC/native, no failed/skipped/
unsupported. The exact 13-row installed lock SHA256
`75fda6c4b9fbc1bd54682c9f7e35b8f0d6cda0a8e890802e1ef65ce0feef1cee`.
Every mode actual AVI1552 bytes SHA256
`cb2547ee46726874109b66a7a84607d620eea00b553753e206c9ee2a119695a5`,
JSON722 bytes SHA256
`c7e863c92cbd02f85df1455aa57167bb1c585d18ea18866d7dcec58a0c80a3a0`.
Media exactly matches earlier scoped independent local crop fixture; canonical
manifest predicted from prior actual with only explicit source/title changed.
[Actual receipt](QualificationReceipt.json) SHA256
`5b31b1a7251e18d095e525ed31d72121ba001447cb8cede418876b2174f914a6`,
16 raw step pairs verified; initial refused run [52838358169](https://github.com/neko233-com/BlackEngine/actions/runs/52838358169)
retained before runtime, not counted as actual tests.

## Reproduction

Use a caller-owned clean scratch; resolve exact recorded dependency graph
separately by immutable selectors when origins/revisions differ, no update;
transport-disabled check after acquisition. Use the existing official
[workflow](https://github.com/neko233-com/BlackEngine/blob/95de46173e5ac2f05c9e7933b2907a34eaf09acd/.github/workflows/game-capture-highlight-composition.yml)
for exact acquisition order and custody. Then `wang check . --ownership`,
`wang test Main.wang ExactCaptureHighlightComposition --exact --strict -j1`
for Source, `--wbc` or `--native` in distinct clean caller-owned output
sandboxes (fixture itself deliberately refuses overwrite). Only local synthetic
AVI/manifest; no real capture, user audio, external transport or auto-posting.
