#!/usr/bin/env python3
"""Split a generated clip into shots and collect evidence for shot repair.

Usage: python3 analyze_clip.py <clip.mp4> <out_dir> [--threshold 0.25]

Writes to out_dir:
  shots.json            one entry per shot: start, end, duration, frame files, audio stats
  shotNN_first.png / shotNN_mid.png / shotNN_last.png   full-resolution frames
  contact_sheet.png     one frame per second with timestamps
  boundaries/           last frame of each shot + first frame of the next (for join checks)
Needs only ffmpeg/ffprobe and Pillow.
"""
import json, os, re, subprocess, sys

def run(cmd):
    return subprocess.run(cmd, capture_output=True, text=True)

def probe(clip):
    out = run(["ffprobe", "-v", "error", "-show_entries",
               "format=duration:stream=codec_type,width,height,r_frame_rate,sample_rate,channels",
               "-of", "json", clip]).stdout
    d = json.loads(out)
    info = {"duration": float(d["format"]["duration"]), "has_audio": False}
    for s in d.get("streams", []):
        if s.get("codec_type") == "video":
            info["width"], info["height"] = s.get("width"), s.get("height")
            num, den = s.get("r_frame_rate", "24/1").split("/")
            info["fps"] = float(num) / float(den or 1)
        if s.get("codec_type") == "audio":
            info["has_audio"] = True
            info["audio_sample_rate"] = s.get("sample_rate")
            info["audio_channels"] = s.get("channels")
    return info

def detect_cuts(clip, threshold):
    err = run(["ffmpeg", "-i", clip, "-vf", f"select='gt(scene,{threshold})',showinfo",
               "-f", "null", "-"]).stderr
    return [float(t) for t in re.findall(r"pts_time:([0-9.]+)", err)]

def grab(clip, t, path):
    run(["ffmpeg", "-v", "error", "-ss", f"{max(t,0):.3f}", "-i", clip,
         "-frames:v", "1", path, "-y"])

def audio_stats(clip, start, dur):
    err = run(["ffmpeg", "-ss", f"{start:.3f}", "-t", f"{dur:.3f}", "-i", clip, "-vn",
               "-af", "volumedetect,silencedetect=n=-40dB:d=0.3", "-f", "null", "-"]).stderr
    mean = re.search(r"mean_volume: (-?[0-9.]+) dB", err)
    peak = re.search(r"max_volume: (-?[0-9.]+) dB", err)
    silences = re.findall(r"silence_start: (-?[0-9.]+)", err)
    return {"mean_db": float(mean.group(1)) if mean else None,
            "peak_db": float(peak.group(1)) if peak else None,
            "silent_stretches": len(silences)}

def main():
    if len(sys.argv) < 3:
        print(__doc__); sys.exit(1)
    clip, out = sys.argv[1], sys.argv[2]
    thr = float(sys.argv[sys.argv.index("--threshold") + 1]) if "--threshold" in sys.argv else 0.25
    os.makedirs(os.path.join(out, "boundaries"), exist_ok=True)
    info = probe(clip)
    fps = info.get("fps", 24)
    step = 1.0 / fps
    cuts = [c for c in detect_cuts(clip, thr) if 0.3 < c < info["duration"] - 0.3]
    bounds = [0.0] + cuts + [info["duration"]]
    shots = []
    for i in range(len(bounds) - 1):
        s, e = bounds[i], bounds[i + 1]
        n = i + 1
        f_first = f"shot{n:02d}_first.png"; f_mid = f"shot{n:02d}_mid.png"; f_last = f"shot{n:02d}_last.png"
        grab(clip, s + step, os.path.join(out, f_first))
        grab(clip, (s + e) / 2, os.path.join(out, f_mid))
        grab(clip, e - 2 * step, os.path.join(out, f_last))
        shot = {"shot": n, "start": round(s, 3), "end": round(e, 3), "duration": round(e - s, 3),
                "frames": {"first": f_first, "mid": f_mid, "last": f_last}}
        if info["has_audio"]:
            shot["audio"] = audio_stats(clip, s, e - s)
        shots.append(shot)
    for i in range(len(shots) - 1):
        a, b = shots[i], shots[i + 1]
        grab(clip, a["end"] - 2 * step, os.path.join(out, "boundaries", f"join{a['shot']:02d}-{b['shot']:02d}_out.png"))
        grab(clip, b["start"] + step, os.path.join(out, "boundaries", f"join{a['shot']:02d}-{b['shot']:02d}_in.png"))
    cols = 5
    rows = max(1, int(info["duration"] + cols - 1) // cols)
    run(["ffmpeg", "-v", "error", "-i", clip, "-vf",
         f"fps=1,scale=400:-1,drawtext=text='%{{pts\\:hms}}':x=5:y=5:fontsize=18:fontcolor=yellow:box=1:boxcolor=black,tile={cols}x{rows}",
         "-frames:v", "1", os.path.join(out, "contact_sheet.png"), "-y"])
    report = {"clip": os.path.basename(clip), **info, "cut_threshold": thr, "shots": shots}
    with open(os.path.join(out, "shots.json"), "w") as f:
        json.dump(report, f, indent=2)
    print(f"{len(shots)} shots found. Audio track: {'yes' if info['has_audio'] else 'NO'}.")
    for s in shots:
        a = s.get("audio", {})
        print(f"  shot {s['shot']:02d}: {s['start']:6.2f}-{s['end']:6.2f}s ({s['duration']:.2f}s)"
              + (f"  audio mean {a.get('mean_db')} dB, peak {a.get('peak_db')} dB, silent stretches {a.get('silent_stretches')}" if a else ""))

if __name__ == "__main__":
    main()
