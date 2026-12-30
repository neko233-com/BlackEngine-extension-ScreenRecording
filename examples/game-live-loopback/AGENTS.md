# Developer fixture boundaries

Only synthetic owned game bytes and literal localhost, no user desktop/system
mic/camera/capture or credentials; never broadcast externally. Use exact
recorded v3 source lock and official Wang1.0.11 CWANG=0. Always use actual
publisher Queue/Lease/AckSend and peer byte ACK before adapter Ack. Do not
replace the real transport with direct message bypass or fake receiver.
FFmpeg is explicit verified developer-only decoder; do not install or include
as runtime dependency. No audio, TLS, physical, performance or Full claims.
