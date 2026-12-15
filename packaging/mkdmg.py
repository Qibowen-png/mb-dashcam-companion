#!/usr/bin/env python3
"""Build a mountable read-only UDIF disk image (.dmg) on Linux.

The data fork is a GPT disk image containing a single Apple_HFS partition.
Resource fork is the standard blkx table describing each region as a raw
(uncompressed) chunk, and the file ends with a koly trailer.
"""
import base64
import plistlib
import struct
import sys
import uuid
import zlib

SECTOR = 512
TYPE_ZERO = 0x00000000
TYPE_RAW = 0x00000001
TYPE_END = 0xFFFFFFFF


def crc32(data: bytes) -> int:
    return zlib.crc32(data) & 0xFFFFFFFF


def make_blkx(first_sector: int, sector_count: int, chunks) -> bytes:
    """chunks: list of (type, sector, count, offset, length)."""
    out = struct.pack(">4sIQQQII", b"mish", 1, first_sector, sector_count, 0, 0x100000, 0)
    out += b"\0" * 24
    out += struct.pack(">II", 2, 32) + b"\0" * 128
    out += struct.pack(">I", len(chunks))
    for ty, sn, sc, off, ln in chunks:
        out += struct.pack(">IIQQQQ", ty, 0, sn, sc, off, ln)
    return out


