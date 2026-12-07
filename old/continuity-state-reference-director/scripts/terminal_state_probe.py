#!/usr/bin/env python3
"""Prepare late-window video evidence for continuity-state analysis.

This script is deliberately mechanical. It samples the final readable window,
marks near-black candidates, exports full-resolution frames, writes a manifest,
and builds a contact sheet. It does not decide coverage or terminal continuity
truth; the filmmaking specialist must interpret the evidence.
"""

from __future__ import annotations

import argparse
import json
import math
from pathlib import Path
from typing import Any

import cv2
import numpy as np


def parse_args() -> argparse.Namespace:
    p = argparse.ArgumentParser(description="Extract terminal-window continuity evidence from a video.")
    p.add_argument("video", help="Input video path")
    p.add_argument("--output-dir", required=True, help="Directory for frames, contact sheet, and manifest")
    p.add_argument("--window", type=float, default=10.0, help="Seconds to inspect from the end (default: 10)")
    p.add_argument("--interval", type=float, default=0.5, help="Sampling interval in seconds (default: 0.5)")
    p.add_argument(
        "--black-threshold",
        type=float,
        default=18.0,
        help="Mean grayscale level below which a frame is marked near-black (0-255; default: 18)",
    )
    p.add_argument("--sheet-cols", type=int, default=5, help="Contact-sheet columns (default: 5)")
    p.add_argument("--thumb-width", type=int, default=320, help="Contact-sheet thumbnail width (default: 320)")
    return p.parse_args()


def safe_frame_at(cap: cv2.VideoCapture, seconds: float) -> np.ndarray | None:
    cap.set(cv2.CAP_PROP_POS_MSEC, max(0.0, seconds) * 1000.0)
    ok, frame = cap.read()
    return frame if ok and frame is not None else None


def frame_stats(frame: np.ndarray, threshold: float) -> dict[str, Any]:
    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    mean = float(gray.mean())
    std = float(gray.std())
    p95 = float(np.percentile(gray, 95))
    # A simple conservative fade/black flag. Low mean is primary; p95 helps with
    # black frames containing a few bright compression pixels.
    near_black = mean < threshold and p95 < max(35.0, threshold * 2.0)
    return {"mean_luma": round(mean, 3), "std_luma": round(std, 3), "p95_luma": round(p95, 3), "near_black": near_black}


def letterbox_thumb(frame: np.ndarray, width: int, label: str) -> np.ndarray:
    h, w = frame.shape[:2]
    scale = width / max(w, 1)
    nh = max(1, int(round(h * scale)))
    resized = cv2.resize(frame, (width, nh), interpolation=cv2.INTER_AREA)
    label_h = 34
    canvas = np.full((nh + label_h, width, 3), 245, dtype=np.uint8)
    canvas[:nh] = resized
    cv2.putText(canvas, label, (8, nh + 23), cv2.FONT_HERSHEY_SIMPLEX, 0.58, (20, 20, 20), 1, cv2.LINE_AA)
    return canvas


def build_contact_sheet(items: list[dict[str, Any]], cols: int, thumb_width: int, out_path: Path) -> None:
    thumbs: list[np.ndarray] = []
    for item in items:
        frame = cv2.imread(str(item["path"]))
        if frame is None:
            continue
        flag = "BLACK?" if item["near_black"] else ""
        label = f'{item["time_s"]:.2f}s {flag}'.strip()
        thumbs.append(letterbox_thumb(frame, thumb_width, label))
    if not thumbs:
        return

    max_h = max(t.shape[0] for t in thumbs)
    padded = []
    for t in thumbs:
        if t.shape[0] < max_h:
            pad = np.full((max_h - t.shape[0], t.shape[1], 3), 245, dtype=np.uint8)
            t = np.vstack([t, pad])
        padded.append(t)

    rows = math.ceil(len(padded) / cols)
    blank = np.full((max_h, thumb_width, 3), 245, dtype=np.uint8)
    row_imgs = []
    for r in range(rows):
        cells = padded[r * cols : (r + 1) * cols]
        while len(cells) < cols:
            cells.append(blank.copy())
        row_imgs.append(np.hstack(cells))
    sheet = np.vstack(row_imgs)
    cv2.imwrite(str(out_path), sheet, [int(cv2.IMWRITE_JPEG_QUALITY), 92])


