#!/usr/bin/env python3
"""Validate the Alien Force Omnitrix pet repository (store index, pack, zip, checksum and docs assets).

Standard library only. Run from anywhere:

    python3 tools/validate.py

Exit code 0 when everything passes, 1 when any check fails.
"""
from __future__ import annotations

import hashlib
import json
import re
import struct
import sys
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PET_DIR = ROOT / "pets" / "alienforce"
PACK_DIR = PET_DIR / "pack"
DIST_ZIP = ROOT / "dist" / "alienforce.zip"
CHECKSUM_FILE = ROOT / "dist" / "alienforce.zip.sha256"
REPO_SLUG = "RDNRDEV/alienforce-pet"

EXPECTED_ALIENS = {
    "toAlienX": "Alien X",
    "toBigChill": "Big Chill",
    "toBrainstorm": "Brainstorm",
    "toChromastone": "Chromastone",
    "toEchoEcho": "Echo Echo",
    "toGoop": "Goop",
    "toHumungousaur": "Humungousaur",
    "toJetray": "Jetray",
    "toLodestar": "Lodestar",
    "toNanomech": "Nanomech",
    "toRath": "Rath",
    "toSpidermonkey": "Spidermonkey",
    "toSwampfire": "Swampfire",
    "toMurkUpchuck": "Murk Upchuck",
}
ALIEN_SLUGS = [
    "alienx", "bigchill", "brainstorm", "chromastone", "echoecho", "goop",
    "humungousaur", "jetray", "lodestar", "nanomech", "rath", "spidermonkey",
    "swampfire", "murkupchuck",
]
REMOVED_ALIENS = {
    "toCannonbolt": "cannonbolt",
    "toDiamondhead": "diamondhead",
    "toGhostfreak": "ghostfreak",
    "toHeatblast": "heatblast",
    "toWayBig": "waybig",
    "toWildmutt": "wildmutt",
}
EXPECTED_ANIMATIONS = 40
EXPECTED_FRAMES = 221
EXPECTED_SPECIAL_FRAMES = 19
EXPECTED_ZIP_SIZE = 4910161
EXPECTED_ZIP_SHA = "4c81d07f6fa222fe5a335451f27ce8e2d5d096f35dd766ab32092cb372d6fccb"
REQUIRED_STATES = [
    "idle", "thinking", "working", "juggling", "sweeping",
    "notification", "attention", "error", "sleeping", "waking",
]
REQUIRED_REACTIONS = ["tapLeft", "tapRight", "tickle", "annoyed", "drag"]
DOC_ASSETS = [
    "banner.png", "demo.gif", "aliens-grid.png", "social-preview.png", "index.html",
    "favicon.svg",
] + [f"aliens/{slug}.png" for slug in ALIEN_SLUGS]

errors: list[str] = []
warnings: list[str] = []


def check(cond: bool, message: str) -> bool:
    if not cond:
        errors.append(message)
    return cond


