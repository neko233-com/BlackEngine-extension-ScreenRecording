# CaptureRecorder
Exact Wang1.0.11 and BlackEngine>=0.5.0, immutable named captures and lock.
Never grant capture from a constructed frame; validate exact current lease,
clock and source before copying. Caller owns staging and explicitly releases.
No OS/GPU physical claim, no codec or external publish.
