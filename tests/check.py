"""Check Aura's local links and paired reference records with Python 3.9+."""
import argparse
from collections import Counter
from pathlib import Path
import re
from urllib.parse import unquote, urlsplit


LIMITS = dict(A=79, B=29, C=94, V=30)


def headings(source):
    return {
        re.sub(r"[^\w -]", "", h.lower()).replace(" ", "-")
        for h in re.findall(r"^#{1,6} (.+)$", source, re.M)
    }


def links(root, paths):
    count = 0
    for path in paths:
        data = path.read_text(encoding="utf-8")
        if re.search(r"(?:/Users/|/var/folders/|/home/[^/]+/|/tmp/|[A-Z]:\\Users\\)", data):
            raise ValueError(f"Check local path in {path.name}")
        if path.suffix == ".md":
            targets = re.findall(r"\]\(([^)\n]+)\)", data)
        elif path.suffix == ".html":
            targets = re.findall(r'''(?:href|src)=["']([^"']+)["']''', data)
        else:
            targets = []
        for target in targets:
            url = urlsplit(target)
            if url.scheme in ("https", "http", "mailto", "data"):
                continue
            dst = (path.parent / unquote(url.path)).resolve() if url.path else path
            if url.scheme or url.netloc or url.path.startswith("/") or not dst.is_relative_to(root) or not dst.exists():
                raise ValueError(f"{path.name} has missing or nonportable link {target}")
            if url.fragment and dst.suffix == ".md":
                if unquote(url.fragment) not in headings(dst.read_text(encoding="utf-8")):
                    raise ValueError(f"{path.name} has missing heading {target}")
            count += 1
    return count


def check(skill):
    main = (skill / "SKILL.md").read_text(encoding="utf-8")
    if skill.name != "aura" or not re.match(r"^---\nname: aura\ndescription: .+\n---\n", main):
        raise ValueError("Expected aura/SKILL.md with a name and description")
    if "$aura" not in (skill / "agents/openai.yaml").read_text(encoding="utf-8"):
        raise ValueError("Missing Aura prompt")
    for helper in ("proof", "contrast", "motion"):
        if not (skill / "scripts" / (helper + ".py")).is_file():
            raise ValueError(f"Missing {helper}.py")
    files = sorted(p for p in skill.rglob("*") if p.suffix in (".md", ".html", ".py", ".yaml"))
    count = links(skill, files)
    root = Path(__file__).resolve().parents[1]
    if skill == (root / "skills/aura").resolve():
        count += links(root, [root / "README.md", root / "tests/scenarios.md"])

    def ids(prefix, sources):
        n = LIMITS[prefix]
        wanted = Counter(f"{prefix}{i:02d}" for i in range(1, n + 1))
        for source, pattern in sources:
            data = (skill / "references" / (source + ".md")).read_text(encoding="utf-8")
            seen = Counter(re.findall(pattern, data, re.M))
            if seen != wanted:
                raise ValueError(f"{source} missing {list(wanted-seen)}, extra {list(seen-wanted)}")
    for prefix, catalog in (("A", "atlas"), ("B", "stills")):
        ids(prefix, [(catalog, rf"^\| ({prefix}\d+) \|"),
                        ("board-study", rf"^### ({prefix}\d+) ")])
    ids("C", [("collection-c", r"^\| (C\d+) \|"), ("samples", r"^\| (C\d+) \|")])
    ids("V", [("timeline", r"^## (V\d+)$"), ("timeline", r"^\| \[(V\d+) ·")])
    refs = skill / "references"
    clips = [v for name in ("motion", "sequence")
             for v in re.findall(r"^\| (V\d+) ·", (refs / (name + ".md")).read_text(encoding="utf-8"), re.M)]
    if clips != [f"V{i:02d}" for i in range(1, LIMITS["V"] + 1)]:
        raise ValueError("Motion study rows must cover the collection in order")
    for item in refs.glob("*.md"):
        data = item.read_text(encoding="utf-8")
        for p, n in re.findall(r"(?<![#\w])([ABCV])(\d{2,})\b", data):
            if not 1 <= int(n) <= LIMITS[p]:
                raise ValueError(f"{item.name} has an out-of-range ID {p}{n}")
    stills = sum(LIMITS[k] for k in "ABC")
    print(f"{count} local links checked. {stills} still and {len(clips)} motion IDs paired.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("skill", nargs="?", type=Path, default=Path("skills/aura"))
    try:
        check(parser.parse_args().skill.resolve())
    except (OSError, ValueError) as error:
        parser.error(str(error))
