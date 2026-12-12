# Auto Cut Video — Skill Muse AI

Potong video jadi seri **PART 1, PART 2, PART 3, ...** secara otomatis.

Kirim tautan video online atau unggah berkas video, pilih mau dipotong per
berapa detik — paling rendah **10 detik**, paling besar **5 menit** — lalu
seluruh video dipotong berurutan tanpa ada bagian yang terlewat. Setiap
potongan vertikal **9:16 (1080x1920)** dengan latar blur dan label
**PART n** terbakar di atas layar, siap diposting berurutan di
Facebook Reels, TikTok, atau YouTube Shorts.

## Cara pakai

Di Muse AI, cukup bilang:

> Muse, pasang skill Auto Cut Video dari https://github.com/tutorialunfaed3/Auto-Cut-Video-skill

Setelah terpasang, kirim link/berkas video dan sebut potongannya, misalnya
"potong per 10 detik" atau "jadikan part per 1 menit". Pilihan cepat:
10 detik, 15 detik, 30 detik, 1 menit, 2 menit, 3 menit, 5 menit — atau
angka bebas di antaranya.

## Manual (tanpa Muse)

Kebutuhan: Python 3, ffmpeg, dan yt-dlp (`pip install yt-dlp`) untuk
masukan berupa tautan.

```bash
python3 scripts/auto_cut.py <tautan-atau-berkas> --per 30 --out hasil/
```

- `--per <detik>` — durasi tiap potongan (10–300 detik)
- `--format original` — rasio asli, bukan vertikal 9:16
- `--no-label` — tanpa label PART n

Hasil: `part-01.mp4`, `part-02.mp4`, ... + `ringkasan.json`. Potongan
terakhir boleh lebih pendek; sisa di bawah 3 detik otomatis digabung ke
potongan sebelumnya.

## Catatan

Untuk monetisasi, tambahkan narasi/komentar sendiri pada tiap part —
jangan unggah ulang mentah karya orang lain.

skill github by: abdmurad

Lisensi: MIT