def main() -> int:
    args = parse_args()
    video = Path(args.video).expanduser().resolve()
    out_dir = Path(args.output_dir).expanduser().resolve()
    frames_dir = out_dir / "frames"
    frames_dir.mkdir(parents=True, exist_ok=True)

    if args.window <= 0 or args.interval <= 0:
        raise SystemExit("--window and --interval must be > 0")
    if not video.exists():
        raise SystemExit(f"Video not found: {video}")

    cap = cv2.VideoCapture(str(video))
    if not cap.isOpened():
        raise SystemExit(f"Could not open video: {video}")

    fps = float(cap.get(cv2.CAP_PROP_FPS) or 0.0)
    frame_count = float(cap.get(cv2.CAP_PROP_FRAME_COUNT) or 0.0)
    duration = frame_count / fps if fps > 0 and frame_count > 0 else float(cap.get(cv2.CAP_PROP_POS_MSEC) / 1000.0)
    if not math.isfinite(duration) or duration <= 0:
        cap.release()
        raise SystemExit("Could not determine video duration")

    scan_start = max(0.0, duration - args.window)
    # Avoid requesting exactly duration, which often seeks past the last decodable frame.
    scan_end = max(scan_start, duration - max(0.001, 0.5 / fps if fps > 0 else 0.02))
    times = []
    t = scan_start
    while t < scan_end - 1e-6:
        times.append(t)
        t += args.interval
    if not times or times[-1] < scan_end - min(args.interval * 0.25, 0.1):
        times.append(scan_end)

    samples: list[dict[str, Any]] = []
    for idx, ts in enumerate(times):
        frame = safe_frame_at(cap, ts)
        if frame is None:
            samples.append({"index": idx, "time_s": round(ts, 3), "decode_ok": False})
            continue
        stats = frame_stats(frame, args.black_threshold)
        path = frames_dir / f"terminal_{idx:03d}_{ts:09.3f}s.jpg"
        cv2.imwrite(str(path), frame, [int(cv2.IMWRITE_JPEG_QUALITY), 95])
        samples.append(
            {
                "index": idx,
                "time_s": round(ts, 3),
                "decode_ok": True,
                "path": str(path),
                **stats,
            }
        )

    cap.release()

    readable = [s for s in samples if s.get("decode_ok") and not s.get("near_black")]
    near_black = [s for s in samples if s.get("decode_ok") and s.get("near_black")]
    last_readable = readable[-1] if readable else None
    first_black_after_readable = None
    if last_readable:
        for s in near_black:
            if s["time_s"] > last_readable["time_s"]:
                first_black_after_readable = s
                break

    sheet_path = out_dir / "terminal_contact_sheet.jpg"
    build_contact_sheet([s for s in samples if s.get("decode_ok")], max(1, args.sheet_cols), max(120, args.thumb_width), sheet_path)

    manifest = {
        "video": str(video),
        "duration_s": round(duration, 3),
        "fps": round(fps, 3),
        "frame_count": int(frame_count) if frame_count > 0 else None,
        "scan_start_s": round(scan_start, 3),
        "scan_end_s": round(scan_end, 3),
        "sample_interval_s": args.interval,
        "black_threshold": args.black_threshold,
        "last_readable_candidate": last_readable,
        "first_near_black_after_last_readable": first_black_after_readable,
        "contact_sheet": str(sheet_path) if sheet_path.exists() else None,
        "samples": samples,
        "warning": "Mechanical probe only. Coverage source, terminal source, and continuity truth require visual/ledger analysis.",
    }
    manifest_path = out_dir / "probe_manifest.json"
    manifest_path.write_text(json.dumps(manifest, indent=2), encoding="utf-8")

    print(json.dumps({
        "duration_s": manifest["duration_s"],
        "scan_start_s": manifest["scan_start_s"],
        "scan_end_s": manifest["scan_end_s"],
        "sample_count": len(samples),
        "last_readable_time_s": last_readable["time_s"] if last_readable else None,
        "contact_sheet": manifest["contact_sheet"],
        "manifest": str(manifest_path),
    }, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
