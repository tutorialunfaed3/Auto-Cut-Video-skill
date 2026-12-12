#!/usr/bin/env python3
"""Auto Cut Video — potong video jadi bagian-bagian sama panjang berurutan.

Input: tautan video online (YouTube dll.) atau berkas video lokal.
Output: part-01.mp4, part-02.mp4, ... masing-masing berlabel "PART n"
terbakar di layar, siap posting berurutan (Reels/TikTok/Shorts).

Contoh:
  auto_cut.py <url-atau-berkas> --per 30 --out ~/workspace/autocut/judul/
  auto_cut.py video.mp4 --per 60 --format original
"""
import argparse
import json
import math
import os
import subprocess
import sys

MIN_PER = 10    # detik, potongan terpendek
MAX_PER = 300   # detik (5 menit), potongan terpanjang
FONT_CANDIDATES = [
    "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
    "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf",
    "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
]


def run(cmd):
    print("+", " ".join(str(c) for c in cmd), flush=True)
    r = subprocess.run(cmd, capture_output=True, text=True)
    if r.returncode != 0:
        sys.stderr.write(r.stderr[-3000:])
        raise SystemExit(f"Perintah gagal (exit {r.returncode}): {cmd[0]}")
    return r.stdout


def probe_duration(path):
    out = run(["ffprobe", "-v", "error", "-show_entries", "format=duration",
               "-of", "json", path])
    return float(json.loads(out)["format"]["duration"])


def download(url, work_dir):
    """Unduh video (maks 1080p) dengan yt-dlp; kembalikan path berkas."""
    try:
        import yt_dlp  # noqa: F401
    except ImportError:
        raise SystemExit(
            "yt-dlp belum terpasang. Pasang dulu: pip install yt-dlp")
    os.makedirs(work_dir, exist_ok=True)
    out_tpl = os.path.join(work_dir, "source.%(ext)s")
    run([sys.executable, "-m", "yt_dlp", "--no-playlist",
         "-f", "bv*[height<=1080]+ba/b[height<=1080]/b",
         "--merge-output-format", "mp4", "-o", out_tpl, url])
    for name in sorted(os.listdir(work_dir)):
        if name.startswith("source."):
            return os.path.join(work_dir, name)
    raise SystemExit("Unduhan selesai tetapi berkas sumber tidak ditemukan.")


def find_font():
    for f in FONT_CANDIDATES:
        if os.path.exists(f):
            return f
    return None


def cut_part(src, start, length, dst, fmt, label):
    font = find_font()
    label_filter = ""
    if label and font:
        fontsize = 72 if fmt == "vertical" else 56
        label_filter = (
            f",drawtext=fontfile={font}:text='{label}'"
            f":fontsize={fontsize}:fontcolor=white:borderw=4:bordercolor=black"
            f":x=(w-text_w)/2:y=60"
        )
    if fmt == "vertical":
        # 1080x1920, latar blur dari video itu sendiri (gaya Auto Clipper)
        vf = (
            "split[a][b];"
            "[a]scale=1080:1920:force_original_aspect_ratio=increase,"
            "crop=1080:1920,boxblur=40:2[bg];"
            "[b]scale=1080:-2[fg];"
            "[bg][fg]overlay=(W-w)/2:(H-h)/2"
            + label_filter
        )
    else:
        vf = "null" + label_filter
    run(["ffmpeg", "-y", "-ss", f"{start:.3f}", "-i", src,
         "-t", f"{length:.3f}", "-vf", vf,
         "-c:v", "libx264", "-preset", "veryfast", "-crf", "20",
         "-c:a", "aac", "-b:a", "160k", "-movflags", "+faststart", dst])


def main():
    ap = argparse.ArgumentParser(description="Auto Cut Video")
    ap.add_argument("input", help="Tautan video online atau berkas video lokal")
    ap.add_argument("--per", type=float, required=True,
                    help=f"Durasi tiap potongan dalam detik ({MIN_PER}-{MAX_PER})")
    ap.add_argument("--out", default=None, help="Folder hasil (bawaan: ./autocut-out)")
    ap.add_argument("--format", choices=["vertical", "original"],
                    default="vertical",
                    help="vertical = 9:16 1080x1920 latar blur; original = rasio asli")
    ap.add_argument("--no-label", action="store_true",
                    help="Jangan bakar label PART n di layar")
    args = ap.parse_args()

    if not (MIN_PER <= args.per <= MAX_PER):
        raise SystemExit(
            f"--per harus antara {MIN_PER} detik dan {MAX_PER} detik (5 menit).")

    out_dir = os.path.abspath(args.out or "autocut-out")
    os.makedirs(out_dir, exist_ok=True)

    if args.input.startswith(("http://", "https://")):
        src = download(args.input, os.path.join(out_dir, "_sumber"))
    else:
        src = os.path.abspath(args.input)
        if not os.path.exists(src):
            raise SystemExit(f"Berkas tidak ditemukan: {src}")

    total = probe_duration(src)
    n_parts = max(1, math.ceil(total / args.per))
    # Potongan terakhir yang terlalu pendek (<3 detik) digabung ke sebelumnya
    if n_parts > 1 and total - (n_parts - 1) * args.per < 3:
        n_parts -= 1

    parts = []
    for i in range(n_parts):
        start = i * args.per
        length = min(args.per, total - start) if i < n_parts - 1 else total - start
        dst = os.path.join(out_dir, f"part-{i + 1:02d}.mp4")
        label = None if args.no_label else f"PART {i + 1}"
        cut_part(src, start, length, dst, args.format, label)
        parts.append({"part": i + 1, "file": dst, "start": round(start, 2),
                      "duration": round(probe_duration(dst), 2)})

    summary = {"source": args.input, "total_duration": round(total, 2),
               "per_seconds": args.per, "format": args.format,
               "parts": parts}
    with open(os.path.join(out_dir, "ringkasan.json"), "w") as f:
        json.dump(summary, f, indent=2, ensure_ascii=False)
    print(json.dumps(summary, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