def sha256_bytes(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as fh:
        for chunk in iter(lambda: fh.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()


def png_info(data: bytes, label: str) -> tuple[int, int] | None:
    if len(data) < 24 or data[:8] != b"\x89PNG\r\n\x1a\n":
        errors.append(f"{label}: not a PNG file")
        return None
    if data[12:16] != b"IHDR":
        errors.append(f"{label}: PNG missing IHDR chunk")
        return None
    w, h = struct.unpack(">II", data[16:24])
    check(w > 0 and h > 0, f"{label}: invalid PNG dimensions {w}x{h}")
    return w, h


def check_png_file(path: Path, label: str) -> tuple[int, int] | None:
    if not path.is_file():
        errors.append(f"{label}: missing file {path.relative_to(ROOT)}")
        return None
    return png_info(path.read_bytes(), label)


def validate_store_and_index() -> tuple[dict, dict]:
    # --- store.json ---
    store_path = PET_DIR / "store.json"
    store: dict = {}
    if check(store_path.is_file(), "pets/alienforce/store.json: missing"):
        try:
            store = json.loads(store_path.read_text(encoding="utf-8"))
        except Exception as exc:  # noqa: BLE001
            errors.append(f"store.json: invalid JSON: {exc}")
    if store:
        for key in ["id", "name", "version", "description", "authors", "license"]:
            check(bool(store.get(key)), f"store.json: missing field '{key}'")
        check(store.get("id") == "alienforce", "store.json: id must be 'alienforce'")
        check(store.get("name") == "Alien Force Omnitrix", "store.json: name must be 'Alien Force Omnitrix'")
        check(store.get("version") == "1.1.0", "store.json: version must be '1.1.0'")
        check("14 Alien Force forms" in str(store.get("description", "")), "store.json: description must mention 14 Alien Force forms")
        check(len(str(store.get("description", ""))) <= 300, "store.json: description longer than 300 chars")
        check(store.get("authors") and isinstance(store["authors"], list), "store.json: authors must be a non-empty list")
        check(store.get("source") == f"https://github.com/{REPO_SLUG}",
              "store.json: unexpected source URL")

    # --- index.json ---
    index: dict = {}
    index_path = ROOT / "index.json"
    if check(index_path.is_file(), "index.json: missing"):
        try:
            index = json.loads(index_path.read_text(encoding="utf-8"))
        except Exception as exc:  # noqa: BLE001
            errors.append(f"index.json: invalid JSON: {exc}")
    if index:
        check(index.get("format") == "antigem-pet-index", "index.json: wrong format")
        check(index.get("format_version") == 1, "index.json: wrong format_version")
        check(index.get("repository") == REPO_SLUG, "index.json: wrong repository")
        pets = index.get("pets") or []
        check(len(pets) == 1, f"index.json: expected 1 pet, found {len(pets)}")
        if pets:
            entry = pets[0]
            check(entry.get("id") == store.get("id"), "index.json: pet id differs from store.json")
            check(entry.get("name") == store.get("name"), "index.json: name differs from store.json")
            check(entry.get("version") == store.get("version"), "index.json: version differs from store.json")
            check(entry.get("license") == store.get("license"), "index.json: license differs from store.json")
            check(entry.get("description") == store.get("description"), "index.json: description differs from store.json")
            check(set(entry.get("tags") or []) == set(store.get("tags") or []), "index.json: tags differ from store.json")
            check(entry.get("zip") == "dist/alienforce.zip", "index.json: zip must be dist/alienforce.zip")
            check(entry.get("preview") == "pets/alienforce/preview.png", "index.json: unexpected preview path")
            check(bool(entry.get("sha256")), "index.json: missing sha256")
            check(bool(entry.get("preview_sha256")), "index.json: missing preview_sha256")
            check(entry.get("pixel_art") is False, "index.json: pixel_art must be false")
            check(entry.get("animations") == EXPECTED_ANIMATIONS, "index.json: wrong animation count")
            check(entry.get("frames") == EXPECTED_FRAMES, "index.json: wrong frame count")
            check(set(entry.get("states") or []) == set(REQUIRED_STATES), "index.json: wrong states list")
            check(set(entry.get("reactions") or []) == set(REQUIRED_REACTIONS), "index.json: wrong reactions list")
            check(entry.get("size") == DIST_ZIP.stat().st_size if DIST_ZIP.is_file() else False,
                  "index.json: size does not match dist/alienforce.zip")
            check(not entry.get("min_app"), "index.json: min_app should be empty for a picture pet")
            check(entry.get("source") == f"https://github.com/{REPO_SLUG}/tree/main/pets/alienforce",
                  "index.json: source tree URL differs from expected")

    # --- preview ---
    preview_path = PET_DIR / "preview.png"
    dims = check_png_file(preview_path, "preview.png")
    if dims:
        check(dims == (256, 256), f"preview.png: expected 256x256, got {dims[0]}x{dims[1]}")
    if preview_path.is_file() and index.get("pets"):
        entry = index["pets"][0]
        check(sha256_file(preview_path) == entry.get("preview_sha256"),
              "index.json: preview_sha256 does not match pets/alienforce/preview.png")
        for field in ["preview_commit", "commit"]:
            value = entry.get(field)
            check(value is None or value == "" or (isinstance(value, str) and len(value) == 40 and
                  all(c in "0123456789abcdef" for c in value)),
                  f"index.json: {field} must be a full 40-char commit, empty or omitted")

    # --- checksum file + zip hash ---
    if check(DIST_ZIP.is_file(), "dist/alienforce.zip: missing"):
        zip_sha = sha256_file(DIST_ZIP)
        check(DIST_ZIP.stat().st_size == EXPECTED_ZIP_SIZE,
              f"dist/alienforce.zip: expected {EXPECTED_ZIP_SIZE} bytes, got {DIST_ZIP.stat().st_size}")
        check(zip_sha == EXPECTED_ZIP_SHA, "dist/alienforce.zip: unexpected SHA-256")
        if index.get("pets"):
            check(zip_sha == index["pets"][0].get("sha256"),
                  "dist/alienforce.zip: SHA-256 does not match index.json")
        if check(CHECKSUM_FILE.is_file(), "dist/alienforce.zip.sha256: missing"):
            lines = [ln.strip() for ln in CHECKSUM_FILE.read_text(encoding="utf-8").splitlines() if ln.strip()]
            check(len(lines) == 1, "dist/alienforce.zip.sha256: expected exactly one line")
            if lines:
                parts = lines[0].split()
                check(len(parts) >= 2 and parts[0] == zip_sha and parts[1].lstrip("*") == "alienforce.zip",
                      "dist/alienforce.zip.sha256: checksum or filename mismatch")
    return store, index


def validate_pack(pack: dict, label: str, png_lookup) -> None:
    """Validate a pack.json. png_lookup(name) returns (bytes|None, label)."""
    check(isinstance(pack, dict), f"{label}: pack.json must be an object")
    if not isinstance(pack, dict):
        return
    check(pack.get("schema") == 1, f"{label}: schema must be 1")
    check(pack.get("id") == "alienforce", f"{label}: id must be 'alienforce'")
    check(pack.get("pixelArt") is False, f"{label}: pixelArt must be false")
    check(pack.get("source") == f"https://github.com/{REPO_SLUG}", f"{label}: wrong source URL")
    canvas = pack.get("canvas") or {}
    check(canvas.get("w") == 200 and canvas.get("h") == 200, f"{label}: canvas must be 200x200")
    check(pack.get("contentBox") == {"x": 45, "y": 24, "w": 110, "h": 152}, f"{label}: unexpected contentBox")
    check(pack.get("anchor") == {"x": 100, "baseline": 176}, f"{label}: unexpected anchor")
    check(isinstance(pack.get("animations"), dict), f"{label}: animations must be an object")
    anims = pack.get("animations") or {}
    for removed in REMOVED_ALIENS:
        check(removed not in anims, f"{label}: removed classic-series form '{removed}' must not be in the pack")
    check("14 Alien Force forms" in str(pack.get("description", "")), f"{label}: description should mention 14 Alien Force forms")
    check(len(anims) == EXPECTED_ANIMATIONS,
          f"{label}: expected {EXPECTED_ANIMATIONS} animations, found {len(anims)}")
    total_frames = 0
    used_sheets: set[str] = set()
    for name, anim in anims.items():
        if not isinstance(anim, dict):
            errors.append(f"{label}: animation '{name}' must be an object")
            continue
        sheet = anim.get("sheet")
        check(isinstance(sheet, str) and sheet.endswith(".png"), f"{label}: animation '{name}' has no PNG sheet")
        if not isinstance(sheet, str):
            continue
        used_sheets.add(sheet)
        data, sheet_label = png_lookup(sheet)
        if data is None:
            errors.append(f"{label}: animation '{name}' references missing sheet {sheet}")
            continue
        info = png_info(data, sheet_label)
        fw, fh = anim.get("frameW"), anim.get("frameH")
        cols = anim.get("cols")
        anim_frames = anim.get("frames") or []
        check(isinstance(fw, int) and fw > 0 and isinstance(fh, int) and fh > 0,
              f"{label}: animation '{name}' has invalid frameW/frameH")
        check(isinstance(cols, int) and cols > 0, f"{label}: animation '{name}' has invalid cols")
        check(bool(anim_frames), f"{label}: animation '{name}' has no frames")
        total_frames += len(anim_frames)
        if info and isinstance(fw, int) and isinstance(fh, int) and isinstance(cols, int):
            rows = max(1, len(anim_frames) // cols + (1 if len(anim_frames) % cols else 0))
            max_idx = max((int(f.get("i", 0)) for f in anim_frames if isinstance(f, dict)), default=0)
            needed_rows = max_idx // cols + 1
            check(info[0] == fw * cols, f"{label}: sheet {sheet} width {info[0]} != {fw * cols}")
            check(info[0] <= 4096 and info[1] <= 4096, f"{label}: sheet {sheet} exceeds 4096 px")
            check(info[1] >= fh * needed_rows,
                  f"{label}: sheet {sheet} height {info[1]} too small for {needed_rows} rows of {fh}px")
            check(info[1] == fh * rows or info[1] == fh * needed_rows,
                  f"{label}: sheet {sheet} height {info[1]} does not match its grid")
            del rows
        for idx, frame in enumerate(anim_frames):
            if not isinstance(frame, dict):
                errors.append(f"{label}: animation '{name}' frame {idx} must be an object")
                continue
            i = frame.get("i")
            ms = frame.get("ms")
            check(isinstance(i, int) and i >= 0, f"{label}: animation '{name}' frame {idx} bad index")
            check(isinstance(ms, int) and 0 < ms <= 5000, f"{label}: animation '{name}' frame {idx} bad duration")
            if isinstance(i, int) and isinstance(cols, int) and isinstance(info, tuple) and fh:
                check(i < cols * (info[1] // fh), f"{label}: animation '{name}' frame {idx} index out of sheet")

    check(total_frames == EXPECTED_FRAMES,
          f"{label}: expected {EXPECTED_FRAMES} frames, found {total_frames}")
    check(len(used_sheets) == EXPECTED_ANIMATIONS,
          f"{label}: expected {EXPECTED_ANIMATIONS} PNG sheets, found {len(used_sheets)}")

    # states / reactions / form transformations
    states = pack.get("states") or {}
    for state in REQUIRED_STATES:
        check(state in states, f"{label}: missing state '{state}'")
        for anim_name in states.get(state) or []:
            check(anim_name in anims, f"{label}: state '{state}' references missing animation '{anim_name}'")
    reactions = pack.get("reactions") or {}
    for r in REQUIRED_REACTIONS:
        check(r in reactions, f"{label}: missing reaction '{r}'")
    for r in ["tapLeft", "tapRight", "tickle"]:
        picks = reactions.get(r) or []
        check(len(picks) == len(EXPECTED_ALIENS),
              f"{label}: reaction '{r}' must list all {len(EXPECTED_ALIENS)} transformations")
        check(set(picks) == set(EXPECTED_ALIENS), f"{label}: reaction '{r}' transformations differ from expected roster")
        check(len(set(picks)) == len(picks), f"{label}: reaction '{r}' has duplicate transformations")
        check(len(picks) == len(set(picks)), f"{label}: reaction '{r}' should not favour one form")
    for anim_name, alien in EXPECTED_ALIENS.items():
        check(anim_name in anims, f"{label}: missing transformation animation '{anim_name}' ({alien})")
        check((anims.get(anim_name) or {}).get("loop") is False,
              f"{label}: '{anim_name}' should be a one-shot animation")
        check(len((anims.get(anim_name) or {}).get("frames") or []) == 8,
              f"{label}: '{anim_name}' should have 8 steps")
        steps = [f.get("ms") for f in (anims.get(anim_name) or {}).get("frames") or [] if isinstance(f, dict)]
        check(steps == [90, 110, 100, 110, 100, 140, 160, 300],
              f"{label}: '{anim_name}' has unexpected timing")
    check("special" in anims, f"{label}: missing 'special' montage animation")
    special_anim = anims.get("special") or {}
    check(special_anim.get("loop") is False, f"{label}: 'special' should be a one-shot animation")
    check(len(special_anim.get("frames") or []) == EXPECTED_SPECIAL_FRAMES,
          f"{label}: special montage should cycle through all {len(EXPECTED_ALIENS)} forms")
    antigem = pack.get("antigem") or {}
    special = antigem.get("special") or {}
    check(special.get("anim") == "special", f"{label}: antigem.special.anim must be 'special'")
    check(special.get("name") == "Hero Time!", f"{label}: antigem.special.name must be 'Hero Time!'")
    events = antigem.get("events") or {}
    for anim_name in EXPECTED_ALIENS:
        evs = events.get(anim_name) or []
        check(bool(evs), f"{label}: missing event bubble for '{anim_name}'")
        if evs:
            check(evs[0].get("say") == EXPECTED_ALIENS[anim_name] + "!",
                  f"{label}: event say for '{anim_name}' should be '{EXPECTED_ALIENS[anim_name]}!'")
    check(bool(events.get("special")), f"{label}: missing event for 'special'")
    lines = antigem.get("lines") or {}
    for key in ["hello", "work", "done", "error", "wake", "special", "name"]:
        check(bool(lines.get(key)), f"{label}: missing antigem.lines.{key}")
    for key in antigem.get("looks") or []:
        check(isinstance(key, dict) and key.get("name"), f"{label}: invalid antigem.looks entry")
    moves = antigem.get("moves") or {}
    for move in ["dance", "eat", "wave", "hop", "spin", "look", "love", "happy", "surprised", "dizzy", "angry", "special"]:
        check(move in moves and moves[move] in anims, f"{label}: missing move '{move}'")
    return used_sheets


def validate_zip_and_pack() -> None:
    pack_path = PACK_DIR / "pack.json"
    if not check(pack_path.is_file(), "pets/alienforce/pack/pack.json: missing"):
        return
    try:
        pack = json.loads(pack_path.read_text(encoding="utf-8"))
    except Exception as exc:  # noqa: BLE001
        errors.append(f"pack.json: invalid JSON: {exc}")
        return

    disk_files = {p.name for p in PACK_DIR.iterdir() if p.is_file()}
    check("pack.json" in disk_files, "pack directory: pack.json missing")

    def disk_lookup(name: str):
        p = PACK_DIR / name
        if not p.is_file():
            return None, f"pets/alienforce/pack/{name}"
        return p.read_bytes(), f"pets/alienforce/pack/{name}"

    used = validate_pack(pack, "pack.json", disk_lookup)
    if isinstance(used, set):
        missing_sheets = sorted(s for s in used if s not in disk_files)
        if missing_sheets:
            errors.append(f"pack directory: missing sheets {missing_sheets}")
        extra_files = sorted(disk_files - used - {"pack.json"})
        if extra_files:
            warnings.append(f"pack directory: unused files {extra_files}")

    # --- zip ---
    if not DIST_ZIP.is_file():
        return
    try:
        with zipfile.ZipFile(DIST_ZIP) as zf:
            bad = zf.testzip()
            check(bad is None, f"dist/alienforce.zip: corrupt entry {bad}")
            names = zf.namelist()
            check(len(names) == len(set(names)), "dist/alienforce.zip: duplicate entries")
            for name in names:
                check(not name.startswith("/") and ".." not in Path(name).parts and "\\" not in name,
                      f"dist/alienforce.zip: unsafe path {name}")
            check("pack.json" in names, "dist/alienforce.zip: pack.json missing")
            check(set(names) == disk_files, "dist/alienforce.zip: entries differ from pets/alienforce/pack files")
            if "pack.json" in names:
                zip_pack_bytes = zf.read("pack.json")
                check(zip_pack_bytes == pack_path.read_bytes(),
                      "dist/alienforce.zip: pack.json differs from pets/alienforce/pack/pack.json")
                try:
                    zip_pack = json.loads(zip_pack_bytes.decode("utf-8"))

                    def zip_lookup(name: str):
                        if name not in names:
                            return None, f"dist/alienforce.zip!{name}"
                        return zf.read(name), f"dist/alienforce.zip!{name}"

                    validate_pack(zip_pack, "dist/alienforce.zip", zip_lookup)
                except Exception as exc:  # noqa: BLE001
                    errors.append(f"dist/alienforce.zip: invalid pack.json: {exc}")
    except zipfile.BadZipFile as exc:
        errors.append(f"dist/alienforce.zip: not a valid zip file: {exc}")


def validate_docs() -> None:
    for rel in ["README.md", "NOTICE.md", "LICENSE-CODE", "CHANGELOG.md", "index.json"]:
        p = ROOT / rel
        check(p.is_file() and p.stat().st_size > 100, f"{rel}: missing or empty")
    docs = ROOT / "docs"
    for rel in DOC_ASSETS:
        p = docs / rel
        if not check(p.is_file() and p.stat().st_size > 0, f"docs/{rel}: missing or empty"):
            continue
        if rel.endswith(".png"):
            info = png_info(p.read_bytes(), f"docs/{rel}")
            if info and rel.startswith("aliens/"):
                check(info == (320, 360), f"docs/{rel}: unexpected card dimensions {info[0]}x{info[1]}")
    social = docs / "social-preview.png"
    if social.is_file():
        check(social.stat().st_size < 1_000_000, "docs/social-preview.png: must be under 1 MB for GitHub")
        check(png_info(social.read_bytes(), "docs/social-preview.png") == (1280, 640),
              "docs/social-preview.png: expected 1280x640")
    demo = docs / "demo.gif"
    if demo.is_file():
        data = demo.read_bytes()
        check(data[:6] in (b"GIF87a", b"GIF89a"), "docs/demo.gif: not a GIF file")
        check(len(data) < 10_000_000, "docs/demo.gif: larger than 10 MB (README will not render it)")
    banner = docs / "banner.png"
    if banner.is_file():
        check(png_info(banner.read_bytes(), "docs/banner.png") == (1280, 520),
              "docs/banner.png: expected 1280x520")
    grid = docs / "aliens-grid.png"
    if grid.is_file():
        check(png_info(grid.read_bytes(), "docs/aliens-grid.png") is not None,
              "docs/aliens-grid.png: invalid PNG")
    favicon = docs / "favicon.svg"
    if favicon.is_file():
        check("<svg" in favicon.read_text(encoding="utf-8"), "docs/favicon.svg: not an SVG")
    html = docs / "index.html"
    if html.is_file():
        text = html.read_text(encoding="utf-8")
        for needle in [
            "demo.gif", "aliens/swampfire.png", "aliens/alienx.png", "aliens/murkupchuck.png",
            f"https://github.com/{REPO_SLUG}",
            "https://rdnrdev.github.io/alienforce-pet/",
            "releases/download/v1.1.0/alienforce.zip",
            "alienforce.zip.sha256",
            EXPECTED_ZIP_SHA,
            "14 Alien Force forms",
            "40 animations",
            "221 frames",
        ]:
            check(needle in text, f"docs/index.html: expected to reference {needle}")
        check("</html>" in text.lower(), "docs/index.html: missing closing </html>")
        check(text.count('class="alien"') == len(ALIEN_SLUGS),
              f"docs/index.html: expected {len(ALIEN_SLUGS)} gallery cards")
        for slug in ALIEN_SLUGS:
            check(f'aliens/{slug}.png' in text, f"docs/index.html: missing gallery card aliens/{slug}.png")
        for slug in REMOVED_ALIENS.values():
            check(f'aliens/{slug}.png' not in text, f"docs/index.html: removed form still referenced: aliens/{slug}.png")
        for old in ["omnitrix-pet", "ultimatrix-pet", "wiuaahq", "All 20 Alien Force forms", "20 Alien Force forms"]:
            check(old not in text, f"docs/index.html: still references old string '{old}'")
    readme = ROOT / "README.md"
    if readme.is_file():
        text = readme.read_text(encoding="utf-8")
        body = text.split("## Changelog & version")[0]
        for old in ["omnitrix-pet", "ultimatrix-pet", "wiuaahq", "all 20 Alien Force forms", "All 20 Alien Force forms"]:
            check(old not in body, f"README.md: still references old string '{old}'")
        for needle in [
            f"https://github.com/{REPO_SLUG}",
            "https://rdnrdev.github.io/alienforce-pet/",
            "releases/download/v1.1.0/alienforce.zip",
            EXPECTED_ZIP_SHA,
            "14 Alien Force forms",
            "40 animations",
            "221 frames",
            "recalibrated Omnitrix",
        ]:
            check(needle in text, f"README.md: expected to reference {needle}")
        for slug in ALIEN_SLUGS:
            check(f"docs/aliens/{slug}.png" in text, f"README.md: missing link docs/aliens/{slug}.png")
        for slug in REMOVED_ALIENS.values():
            check(f"docs/aliens/{slug}.png" not in text, f"README.md: removed form still linked: docs/aliens/{slug}.png")
    for rel in ["NOTICE.md", "CHANGELOG.md"]:
        p = ROOT / rel
        if p.is_file():
            text = p.read_text(encoding="utf-8")
            for old in ["omnitrix-pet", "ultimatrix-pet", "wiuaahq"]:
                check(old not in text, f"{rel}: still references old string '{old}'")
    notice = ROOT / "NOTICE.md"
    if notice.is_file():
        text = notice.read_text(encoding="utf-8")
        check("Recalibrated_Omnitrix" in text or "Recalibrated Omnitrix" in text,
              "NOTICE.md: missing watch artwork credit")
        check(f"https://github.com/{REPO_SLUG}" in text, "NOTICE.md: missing repository link")
        for form in EXPECTED_ALIENS.values():
            check(f"|{form}]" in text or f"[{form}]" in text, f"NOTICE.md: missing credit entry for {form}")
        check(len([ln for ln in text.splitlines() if ln.startswith("- [")]) == 1 + len(EXPECTED_ALIENS),
              "NOTICE.md: expected watch credit plus one credit line per form")
        check("All 14 Alien Force form artworks" in text, "NOTICE.md: missing 14-form artwork credit line")
    changelog = ROOT / "CHANGELOG.md"
    if changelog.is_file():
        text = changelog.read_text(encoding="utf-8")
        for needle in ["## [1.1.0]", "## [1.0.0]", "40 animations / 221 frames", "14 Alien Force forms", EXPECTED_ZIP_SHA]:
            check(needle in text, f"CHANGELOG.md: missing '{needle}'")
    check(not (ROOT / "LICENSE").exists(),
          "LICENSE: use LICENSE-CODE only (do not put a repo-wide MIT LICENSE over fan artwork)")
    check(len(list((docs / "aliens").glob("*.png"))) == len(ALIEN_SLUGS),
          f"docs/aliens: expected {len(ALIEN_SLUGS)} form cards")


def main() -> int:
    validate_store_and_index()
    validate_zip_and_pack()
    validate_docs()

    print("Alien Force Omnitrix pet repository validation")
    print("----------------------------------------------")
    for w in warnings:
        print(f"warning: {w}")
    for e in errors:
        print(f"error: {e}")
    if errors:
        print(f"FAILED with {len(errors)} error(s)")
        return 1
    print(f"OK: store index, {EXPECTED_ANIMATIONS} animations / {EXPECTED_FRAMES} frames, "
          f"{len(EXPECTED_ALIENS)} forms, zip contents, checksum and docs assets are valid.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
