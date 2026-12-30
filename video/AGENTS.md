# ScreenVideo
Use exact Wang 1.0.11, engine>=0.5.0, immutable codec/mux locks. No raw OS
capture, no implicit Q31 conversion, audio drop, resampling, fallback or
publication. Test tiny owned fixtures only, fresh output scratch per backend.
Explicit `ExportAviNew` only checked portable leaf, ≤8MiB, atomic new-only; no implicit save or overwrite.
