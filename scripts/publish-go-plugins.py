"""Build a GitHub-discoverable DSH Go catalogue, or the app's bundled examples.

No upload or network requests. Publish generated files using your normal Git workflow.
"""
import argparse
import base64
import hashlib
import json
import re
import shutil
from pathlib import Path
from urllib.parse import urlparse, quote


def _check_hex_color(value):
    assert isinstance(value, str) and re.fullmatch(r"#[0-9A-Fa-f]{6}", value), "Expected #RRGGBB"


def validate(p):
    allowed = {
        "schemaVersion", "id", "name", "version", "author", "description", "minAppVersion",
        "theme", "background", "pet", "instructions", "thinking", "glassPreset", "composerChips",
        "sourceUrl", "licenseNotice",
    }
    if set(p) - allowed:
        raise ValueError("Unknown fields: " + str(set(p) - allowed))
    schema_version = p.get("schemaVersion", 1)
    assert schema_version in (1, 2), "Unsupported schema"
    assert re.fullmatch(r"[a-z][a-z0-9]*(?:[.-][a-z0-9]+)+", p["id"]) and len(p["id"]) <= 100, "Invalid ID"
    assert isinstance(p["name"], str) and 0 < len(p["name"].strip()) <= 80, "Invalid name"
    assert isinstance(p["author"], str) and 0 < len(p["author"].strip()) <= 100, "Invalid author"
    assert type(p.get("version", 1)) is int and p.get("version", 1) > 0, "Invalid version"
    assert type(p.get("minAppVersion", 10007)) is int and p.get("minAppVersion", 10007) > 0, "Invalid app version"
    assert len(p.get("description", "")) <= 2000
    assert len(p.get("licenseNotice") or "") <= 30000
    if p.get("sourceUrl"):
        u = urlparse(p["sourceUrl"])
        assert u.scheme == "https" and u.hostname and not u.username and len(p["sourceUrl"]) <= 500
    assert any(
        p.get(key) is not None
        for key in ("theme", "background", "pet", "instructions", "thinking", "glassPreset", "composerChips")
    ), "No extension"

    glass = p.get("glassPreset")
    if glass is not None:
        assert schema_version >= 2, "glassPreset requires schemaVersion 2"
        glass_allowed = {
            "variant", "ior", "refraction", "frost", "blurDp", "bevelDp", "dispersion",
            "specular", "rimLight", "rimDark", "rimOpacity", "tintLight", "tintDark",
            "tintAlpha", "saturation",
        }
        assert isinstance(glass, dict) and not (set(glass) - glass_allowed), "Unknown glassPreset fields"
        if "variant" in glass:
            assert glass["variant"] in ("clear", "tinted", "frosted"), "Invalid glass variant"
        for color_key in ("rimLight", "rimDark", "tintLight", "tintDark"):
            if glass.get(color_key) is not None:
                _check_hex_color(glass[color_key])
        for num_key in ("ior", "refraction", "frost", "blurDp", "bevelDp", "dispersion", "specular", "rimOpacity", "tintAlpha", "saturation"):
            if glass.get(num_key) is not None:
                assert isinstance(glass[num_key], (int, float)) and not isinstance(glass[num_key], bool), f"Invalid {num_key}"

    chips = p.get("composerChips")
    if chips is not None:
        assert schema_version >= 2, "composerChips requires schemaVersion 2"
        assert isinstance(chips, list) and 1 <= len(chips) <= 8
        for chip in chips:
            assert isinstance(chip, dict) and set(chip) <= {"label", "prompt", "icon"}
            assert isinstance(chip.get("label"), str) and 1 <= len(chip["label"].strip()) <= 24
            assert isinstance(chip.get("prompt"), str) and 1 <= len(chip["prompt"].strip()) <= 500

    thinking = p.get("thinking")
    if thinking is not None:
        assert set(thinking) == {"imageBase64", "columns", "rows", "frameDurations", "labelTemplate", "sizeDp"}, "Invalid thinking fields"
        assert p.get("minAppVersion", 10007) >= 10010, "Thinking requires App 1.0.10"
        max_grid = 16 if p["minAppVersion"] >= 10011 else 8
        min_frame_ms = 30 if p["minAppVersion"] >= 10011 else 60
        assert all(type(thinking[k]) is int and 1 <= thinking[k] <= max_grid for k in ("columns", "rows"))
        assert isinstance(thinking["frameDurations"], list) and 2 <= len(thinking["frameDurations"]) <= thinking["columns"] * thinking["rows"]
        assert all(type(d) is int and min_frame_ms <= d <= 2000 for d in thinking["frameDurations"])
        assert type(thinking["sizeDp"]) is int and 48 <= thinking["sizeDp"] <= 120
        label = thinking["labelTemplate"]
        assert isinstance(label, str) and 1 <= len(label) <= 120 and label.count("{duration}") == 1
        assert not any(ord(c) < 32 or 127 <= ord(c) <= 159 for c in label), "Invalid thinking label"
        encoded = thinking["imageBase64"]
        assert isinstance(encoded, str) and 0 < len(encoded) <= 3 * 1024 * 1024
        image = base64.b64decode(encoded, validate=True)
        assert image.startswith(b"\x89PNG\r\n\x1a\n") or (image[:4] == b"RIFF" and image[8:12] == b"WEBP"), "Expected thinking PNG/WebP atlas"

    for key, color_keys, allowed_keys in (
        ("theme", ("lightAccent", "darkAccent"), {"lightAccent", "darkAccent"}),
        ("background", ("lightColor", "darkColor"), {"lightColor", "darkColor", "imageBase64", "imageBase64Dark", "opacity", "motion", "allowLocalMedia"}),
        ("pet", (), {"idle", "working", "tapped", "imageBase64", "sizeDp", "frameMillis", "spriteSheet", "showDeepSeekBalance", "packAsset", "supportsDesktopOverlay"}),
    ):
        part = p.get(key)
        if part is None:
            continue
        assert not set(part) - allowed_keys, f"Unknown {key} fields"
        for color in color_keys:
            if key == "theme" or color in part:
                _check_hex_color(part[color])
        for image_key in ("imageBase64", "imageBase64Dark"):
            if part.get(image_key) is not None:
                assert len(part[image_key]) <= 3 * 1024 * 1024
                image = base64.b64decode(part[image_key], validate=True)
                assert image.startswith((b"\x89PNG\r\n\x1a\n", b"\xff\xd8\xff")) or (image[:4] == b"RIFF" and image[8:12] == b"WEBP"), "Invalid raster image"
        if key == "background":
            assert 0 <= part.get("opacity", .15) <= .4
            assert part.get("motion") in (None, "none", "rain", "bubbles", "scan", "drift")
            assert type(part.get("allowLocalMedia", False)) is bool
        if key == "pet":
            assert type(part.get("showDeepSeekBalance", False)) is bool
            assert type(part.get("supportsDesktopOverlay", False)) is bool
            if part.get("packAsset") is not None:
                assert isinstance(part["packAsset"], str) and re.fullmatch(r"[a-z0-9-]+", part["packAsset"])
            sheet = part.get("spriteSheet")
            if sheet is not None:
                assert set(sheet) == {"columns", "rows", "idle", "working", "tapped"}
                assert part.get("imageBase64") and all(type(sheet[k]) is int and 1 <= sheet[k] <= 16 for k in ("columns", "rows"))
                for state in ("idle", "working", "tapped"):
                    t = sheet[state]
                    assert set(t) == {"row", "durations"} and type(t["row"]) is int and 0 <= t["row"] < sheet["rows"]
                    assert 1 <= len(t["durations"]) <= sheet["columns"] and all(type(d) is int and 40 <= d <= 5000 for d in t["durations"])
            assert type(part.get("sizeDp", 64)) is int and 40 <= part.get("sizeDp", 64) <= 120
            assert type(part.get("frameMillis", 700)) is int and 200 <= part.get("frameMillis", 700) <= 5000
            for state in ("idle", "working", "tapped"):
                frames = part.get(state, ["cat"])
                assert isinstance(frames, list) and 1 <= len(frames) <= 16
                assert all(isinstance(f, str) and f.strip() and len(f.encode("utf-16-le")) // 2 <= 16 and "\n" not in f for f in frames)
    if p.get("instructions") is not None:
        assert p["instructions"].strip() and len(p["instructions"]) <= 12000


def categories_for(p):
    cats = []
    if p.get("glassPreset") is not None:
        cats.append("glass")
    if p.get("pet") is not None:
        cats.append("pet")
    if p.get("background") is not None:
        cats.append("background")
    if p.get("theme") is not None:
        cats.append("theme")
    if p.get("instructions") is not None:
        cats.append("skill")
    if p.get("thinking") is not None:
        cats.append("thinking")
    return cats


def build(source, output, base_url=None, bundle=False):
    if not bundle:
        parsed = urlparse(base_url or "")
        if parsed.scheme != "https" or not parsed.netloc or parsed.username or parsed.password or parsed.query or parsed.fragment:
            raise ValueError("Use an HTTPS --base-url for the directory containing the packages")
    entries, ids = [], set()
    for path in sorted(source.glob("*.dshgo.json")):
        raw = path.read_bytes()
        if len(raw) > 4 * 1024 * 1024:
            raise ValueError(f"{path}: exceeds 4 MB")
        p = json.loads(raw)
        validate(p)
        if p["id"] in ids:
            raise ValueError("Duplicate ID: " + p["id"])
        ids.add(p["id"])
        name = p["id"] + ".json" if bundle else path.name
        entries.append({
            "id": p["id"],
            "name": p["name"],
            "version": p.get("version", 1),
            "author": p["author"],
            "description": p.get("description", ""),
            "url": name if bundle else base_url.rstrip("/") + "/" + quote(name),
            "sha256": hashlib.sha256(raw).hexdigest(),
            "categories": categories_for(p),
        })
        if bundle:
            output.parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(path, output.parent / name)
    if not entries:
        raise ValueError("No *.dshgo.json packages found")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(json.dumps({"schemaVersion": 1, "plugins": entries}, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    return entries


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--source", type=Path, default=Path("plugins"))
    parser.add_argument("--output", type=Path, default=Path("dsh-go-catalog.json"))
    parser.add_argument("--base-url")
    parser.add_argument("--bundle", action="store_true", help="Copy verified examples beside the app's local catalogue")
    args = parser.parse_args()
    result = build(args.source, args.output, args.base_url, args.bundle)
    print(f"Validated {len(result)} plugins; wrote {args.output}. No files uploaded.")
