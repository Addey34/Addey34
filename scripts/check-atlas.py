#!/usr/bin/env python3
"""Verify the sealed Atlas profile in a private candidate or the public checkout."""
import argparse
import hashlib
import json
import posixpath
import re
from pathlib import Path, PurePosixPath
from urllib.parse import unquote
import xml.etree.ElementTree as ET

PAGES = ("README.md", "experiences/technical-index.md", "experiences/evidence-map.md",
         "experiences/engineering-method.md", "experiences/public-evidence.md")
NS = "{http://www.w3.org/2000/svg}"
LINK = re.compile(r'(?:href|src|srcset)="([^"]+)"|\]\(([^)]+)\)')
OBSOLETE = re.compile(r"observatory-stl|action-geometry|action-model|\.stl\b", re.I)

def require(condition, message):
    if not condition:
        raise SystemExit(message)

def git_blob(data):
    return hashlib.sha1(b"blob " + str(len(data)).encode("ascii") + b"\0" + data).hexdigest()

def anchors(text):
    seen = {}
    out = set()
    for title in re.findall(r"^#{1,6} (.+)$", text, re.M):
        base = re.sub(r"[^\w -]", "", title.lower()).replace(" ", "-")
        i = seen.get(base, 0)
        seen[base] = i + 1
        out.add(f"{base}-{i}" if i else base)
    return out

def verify(root, manifest):
    records = manifest["files"]
    require(manifest["schemaVersion"] == 1 and manifest["profile"] == "Atlas", "Wrong manifest")
    paths = {r["path"] for r in records}
    require(len(paths) == len(records) == 32, "Unexpected payload or duplicates")
    require(set(PAGES) == {p for p in paths if p.endswith(".md")}, "Unexpected Markdown pages")
    require(not any(OBSOLETE.search(p) for p in paths), "Obsolete geometry payload")
    texts = {}
    svg_count = 0
    byte_count = 0
    for row in records:
        name = row["path"]
        pure = PurePosixPath(name)
        require(not pure.is_absolute() and ".." not in pure.parts and str(pure) == name, f"Unsafe path {name}")
        path = root / name
        require(path.is_file() and not path.is_symlink() and path.resolve().is_relative_to(root.resolve()),
                f"Missing or unsafe {name}")
        data = path.read_bytes()
        byte_count += len(data)
        require(git_blob(data) == row["gitBlob"], f"Blob mismatch: {name}")
        text = data.decode("utf-8")
        if name.endswith(".md"):
            texts[name] = text
        elif name.endswith(".svg"):
            svg_count += 1
            doc = ET.fromstring(text)
            require(doc.tag == NS + "svg" and doc.get("viewBox"), f"Invalid SVG root {name}")
            require((doc.findtext(NS + "title") or "").strip(), f"No SVG title {name}")
            require(not re.search(r"<!DOCTYPE|<!ENTITY", text, re.I), f"Unsafe XML {name}")
            ids = [node.get("id") for node in doc.iter() if node.get("id")]
            require(len(ids) == len(set(ids)), f"Duplicate SVG IDs {name}")
            for node in doc.iter():
                local = node.tag.rsplit("}", 1)[-1]
                require(local not in {"script", "foreignObject", "animate", "animateMotion",
                                      "animateTransform", "set", "iframe"}, f"Active SVG element {name}")
                for key, value in node.attrib.items():
                    attr = key.rsplit("}", 1)[-1]
                    require(not attr.lower().startswith("on"), f"Event attribute {name}")
                    if attr in {"href", "src"}:
                        require(value.startswith("#") and value[1:] in ids, f"External SVG reference {name}")
            for ref in re.findall(r"url\(#([^)]+)\)", text):
                require(ref in ids, f"Unresolved SVG paint reference {name}: {ref}")
            require(not re.search(r"@import|@keyframes|url\(\s*['\"]?(?:https?:|//|data:)", text, re.I),
                    f"Unexpected CSS dependency or animation {name}")
        else:
            require(False, f"Unexpected payload type {name}")
    internal = fragments = external = 0
    for name, text in texts.items():
        require(not OBSOLETE.search(text), f"Obsolete geometry link in {name}")
        require(text.count("<details>") == text.count("</details>"), f"Unbalanced details {name}")
        for image in re.findall(r"<img\b[^>]*>", text):
            require(re.search(r'\balt="[^"]*"', image), f"Missing image alt in {name}")
        for match in LINK.finditer(text):
            value = match.group(1) or match.group(2)
            if re.match(r"^(https?://|mailto:)", value):
                external += 1
                continue
            require(not re.match(r"^[a-z][a-z0-9+.-]*:|^//|^/", value, re.I), f"Unsafe link {name}: {value}")
            rel, sep, frag = value.partition("#")
            dest = posixpath.normpath(posixpath.join(posixpath.dirname(name), unquote(rel))) if rel else name
            require(dest in paths, f"Broken relative link: {name} -> {value}")
            internal += 1
            if sep:
                require(dest in texts and unquote(frag) in anchors(texts[dest]), f"Broken anchor: {name} -> {value}")
                fragments += 1
    require("## Additional work and explorations" in texts[PAGES[2]], "Missing additional work")
    require("## Technology inventory" in texts[PAGES[1]], "Missing technical inventory")
    capabilities = texts[PAGES[1]].split("## Previous projects", 1)[0]
    require(len(re.findall(r"^### ", capabilities, re.M)) == 27, "Capability count changed")
    require(len(re.findall(r"^### ", texts[PAGES[2]], re.M)) == 6, "Case count changed")
    steps = re.findall(r"<strong>([1-9])\. ", texts[PAGES[3]])
    require(steps == list("123456789"), "Method steps changed")
    rows = re.findall(r"^\| (2026-\d\d-\d\d) \| (\d+) \| (\d+) \| (\d+) \| (\d+) \|", texts[PAGES[4]], re.M)
    require(len(rows) == 28 and len({row[0] for row in rows}) == 28, "Activity row count changed")
    totals = [sum(int(row[i]) for row in rows) for i in range(1, 5)]
    require(totals == [114, 0, 67, 52] and sum(totals) == 233, "Activity totals changed")
    require(internal == 216 and fragments == 91 and external == 47, "Reference counts changed")
    print(json.dumps({"files": len(paths), "svg": svg_count, "payloadBytes": byte_count,
                      "internalReferences": internal, "fragmentReferences": fragments,
                      "externalOccurrences": external, "activityTotals": totals,
                      "scope": "source and integrity only; no browser or live endpoint check"}, indent=2))

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, required=True)
    parser.add_argument("--manifest", type=Path, required=True)
    args = parser.parse_args()
    verify(args.root, json.loads(args.manifest.read_text(encoding="utf-8")))
