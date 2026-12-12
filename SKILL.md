---
name: auto_cut_video
description: Potong video (tautan online atau unggahan berkas) menjadi bagian-bagian sama panjang berurutan, per 10 detik sampai 5 menit sesuai permintaan, vertikal 9:16 dengan label PART 1, PART 2, dan seterusnya terbakar di layar. Cocok untuk seri posting berurutan di Reels/TikTok/Shorts.
---

# Auto Cut Video — Potong Video Jadi Seri PART 1, 2, 3, ...

Skill ini memotong seluruh video secara berurutan tanpa ada bagian yang
terlewat. Pengguna mengirim tautan video online atau mengunggah berkas
video, memilih mau dipotong per berapa detik (paling rendah 10 detik,
paling besar 5 menit), lalu setiap potongan keluar vertikal 9:16 dan
berlabel "PART 1", "PART 2", dan seterusnya sesuai urutan potongannya,
siap diposting sebagai seri.

## Kapan dipakai

- Pengguna mengirim tautan/berkas video dan meminta dipotong per sekian
  detik/menit, dibuat part-part, atau dijadikan seri.
- Pengguna berkata "auto cut", "potong per 30 detik", "jadikan part 1 2 3",
  atau sejenisnya.

## Kebutuhan

- Python 3
- ffmpeg (di PATH sistem)
- yt-dlp untuk masukan berupa tautan: `pip install yt-dlp`

## Langkah kerja

1. Terima masukan pengguna: tautan video online ATAU berkas video unggahan.
2. Tanyakan durasi tiap potongan bila belum disebutkan. Pilihan cepat:
   10 detik, 15 detik, 30 detik, 1 menit, 2 menit, 3 menit, 5 menit —
   atau angka bebas antara 10 detik sampai 5 menit. Format bawaan:
   vertikal 9:16 dengan label PART n; tawarkan rasio asli / tanpa label
   hanya bila pengguna memintanya.
3. Jalankan skrip dari folder skill ini:

   ```
   python3 scripts/auto_cut.py <tautan-atau-berkas> --per <detik> \
     --out <folder-hasil>/
   ```

   Opsi: `--format original` untuk rasio asli, `--no-label` untuk tanpa
   label. Video panjang bisa beberapa menit; jalankan di background bila
   perlu dan kabari pengguna prosesnya berjalan.
4. Hasil: `part-01.mp4`, `part-02.mp4`, ... (1080x1920, label PART n di
   atas layar) + `ringkasan.json`. Potongan terakhir boleh lebih pendek;
   sisa di bawah 3 detik otomatis digabung ke potongan sebelumnya.
5. Verifikasi: jumlah part dan durasi tiap part dari ringkasan.json,
   satu frame contoh untuk memastikan label terbaca.
6. Kirim hasil ke pengguna: lampiran tiap part (atau satu ZIP + link
   download bila banyak/besar), sebut total durasi asal, dipotong per
   berapa detik, dan jadi berapa part. Sarankan urutan posting dan
   caption seri sederhana, mis. "PART 1 — lanjutannya di profil ya 👇".
7. Ingatkan seperlunya: untuk monetisasi, tambahkan narasi/komentar
   sendiri; jangan unggah ulang mentah karya orang lain.

## Batas

- Durasi potongan: minimum 10 detik, maksimum 5 menit (300 detik).
- Unduhan tautan dibatasi maks 1080p; playlist tidak diambil (video
  tunggal saja).
