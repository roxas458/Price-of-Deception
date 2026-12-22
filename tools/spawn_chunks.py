"""Lossless top-level X-Ray chunk container; compressed payloads remain opaque."""
import struct
from dataclasses import dataclass

@dataclass(frozen=True)
class Chunk:
    raw_id: int
    payload: bytes

    @property
    def compressed(self):
        return bool(self.raw_id & 0x80000000)

def decode(data):
    chunks = []
    offset = 0
    while offset < len(data):
        if len(data) - offset < 8:
            raise ValueError("Incomplete header")
        raw_id, size = struct.unpack_from("<II", data, offset)
        offset += 8
        if size > len(data) - offset:
            raise ValueError("Incomplete payload")
        chunks.append(Chunk(raw_id, data[offset:offset+size]))
        offset += size
    return chunks

def encode(chunks):
    return b"".join(struct.pack("<II", c.raw_id, len(c.payload)) + c.payload for c in chunks)
