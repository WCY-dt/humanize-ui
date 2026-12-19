"""Validate the standalone skill and build its uploadable ZIP (Python 3.10+)."""

from pathlib import Path
import re
from zipfile import ZIP_DEFLATED, ZipFile, ZipInfo

ROOT = Path(__file__).resolve().parents[1]
SKILL = ROOT / "skills" / "humanize-ui"
GROUPS = {
    "references/foundations.md": (8, 3, 7),
    "references/layout.md": (9, 5, 7),
    "references/components.md": (5, 4, 8),
}
FILES = {"SKILL.md", "agents/openai.yaml", "LICENSE", *GROUPS}


def require(ok, message):
    if not ok:
        raise SystemExit(message)


def read(path):
    return path.read_text(encoding="utf-8")


def examples(doc, count):
    text = read(doc)
    rows = re.findall(r"<summary><b>(\d+)</b>.*?</summary>(.*?)</details>", text, re.S)
    require([key for key, _ in rows] == [f"{i:02}" for i in range(1, count + 1)],
            f"Check numbering in {doc.name}")
    result = {}
    for key, body in rows:
        names = []
        for picture in re.findall(r"<picture>(.*?)</picture>", body, re.S):
            sources = re.findall(r'prefers-color-scheme: (\w+)\)" srcset="([^"]+)"', picture)
            fallback = re.search(r'<img [^>]*src="docs/images/([\w-]+)-light\.png"', picture)
            require(fallback, f"Missing fallback image in {doc.name} #{key}")
            name = fallback[1]
            for theme in ("dark", "light"):
                path = f"docs/images/{name}-{theme}.png"
                require((theme, path) in sources and (ROOT / path).is_file(),
                        f"Missing {path} in {doc.name} #{key}")
            names.append(name)
        require(names, f"Missing comparison in {doc.name} #{key}")
        result[key] = names
    return result


def check():
    for item in SKILL.rglob("*"):
        require(not item.is_symlink(), f"Unexpected symlink: {item}")
    actual = {p.relative_to(SKILL).as_posix() for p in SKILL.rglob("*") if p.is_file()}
    require(actual == FILES, f"Unexpected or missing files: {actual ^ FILES}")
    require(read(ROOT / "LICENSE") == read(SKILL / "LICENSE"), "License mismatch")
    entry = read(SKILL / "SKILL.md")
    header = entry.split("---\n", 2)
    require(len(header) == 3 and not header[0], "Invalid SKILL.md front matter")
    require(f"name: {SKILL.name}" in header[1].splitlines(), "Skill name mismatch")
    require(re.search(r"^description: .+", header[1], re.M), "Missing description")
    require("$" + SKILL.name in read(SKILL / "agents/openai.yaml"), "Invalid invocation")

    docs = [ROOT / p for p in ("README.md", "README.en.md", "CONTRIBUTING.md")]
    for doc in [*docs, *SKILL.rglob("*.md")]:
        for href in re.findall(r"\]\(([^)]+)\)", read(doc)):
            if href.startswith(("https://", "#")):
                continue
            target = (doc.parent / href.split("#")[0]).resolve()
            boundary = SKILL if doc.is_relative_to(SKILL) else ROOT
            require(target.is_relative_to(boundary) and target.is_file(),
                    f"Broken or external file link in {doc}: {href}")

    next_id = 1
    for name, sizes in GROUPS.items():
        require(f"]({name})" in entry, f"Unreachable reference: {name}")
        groups = re.split(r"^## ", read(SKILL / name), flags=re.M)[1:]
        require(len(groups) == len(sizes), f"Group count changed in {name}")
        for group, count in zip(groups, sizes):
            ids = re.findall(r"^- \*\*(\d{2}) · [^*\n]+\*\*\s+\S", group, re.M)
            expected = [f"{i:02}" for i in range(next_id, next_id + count)]
            require(ids == expected, f"Check IDs in {name}: expected {expected}, got {ids}")
            require(f"{expected[0]}–{expected[-1]}" in entry, f"Stale SKILL.md range for {name}")
            next_id += count
    require(examples(docs[0], next_id - 1) == examples(docs[1], next_id - 1),
            "The two READMEs use different comparisons")
    print(f"Verified {next_id - 1} checks in {sum(map(len, GROUPS.values()))} groups.")


def package():
    output = ROOT / "dist" / f"{SKILL.name}.zip"
    output.parent.mkdir(exist_ok=True)
    payload = {f"{SKILL.name}/{path}": (SKILL / path).read_bytes() for path in sorted(FILES)}
    with ZipFile(output, "w") as archive:
        for name, data in payload.items():
            info = ZipInfo(name)
            info.create_system = 3
            info.external_attr = 0o100644 << 16
            archive.writestr(info, data, compress_type=ZIP_DEFLATED)
    with ZipFile(output) as archive:
        require(archive.namelist() == list(payload), "Unexpected ZIP structure")
        for name, data in payload.items():
            require(archive.read(name) == data, f"ZIP content mismatch: {name}")
    print(f"Packaged {len(payload)} files in {output.name}.")


if __name__ == "__main__":
    check()
    package()