def build_blkx_entries(mbr, gpt, hfs):
    total_sectors = 40 + len(hfs) // SECTOR + 1 + 32 + 1
    entries = []

    def add(name, ident, first, count, chunks):
        entries.append({
            "Attributes": "0x0050",
            "CFName": name,
            "Data": make_blkx(first, count, chunks),
            "ID": str(ident),
            "Name": name,
        })

    add("Protective Master Boot Record (MBR : 0)", -1, 0, 1,
        [(TYPE_RAW, 0, 1, 0, SECTOR), (TYPE_END, 1, 0, SECTOR, 0)])
    add("GPT Header (Primary GPT Header : 1)", 0, 1, 1,
        [(TYPE_RAW, 0, 1, SECTOR, SECTOR), (TYPE_END, 1, 0, 2 * SECTOR, 0)])
    add("GPT Partition Data (Primary GPT Table : 2)", 1, 2, 32,
        [(TYPE_RAW, 0, 32, 2 * SECTOR, 32 * SECTOR),
         (TYPE_END, 32, 0, 34 * SECTOR, 0)])
    add("(Apple_Free : 3)", 2, 34, 6,
        [(TYPE_ZERO, 0, 6, 34 * SECTOR, 0), (TYPE_END, 6, 0, 34 * SECTOR, 0)])
    add("Dashcam Viewer (Apple_HFS : 4)", 3, 40, len(hfs) // SECTOR,
        [(TYPE_RAW, 0, len(hfs) // SECTOR, 40 * SECTOR, len(hfs)),
         (TYPE_END, len(hfs) // SECTOR, 0, 40 * SECTOR + len(hfs), 0)])
    tail_off = 40 * SECTOR + len(hfs)
    add("(Apple_Free : 5)", 4, 40 + len(hfs) // SECTOR, 1,
        [(TYPE_ZERO, 0, 1, tail_off, 0), (TYPE_END, 1, 0, tail_off, 0)])
    add("GPT Partition Data (Backup GPT Table : 6)", 5, 40 + len(hfs) // SECTOR + 1, 32,
        [(TYPE_RAW, 0, 32, tail_off + SECTOR, 32 * SECTOR),
         (TYPE_END, 32, 0, tail_off + 33 * SECTOR, 0)])
    add("GPT Header (Backup GPT Header : 7)", 6, total_sectors - 1, 1,
        [(TYPE_RAW, 0, 1, tail_off + 33 * SECTOR, SECTOR),
         (TYPE_END, 1, 0, tail_off + 34 * SECTOR, 0)])
    return entries, total_sectors


def make_gpt(hfs: bytes, vol_name: str = "Dashcam Viewer"):
    hfs_sectors = len(hfs) // SECTOR
    first_lba = 40
    last_lba = first_lba + hfs_sectors - 1
    total_sectors = last_lba + 1 + 1 + 32 + 1
    disk_guid = uuid.uuid4().bytes_le
    part_guid = uuid.uuid4().bytes_le
    hfs_type = uuid.UUID("48465300-0000-11AA-AA11-00306543ECAC").bytes_le

    # Protective MBR
    mbr = bytearray(SECTOR)
    mbr[446 + 4] = 0xEE
    struct.pack_into("<I", mbr, 446 + 8, 1)
    struct.pack_into("<I", mbr, 446 + 12, min(total_sectors - 1, 0xFFFFFFFF))
    mbr[510:512] = b"\x55\xaa"

    # Partition entry array
    entries = bytearray(32 * SECTOR)
    struct.pack_into("<16s16sQQQ72s", entries, 0, hfs_type, part_guid,
                     first_lba, last_lba, 0,
                     vol_name.encode("utf-16-le").ljust(72, b"\0"))
    entries_crc = crc32(bytes(entries))

    def header(current, backup, array_lba):
        h = struct.pack("<8sIIIIQQQQ16sQIII", b"EFI PART", 0x00010000, 92, 0, 0,
                        current, backup, 34, total_sectors - 34,
                        disk_guid, array_lba, 128, 128, entries_crc)
        h += b"\0" * (92 - len(h))
        crc = crc32(h)
        return h[:16] + struct.pack("<I", crc) + h[20:] + b"\0" * (SECTOR - 92)

    primary = header(1, total_sectors - 1, 2)
    backup = header(total_sectors - 1, 1, total_sectors - 33)

    disk = bytearray()
    disk += mbr
    disk += primary
    disk += entries
    disk += b"\0" * (6 * SECTOR)          # free space 34..39
    disk += hfs
    disk += b"\0" * SECTOR                # free sector
    disk += entries                       # backup table
    disk += backup
    assert len(disk) // SECTOR == total_sectors, (len(disk) // SECTOR, total_sectors)
    return bytes(disk), total_sectors


def build(hfs_path: str, out_path: str, vol_name: str = "Dashcam Viewer"):
    hfs = open(hfs_path, "rb").read()
    assert len(hfs) % SECTOR == 0
    disk, total_sectors = make_gpt(hfs, vol_name)

    entries, _ = build_blkx_entries(None, None, hfs)
    plist = {
        "resource-fork": {
            "blkx": [
                {k: v for k, v in e.items() if k != "Data"}
                | {"Data": e["Data"]}
                for e in entries
            ]
        }
    }
    xml = plistlib.dumps(plist, fmt=plistlib.FMT_XML)

    data_fork_len = len(disk)
    xml_offset = data_fork_len
    xml_len = len(xml)

    koly = bytearray(512)
    koly[0:4] = b"koly"
    struct.pack_into(">I", koly, 4, 4)              # version
    struct.pack_into(">I", koly, 8, 512)            # header size
    struct.pack_into(">I", koly, 12, 1)             # flags
    struct.pack_into(">Q", koly, 16, 0)             # running data fork offset
    struct.pack_into(">Q", koly, 24, 0)             # data fork offset
    struct.pack_into(">Q", koly, 32, data_fork_len)
    struct.pack_into(">Q", koly, 40, 0)             # rsrc fork offset
    struct.pack_into(">Q", koly, 48, 0)             # rsrc fork length
    struct.pack_into(">I", koly, 56, 1)             # segment number
    struct.pack_into(">I", koly, 60, 1)             # segment count
    struct.pack_into(">II", koly, 80, 2, 32)        # data checksum: CRC32
    struct.pack_into(">I", koly, 88, crc32(disk))
    struct.pack_into(">Q", koly, 216, xml_offset)
    struct.pack_into(">Q", koly, 224, xml_len)
    struct.pack_into(">II", koly, 352, 2, 32)       # master checksum: CRC32
    struct.pack_into(">I", koly, 488, 1)            # image variant
    struct.pack_into(">Q", koly, 492, total_sectors)

    body = disk + xml
    master = crc32(body + bytes(koly[:352]))
    struct.pack_into(">I", koly, 360, master)

    with open(out_path, "wb") as f:
        f.write(body)
        f.write(bytes(koly))

    print(f"wrote {out_path}: data={data_fork_len} xml={xml_len} "
          f"sectors={total_sectors} master={master:08x}")


if __name__ == "__main__":
    build(sys.argv[1], sys.argv[2])
