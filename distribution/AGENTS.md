# Distribution engineering rules

Use exact official Wang 1.0.11, CWANG=0, BlackEngine >=0.5.0 and checked-in v3
lock. Preserve stable releases. MarkOwner is synchronous owner state, not a
capture/provider or broadcast permission. Real capture origin and monotonic
relative microseconds come from the caller. Local files are explicit portable
leaves in a caller-owned sandbox, new-only; never overwrite, auto-delete or
pretend the two writes are a transaction. CallerLive is raw detached clip
handoff, not an encoded/network route. Verify actual strict and affected
Source/WBC/native tests; no skips, old compiler or fake transport.
