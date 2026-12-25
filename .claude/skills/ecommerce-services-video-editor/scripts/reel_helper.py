#!/usr/bin/env python3
"""Lightweight CLI helper for ecommerce-services-video-editor skill.

Subcommands:
  probe <video>                         Inspect resolution, fps, duration, streams via ffprobe.
  detect-silence <video> [options]      Detect dead air via ffmpeg silencedetect -> JSON cut/keep map.
  export-preset <in> <out> [options]    Export social-ready MP4 (H.264/AAC, -14 LUFS loudnorm).
  validate-skill <skill_dir>            Validate SKILL.md frontmatter against the strict 6-field spec.
"""

from __future__ import annotations

import argparse
import json
import os
import re
import shutil
import subprocess
import sys
from pathlib import Path
from typing import Any

ALLOWED_FRONTMATTER_KEYS = {
    "name",
    "description",
    "license",
    "compatibility",
    "metadata",
    "allowed-tools",
}
RESERVED_NAME_WORDS = ("claude", "anthropic")
RATIO_DIMS = {
    "9:16": (1080, 1920),
    "16:9": (1920, 1080),
    "4:5": (1080, 1350),
    "3:4": (1080, 1440),
}


def require_tool(name: str) -> str:
    path = shutil.which(name)
    if not path:
        print(f"ERROR: '{name}' is not installed or not on PATH.", file=sys.stderr)
        sys.exit(2)
    return path


def cmd_probe(args: argparse.Namespace) -> None:
    ffprobe = require_tool("ffprobe")
    cmd = [
        ffprobe,
        "-v", "error",
        "-print_format", "json",
        "-show_format",
        "-show_streams",
        args.video,
    ]
    res = subprocess.run(cmd, capture_output=True, text=True)
    if res.returncode != 0:
        print(res.stderr.strip(), file=sys.stderr)
        sys.exit(res.returncode)
    data = json.loads(res.stdout)
    v_stream = next((s for s in data.get("streams", []) if s.get("codec_type") == "video"), None)
    a_stream = next((s for s in data.get("streams", []) if s.get("codec_type") == "audio"), None)
    summary: dict[str, Any] = {
        "file": args.video,
        "duration_s": round(float(data.get("format", {}).get("duration", 0.0)), 3),
        "video": None,
        "audio": None,
    }
    if v_stream:
        w, h = v_stream.get("width"), v_stream.get("height")
        summary["video"] = {
            "codec": v_stream.get("codec_name"),
            "width": w,
            "height": h,
            "r_frame_rate": v_stream.get("r_frame_rate"),
            "pix_fmt": v_stream.get("pix_fmt"),
            "aspect": round(w / h, 4) if w and h else None,
        }
    if a_stream:
        summary["audio"] = {
            "codec": a_stream.get("codec_name"),
            "sample_rate": a_stream.get("sample_rate"),
            "channels": a_stream.get("channels"),
        }
    print(json.dumps(summary, indent=2))


def cmd_detect_silence(args: argparse.Namespace) -> None:
    ffmpeg = require_tool("ffmpeg")
    ffprobe = require_tool("ffprobe")
    dur_res = subprocess.run(
        [ffprobe, "-v", "error", "-show_entries", "format=duration",
         "-of", "default=noprint_wrappers=1:nokey=1", args.video],
        capture_output=True, text=True, check=True,
    )
    total_dur = float(dur_res.stdout.strip())

    cmd = [
        ffmpeg, "-i", args.video,
        "-af", f"silencedetect=noise={args.noise_db}dB:d={args.min_silence}",
        "-f", "null", "-",
    ]
    res = subprocess.run(cmd, capture_output=True, text=True)
    log = res.stderr
    starts = [float(x) for x in re.findall(r"silence_start:\s*([0-9.]+)", log)]
    ends = [float(x) for x in re.findall(r"silence_end:\s*([0-9.]+)", log)]

    silences = []
    for i, st in enumerate(starts):
        en = ends[i] if i < len(ends) else total_dur
        if en > st:
            silences.append({"start": round(st, 3), "end": round(en, 3), "dur": round(en - st, 3)})

    # Build keep segments with small natural cushion so Bangla endings are never clipped
    pad = args.pad
    keeps = []
    cursor = 0.0
    for s in silences:
        keep_end = min(total_dur, s["start"] + pad)
        if keep_end - cursor >= 0.08:
            keeps.append({"start": round(cursor, 3), "end": round(keep_end, 3)})
        cursor = max(cursor, s["end"] - pad)
    if total_dur - cursor >= 0.08:
        keeps.append({"start": round(cursor, 3), "end": round(total_dur, 3)})

    print(json.dumps({
        "file": args.video,
        "duration_s": round(total_dur, 3),
        "noise_db": args.noise_db,
        "min_silence_s": args.min_silence,
        "pad_s": pad,
        "silences": silences,
        "keep_segments": keeps,
    }, indent=2))


def cmd_export_preset(args: argparse.Namespace) -> None:
    if os.path.abspath(args.input) == os.path.abspath(args.output):
        print("ERROR: Output path must differ from input file (never overwrite source!).", file=sys.stderr)
        sys.exit(2)
    ffmpeg = require_tool("ffmpeg")
    w, h = RATIO_DIMS[args.ratio]
    vf = (
        f"scale={w}:{h}:force_original_aspect_ratio=increase,"
        f"crop={w}:{h},setsar=1"
    )
    af = "loudnorm=I=-14:TP=-1.0:LRA=11"
    cmd = [
        ffmpeg, "-y" if args.overwrite else "-n",
        "-i", args.input,
        "-vf", vf,
        "-af", af,
        "-c:v", "libx264", "-preset", args.preset, "-crf", str(args.crf),
        "-pix_fmt", "yuv420p",
        "-c:a", "aac", "-b:a", "192k", "-ar", "48000",
        "-movflags", "+faststart",
        args.output,
    ]
    print("Running:", " ".join(cmd))
    res = subprocess.run(cmd)
    sys.exit(res.returncode)


