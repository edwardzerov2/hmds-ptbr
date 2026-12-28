
"""Aplica o catálogo PT-BR à edição americana de The Tale of Two Towns."""

import argparse
import hashlib
import json
import struct
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent
BANKS = ("event_mes_data_us.bin", "mes_data_us.bin")
SOURCE_HASH = "60bd4757dd8932af5cb4ac84f8c0b805c1bdf839697d08cc5830956a23c0effb"

GLYPHS = {0x800 + i: chr(32 + i) for i in range(95)}
GLYPHS[0x83C] = "¥"

for index, letter in zip(
    bytes.fromhex(
        "7f 69 67 94 66 6c 80 81 77 98 82 65 6b "
        "9b 88 87 9e 74 89 9a 95 8f 96 99 7e 64"
    ),
    "áàâãéêíóôõúüçÁÀÂÃÉÊÍÓÔÕÚÜÇ",
    strict=True
):
    GLYPHS[0x800 + index] = letter

GLYPHS.update({
    0x2328: "\n",
    0x232B: "<PAGE>"
})

CODES = {letter: code for code, letter in GLYPHS.items()}
TOKEN = re.compile(r"<PAGE>|<0x[0-9A-F]{4}>|.", re.DOTALL)


def message_files(rom, banks):
    fnt, _, fat, _ = struct.unpack_from("<4I", rom, 0x40)
    offset, file_id = struct.unpack_from("<IH", rom, fnt)

    pos = fnt + offset
    files = {}

    while size := rom[pos]:
        pos += 1
        end = pos + (size & 127)
        name = rom[pos:end].decode("ascii")
        pos = end

        if size & 128:
            pos += 2
            continue

        if name in banks:
            start, stop = struct.unpack_from(
                "<II", rom, fat + file_id * 8
            )
            files[name] = rom[start:stop]

        file_id += 1

    return files


def read_bank(name, data):
    count, = struct.unpack_from("<I", data)
    base = 4 + count * 8

    for group in range(count):
        offset, length = struct.unpack_from(
            "<II", data, 4 + group * 8
        )

        bank = data[base + offset:base + offset + length]

        if len(bank) != length or bank[-2:] != b"\x0f\x27":
            raise ValueError(f"Bloco inválido: {name}/{group}")

        if length == 2:
            continue

        table_size, = struct.unpack_from("<I", bank)

        if not 0 < table_size <= length - 2 or table_size % 4:
            raise ValueError(f"Tabela inválida: {name}/{group}")

        starts = struct.unpack_from(
            f"<{table_size // 4}I", bank
        )

        for entry, (start, end) in enumerate(
            zip(starts, (*starts[1:], length - 2))
        ):
            if not table_size <= start <= end <= length - 2:
                raise ValueError(
                    f"Intervalo inválido: {name}/{group}/{entry}"
                )

            payload = bank[start:end].removesuffix(b"\x0e\x27")

            text = "".join(
                GLYPHS.get(word, f"<0x{word:04X}>")
                for word, in struct.iter_unpack("<H", payload)
            )

            yield f"{name}!{group}!text:{entry}", text


def encode_text(key, text):
    result = bytearray()

    for match in TOKEN.finditer(text):
        token = match.group()

        if token in CODES:
            word = CODES[token]

        elif token.startswith("<0x") and len(token) == 8:
            word = int(token[3:-1], 16)

        else:
            raise ValueError(
                f"{key}: caractere sem mapeamento {token!r} "
                f"na posição {match.start()}"
            )

        result.extend(struct.pack("<H", word))

    return result


def validate_catalog(rows):
    errors = []

    for key, row in rows.items():
        text = row["pt_BR"]

        if not text:
            continue

        for match in TOKEN.finditer(text):
            token = match.group()

            if token in CODES:
                continue

            if token.startswith("<0x") and len(token) == 8:
                continue

            errors.append({
                "id": key,
                "position": match.start(),
                "character": token,
                "unicode": f"U+{ord(token):04X}"
            })

    if errors:
        report = ROOT / "patcher-encoding-errors.json"

        report.write_text(
            json.dumps(errors, ensure_ascii=False, indent=2),
            encoding="utf-8"
        )

        for error in errors[:10]:
            print(
                f"{error['id']}: "
                f"{error['character']!r} "
                f"({error['unicode']}) "
                f"na posição {error['position']}"
            )

        raise ValueError(
            f"{len(errors)} caracteres sem mapeamento.\n"
            f"Relatório completo: {report}"
        )


def rebuild_bank(name, source, rows):
    count, = struct.unpack_from("<I", source)
    base = 4 + 8 * count

    table = bytearray(source[:base])
    body = bytearray()

    for group in range(count):
        offset, length = struct.unpack_from(
            "<II", source, 4 + 8 * group
        )

        block = source[base + offset:base + offset + length]
        new = bytearray(block)

        if length > 2:
            table_size, = struct.unpack_from("<I", block)

            starts = struct.unpack_from(
                f"<{table_size // 4}I", block
            )

            new = bytearray(block[:table_size])

            for index, (start, end) in enumerate(
                zip(starts, (*starts[1:], length - 2))
            ):
                key = f"{name}!{group}!text:{index}"
                text = rows[key]["pt_BR"]
                raw = block[start:end]

                struct.pack_into(
                    "<I", new, index * 4, len(new)
                )

                if not text:
                    new.extend(raw)
                    continue

                new.extend(encode_text(key, text))

                if raw.endswith(b"\x0e\x27"):
                    new.extend(b"\x0e\x27")

            new.extend(block[-2:])

        body.extend(bytes(-len(body) % 4))

        struct.pack_into(
            "<II", table, 4 + 8 * group,
            len(body), len(new)
        )

        body.extend(new)

    return table + body


