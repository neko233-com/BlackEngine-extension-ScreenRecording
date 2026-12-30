# Live adapter engineering

Use official Wang1.0.11 CWANG=0 and exact v3 lock with GameRecording0.2,
AV0.7, Streaming0.3. Immutable `LiveConfig`; no >16-argument constructor,
no duplicate codec or queue, no fake nested private package alias. Explicit
video-only route, nonvideo refusal, shared microsecond capture/PTS clock and
checked RTMP timestamp conversion. Verify source/lease immediately before
caller send and ack only actual receiver confirmation. Never open network
from this package, never capture real user desktop/audio or automatically
publish. Scope actual bounded tests; no unsupported/old fallback.