def _parse_frontmatter(text: str) -> tuple[dict[str, str], str]:
    if not text.startswith("---\n") and not text.startswith("---\r\n"):
        raise ValueError("SKILL.md must begin with '---' YAML frontmatter on line 1.")
    lines = text.splitlines()
    end_idx = None
    for i in range(1, len(lines)):
        if lines[i].strip() == "---":
            end_idx = i
            break
    if end_idx is None:
        raise ValueError("Closing '---' frontmatter fence not found.")
    fm_lines = lines[1:end_idx]
    body = "\n".join(lines[end_idx + 1:])
    data: dict[str, str] = {}
    current_key = None
    for line in fm_lines:
        if not line.strip() or line.strip().startswith("#"):
            continue
        if line.startswith((" ", "\t")) and current_key is not None:
            data[current_key] += "\n" + line.strip()
            continue
        if ":" not in line:
            raise ValueError(f"Invalid YAML frontmatter line: {line!r}")
        k, v = line.split(":", 1)
        k = k.strip()
        v = v.strip().strip('"').strip("'")
        data[k] = v
        current_key = k
    return data, body


def cmd_validate_skill(args: argparse.Namespace) -> None:
    skill_dir = Path(args.skill_dir).resolve()
    skill_md = skill_dir / "SKILL.md"
    errors: list[str] = []
    warnings: list[str] = []

    if not skill_md.is_file():
        print(f"FAIL: Missing {skill_md}", file=sys.stderr)
        sys.exit(1)

    text = skill_md.read_text(encoding="utf-8")
    try:
        fm, _body = _parse_frontmatter(text)
    except ValueError as exc:
        print(f"FAIL: {exc}", file=sys.stderr)
        sys.exit(1)

    extra_keys = set(fm.keys()) - ALLOWED_FRONTMATTER_KEYS
    if extra_keys:
        errors.append(f"Unexpected frontmatter key(s) rejected by strict uploader: {sorted(extra_keys)}")

    name = fm.get("name", "")
    if not name:
        errors.append("Missing required 'name' field.")
    else:
        if len(name) > 64:
            errors.append(f"'name' exceeds 64 chars ({len(name)}).")
        if not re.fullmatch(r"[a-z0-9-]+", name):
            errors.append("'name' must use lowercase letters, numbers, and hyphens only.")
        if name.startswith("-") or name.endswith("-") or "--" in name:
            errors.append("'name' cannot start/end with '-' or contain '--'.")
        if name != skill_dir.name:
            errors.append(f"'name' ({name!r}) must match parent folder name ({skill_dir.name!r}).")
        for bad in RESERVED_NAME_WORDS:
            if bad in name:
                errors.append(f"'name' cannot contain reserved word {bad!r}.")

    desc = fm.get("description", "")
    if not desc:
        errors.append("Missing required 'description' field.")
    else:
        if "<" in desc or ">" in desc:
            errors.append("'description' cannot contain XML tags.")
        if len(desc) > 1024:
            errors.append(f"'description' exceeds 1024 chars ({len(desc)}).")
        elif len(desc) > 200:
            warnings.append(f"'description' is {len(desc)} chars (>200 limit cited by web help docs).")

    line_count = len(text.splitlines())
    if line_count > 500:
        warnings.append(f"SKILL.md is {line_count} lines (recommended <= 500 lines).")

    result = {
        "skill_dir": str(skill_dir),
        "name": name,
        "description_len": len(desc),
        "frontmatter_keys": sorted(fm.keys()),
        "skill_md_lines": line_count,
        "errors": errors,
        "warnings": warnings,
        "status": "PASS" if not errors else "FAIL",
    }
    print(json.dumps(result, indent=2))
    sys.exit(0 if not errors else 1)


def main() -> None:
    parser = argparse.ArgumentParser(description="E-Commerce & Services Video Editor Helper")
    sub = parser.add_subparsers(dest="command", required=True)

    p_probe = sub.add_parser("probe", help="Inspect video metadata via ffprobe")
    p_probe.add_argument("video")
    p_probe.set_defaults(func=cmd_probe)

    p_sil = sub.add_parser("detect-silence", help="Find silences and emit keep_segments JSON")
    p_sil.add_argument("video")
    p_sil.add_argument("--noise-db", type=float, default=-32.0, help="Silence threshold in dB")
    p_sil.add_argument("--min-silence", type=float, default=0.35, help="Minimum silence duration (s)")
    p_sil.add_argument("--pad", type=float, default=0.07, help="Natural cushion around cuts (s)")
    p_sil.set_defaults(func=cmd_detect_silence)

    p_exp = sub.add_parser("export-preset", help="Crop/scale to social ratio with -14 LUFS audio")
    p_exp.add_argument("input")
    p_exp.add_argument("output")
    p_exp.add_argument("--ratio", choices=list(RATIO_DIMS.keys()), default="9:16")
    p_exp.add_argument("--preset", default="medium")
    p_exp.add_argument("--crf", type=int, default=20)
    p_exp.add_argument("--overwrite", action="store_true")
    p_exp.set_defaults(func=cmd_export_preset)

    p_val = sub.add_parser("validate-skill", help="Validate SKILL.md frontmatter and folder structure")
    p_val.add_argument("skill_dir")
    p_val.set_defaults(func=cmd_validate_skill)

    parsed = parser.parse_args()
    parsed.func(parsed)


if __name__ == "__main__":
    main()