def verify_banks(rom, rows):
    actual = dict(
        entry
        for name, bank in message_files(rom, BANKS).items()
        for entry in read_bank(name, bank)
    )

    expected = {
        key: row["pt_BR"] or row["en"]
        for key, row in rows.items()
    }

    errors = []

    for key in sorted(actual.keys() | expected.keys()):
        exp = expected.get(key)
        got = actual.get(key)

        if exp == got:
            continue

        position = next(
            (
                i
                for i, (a, b) in enumerate(
                    zip(exp or "", got or "")
                )
                if a != b
            ),
            min(len(exp or ""), len(got or ""))
        )

        errors.append({
            "id": key,
            "position": position,
            "expected": exp,
            "actual": got,
            "expected_length": len(exp or ""),
            "actual_length": len(got or "")
        })

    if errors:
        report = ROOT / "patcher-errors.json"

        report.write_text(
            json.dumps(errors, ensure_ascii=False, indent=2),
            encoding="utf-8"
        )

        for error in errors[:10]:
            print(f"\nEntrada: {error['id']}")
            print(f"Posição: {error['position']}")
            print(f"Esperado: {error['expected']!r}")
            print(f"Obtido:   {error['actual']!r}")

        raise ValueError(
            f"Falha na verificação: "
            f"{len(errors)} entradas divergentes.\n"
            f"Relatório completo: {report}"
        )

    print(f"[OK] {len(actual):,} entradas verificadas.")


def build(rom, catalog):
    if hashlib.sha256(rom).hexdigest() != SOURCE_HASH:
        raise ValueError(
            "Use o dump original de Two Towns (USA) "
            "indicado no README."
        )

    if (
        catalog["source_sha256"] != SOURCE_HASH
        or catalog["format"] != "two-towns-translation-v1"
    ):
        raise ValueError("Catálogo incompatível com a ROM.")

    print("[OK] ROM original validada.")

    rows = {
        row["id"]: row
        for row in catalog["entries"]
    }

    original = dict(
        entry
        for name, bank in message_files(rom, BANKS).items()
        for entry in read_bank(name, bank)
    )

    if (
        len(rows) != len(catalog["entries"])
        or original != {
            key: row["en"]
            for key, row in rows.items()
        }
    ):
        raise ValueError("IDs ou textos de origem divergentes.")

    print(f"[OK] {len(rows):,} entradas no catálogo.")

    print("[...] Validando caracteres da tradução...")
    validate_catalog(rows)
    print("[OK] Todos os caracteres possuem mapeamento.")

    fnt, _, fat, _ = struct.unpack_from("<4I", rom, 64)

    pos, file_id = struct.unpack_from("<IH", rom, fnt)
    pos += fnt

    used, = struct.unpack_from("<I", rom, 128)

    while size := rom[pos]:
        pos += 1

        name = rom[pos:pos + (size & 127)].decode("ascii")
        pos += size & 127

        if size & 128:
            pos += 2
            continue

        record = fat + 8 * file_id
        file_id += 1

        if name not in BANKS:
            continue

        start, end = struct.unpack_from("<II", rom, record)
        old_size = end - start

        print(f"[...] Reconstruindo {name}...")

        data = rebuild_bank(name, rom[start:end], rows)

        if len(data) > old_size:
            start = (used + 511) & ~511
            used = start + len(data)

            if (
                used > len(rom)
                or rom[start:used].count(255) != len(data)
            ):
                raise ValueError(
                    f"Espaço insuficiente para {name}."
                )

        rom[start:start + len(data)] = data

        struct.pack_into(
            "<II", rom, record,
            start, start + len(data)
        )

        print(
            f"[OK] {name}: "
            f"{old_size:,} -> {len(data):,} bytes"
        )

    if used != struct.unpack_from("<I", rom, 128)[0]:
        struct.pack_into("<I", rom, 128, used)

        crc = 0xffff

        for byte in rom[:0x15e]:
            crc ^= byte

            for _ in range(8):
                crc = (
                    (crc >> 1)
                    ^ (0xa001 if crc & 1 else 0)
                )

        struct.pack_into("<H", rom, 0x15e, crc)

        print("[OK] Cabeçalho e CRC atualizados.")

    print("[...] Verificando bancos reconstruídos...")
    verify_banks(rom, rows)


def main():
    parser = argparse.ArgumentParser(description=__doc__)

    parser.add_argument(
        "--rom", required=True, type=Path
    )

    parser.add_argument(
        "--output", required=True, type=Path
    )

    parser.add_argument(
        "--catalogo",
        type=Path,
        default=ROOT / "two-towns/portugues.json"
    )

    args = parser.parse_args()

    try:
        rom = bytearray(args.rom.read_bytes())

        build(
            rom,
            json.loads(args.catalogo.read_bytes())
        )

        with args.output.open("xb") as output:
            try:
                output.write(rom)
                output.flush()

            except OSError:
                args.output.unlink(missing_ok=True)
                raise

    except (ValueError, KeyError, OSError) as error:
        parser.exit(1, f"Erro: {error}\n")

    print(f"\nROM verificada: {args.output}")


if __name__ == "__main__":
    main()
