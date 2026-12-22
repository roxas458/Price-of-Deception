# Spawn editor boundary
OpenXRay FS.cpp uses _decompressLZ for compressed chunks; generic zlib is not a verified substitute.
The container codec preserves raw IDs and payload bytes, including compressed chunks. It does not decode ALife entities or change spawn coordinates.
CALifeSpawnRegistry loads the header from chunk 0, spawn graph from chunk 1, and validates graph GUID compatibility. Preserve all chunks and do not bypass GUID checks.
Next: build a native inspection utility using the pinned engine codec and entity serializers, then test against locally owned classic game data.
