# Experimental codec adapter
Core.Initialize(name, commandLine, init_fs) and Core._destroy() are declared in xrCore.h.
_decompressLZ returns an engine-owned allocation on success. The adapter uses xr_free and serializes calls because the upstream decoder uses shared state.
The adapter is not yet compiled or invoked by the CLI. The size-prefix assumption, initialization, error paths and actual output must be validated against upstream fixtures before enabling it. Use only trusted local game files.
ALife serializers, graph reading and original character lookup remain pending.
