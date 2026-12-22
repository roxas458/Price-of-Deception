"""Inspect top-level X-Ray binary chunks without modifying the input."""
import argparse
import struct
from pathlib import Path

def inspect(data):
    offset = 0
    chunks = []
    while offset < len(data):
        if len(data) - offset < 8:
            raise ValueError("Truncated chunk header")
        raw_id, size = struct.unpack_from("<II", data, offset)
        offset += 8
        if size > len(data) - offset:
            raise ValueError("Truncated chunk payload")
        chunks.append((raw_id & 0x7fffffff, size, bool(raw_id & 0x80000000)))
        offset += size
    return chunks

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("spawn", type=Path)
    args = parser.parse_args()
    for chunk_id, size, compressed in inspect(args.spawn.read_bytes()):
        print(f"id={chunk_id} size={size} compressed={compressed}")
