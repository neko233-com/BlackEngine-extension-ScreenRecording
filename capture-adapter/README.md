# Own-game capture lease adapter (development)
Named CaptureTap0.2.1 / Graph0.1 and root GameRecording0.2 dependencies.
Exact live lease, owner/source/session/feed and armed recorder clock and exact CaptureTap clock checked;
caller supplies shared capture epoch, adapter rebases CaptureUs once and
retains original relative PTS/duration within checked cadence. Validated
strided RGBA8 copied into recorder's fixed owner ring before return. Caller
retains/release staging lease explicitly (including rejection policy). Only
Scene->clean and HUD->HUD admitted; Overlay is not silently camera. No raw
provider or OS desktop consent, no real GPU authenticity or encoder claim.
Actual immutable installed combined graph and synthetic tests pending.

The development lock is an exact expected v3 pin document pending real resolver reproduction on the free public target; not yet a generated qualification receipt. Graph and Capture share one origin at different immutable revisions and must be acquired separately on 1.0.11. No compatibility fallback.
