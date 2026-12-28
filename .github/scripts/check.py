#!/usr/bin/env python3
"""Check the format of every pack, community list and source snapshot.

Run it from anywhere, with no packages to install:

    python .github/scripts/check.py

The rules follow the parsers in typin (crates/learn, crates/tools) and the
website (tools/update-packs.mjs). It checks the format only: whether a reading
or a name is right still needs a person.
"""

import hashlib
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]

HAN = r"[\u3007\u3400-\u4DBF\u4E00-\u9FFF\uF900-\uFAFF\U00020000-\U0002FFFF]"
WORD = re.compile(HAN + r"{2,10}")
# Initial, medial, final and tone, in this order. The neutral tone may also
# come first. No mark means the first tone.
SYLLABLE = re.compile(r"(?=˙?[ㄅ-ㄩ])(?:˙[ㄅ-ㄙ]?[ㄧㄨㄩ]?[ㄚ-ㄦ]?|[ㄅ-ㄙ]?[ㄧㄨㄩ]?[ㄚ-ㄦ]?[ˊˇˋ˙]?)")
FILE_NAME = re.compile(r"[a-z0-9]+(-[a-z0-9]+)*\.txt")

errors = []


def fail(path, message, line=None):
    where = path.relative_to(ROOT).as_posix()
    errors.append(f"{where}:{line}: {message}" if line else f"{where}: {message}")


def read_lines(path):
    """The stripped lines of a UTF-8 file, or nothing when it is not UTF-8."""
    try:
        text = path.read_text(encoding="utf-8-sig")
    except UnicodeDecodeError:
        fail(path, "is not UTF-8")
        return []
    return [line.strip() for line in text.split("\n")]


def field(line):
    """The key and value of a `# key：value` line."""
    match = re.fullmatch(r"#\s*([^#：:]+?)\s*[：:]\s*(.*)", line)
    return match.groups() if match else None


def check_reading(path, number, word, syllables):
    for syllable in syllables:
        if not SYLLABLE.fullmatch(syllable):
            fail(path, f"{syllable} is not a Zhuyin syllable", number)
    if len(syllables) != len(word):
        fail(path, f"{word} has {len(word)} characters but {len(syllables)} syllables", number)


def check_pack(path):
    """Check an official pack: a header, then one word and its reading per line."""
    header, words, seen = {}, set(), {}
    for number, line in enumerate(read_lines(path), 1):
        if not line:
            continue
        if line.startswith("#"):
            if not words and (found := field(line)):
                header[found[0]] = found[1]
            continue
        word, *syllables = line.split()
        if not WORD.fullmatch(word):
            fail(path, f"{word} is not a word of 2 to 10 Han characters", number)
        check_reading(path, number, word, syllables)
        entry = (word, *syllables)
        if entry in seen:
            fail(path, f"{line} is already on line {seen[entry]}", number)
        seen.setdefault(entry, number)
        words.add(word)
    for key in ("名稱", "版本", "來源", "授權", "群組", "代表詞"):
        if not header.get(key):
            fail(path, f"the header needs「# {key}：」")
    for word in header.get("代表詞", "").split():
        if word not in words:
            fail(path, f"{word} is in 代表詞 but not in the pack")
    if not words:
        fail(path, "has no words")
    return header


def check_official(folder):
    name = folder.name
    notice = folder / f"{name}.NOTICE.txt"
    if not notice.is_file() or not notice.read_bytes().strip():
        fail(notice, "is missing or empty")
    packs = {}
    for path in sorted(folder.glob("*.txt")):
        if path.name in (notice.name, f"{name}.readings.txt"):
            continue
        if not FILE_NAME.fullmatch(path.name) or not re.match(rf"{re.escape(name)}[-.]", path.name):
            fail(path, f"a pack must be named {name}.txt or {name}-<part>.txt, in lower case")
            continue
        packs[path] = check_pack(path)
    if not packs:
        fail(folder, "has no packs")
    if len({header.get("群組") for header in packs.values()}) > 1:
        fail(folder, "every pack in a folder must have the same 群組")
    names = {}
    for path, header in packs.items():
        other = names.setdefault(header.get("名稱"), path)
        if other != path:
            fail(path, f"has the same 名稱 as {other.name}")
    return packs


def check_community(path):
    """Check a community list. Words may leave out the reading."""
    if not FILE_NAME.fullmatch(path.name):
        fail(path, "the file name must be lower case with hyphens")
    header, total = {}, 0
    words, samples = set(), []

    def end_section():
        for number, word in samples:
            if word not in words:
                fail(path, f"{word} is in 代表詞 but not in its small pack", number)

    top = True
    for number, line in enumerate(read_lines(path), 1):
        if line.startswith("## "):
            end_section()
            words, samples, top = set(), [], False
        elif line.startswith("#"):
            key, value = field(line) or (None, None)
            if key == "代表詞":
                samples += [(number, word) for word in value.split()]
            elif top and key:
                header[key] = value
        elif line:
            parts = [part for part in re.split(r"[\s,，、]+", line) if part]
            if len(parts) > 1 and re.match(r"[˙ㄅ-ㄩ]", parts[1]):
                check_reading(path, number, parts[0], parts[1:])
                parts = parts[:1]
            for word in parts:
                if not WORD.fullmatch(word):
                    fail(path, f"{word} is not a word of 2 to 10 Han characters", number)
            words.update(parts)
            total += len(parts)
    end_section()
    name = header.get("名稱", "")
    if not 1 <= len(name) <= 12 or re.search(r'[\\/:*?"<>|]', name):
        fail(path, "needs「# 名稱：」with at most 12 characters that can be a file name")
    if header.get("授權", "CC0 1.0") != "CC0 1.0":
        fail(path, "lists are released under CC0 1.0")
    if not total:
        fail(path, "has no words")


def check_source(folder):
    """Check a snapshot against its SHA-256, and return the SHA-256."""
    record = folder / "source.tsv"
    if not record.is_file():
        fail(record, "is missing")
        return None
    fields = dict(line.split("\t", 1) for line in read_lines(record) if "\t" in line)
    digest = hashlib.sha256()
    for path in sorted(folder.iterdir(), key=lambda p: p.name):
        if path != record:
            digest.update(path.read_bytes())
    if fields.get("sha256") != digest.hexdigest():
        fail(record, f"sha256 does not match the files, which give {digest.hexdigest()}")
    return fields.get("sha256")


def main():
    sources = {f.name: check_source(f) for f in sorted((ROOT / "sources").iterdir()) if f.is_dir()}
    count = 0
    for folder in sorted(f for f in (ROOT / "packs").iterdir() if f.is_dir()):
        packs = check_official(folder)
        count += len(packs)
        sha256 = sources.get(folder.name)
        for path, header in packs.items():
            if sha256 and sha256 not in header.get("來源", ""):
                fail(path, "was not built from the snapshot in sources/: its 來源 has another SHA-256")
    lists = [p for p in sorted((ROOT / "community").glob("*")) if p.suffix.lower() == ".txt"]
    for path in lists:
        check_community(path)

    if errors:
        print("\n".join(errors), file=sys.stderr)
        sys.exit(f"{len(errors)} problems")
    print(f"{count} packs, {len(lists)} community lists and {len(sources)} sources are fine")


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    sys.stderr.reconfigure(encoding="utf-8")
    main()
