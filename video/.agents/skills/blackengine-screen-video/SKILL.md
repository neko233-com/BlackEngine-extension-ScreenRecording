---
name: blackengine-screen-video
description: Produce bounded genuine MJPEG/AVI with explicit optional PCM16 from owned strided game data.
---
Use exact Wang1.0.11 and BlackEngine>=0.5.0 with locked AV0.5 and Image0.3.
`Encode` requires relative-zero exact CFR clock arrays, contiguous sequence,
zero missing, explicit crop/stride/limits, explicit audio mode and exact
PCM16 frame coverage. Never treat Q31 as PCM16 or silently omit audio. Caller
iterates every detached Clip.ReadAt packet and verifies source, captures
actual audio frames, explicit conversion/mix; no arbitrary partial trim.
Tests produce only tiny synthetic output in fresh owned scratch. No OS/GPU
authority, realtime, broadcast or codec compatibility claim.

`ExportAviNew` checks portable .avi leaf and ≤8MiB before encode, typed
SHA256 and official atomic-new file authority; refuses existing name, no
implicit directory creation, upload or overwrite. Pure Encode remains64MiB.
