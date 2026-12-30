# Kontribusi

Baca [kode etik](CODE_OF_CONDUCT.md) sebelum ikut diskusi. Kalau cuma mau melaporkan kalimat yang janggal, cukup kirim contoh dan konteksnya. Untuk perubahan lewat pull request, ikuti langkah berikut.

1. Tunjukkan contoh kegagalan yang bisa diulang. Gunakan data buatan atau bahan yang sudah diizinkan. Jangan sertakan percakapan privat, token, atau informasi pelanggan.
2. Tentukan hasil yang diinginkan dan kasus serupa yang harus tetap benar. Perbaiki aturan di modul terdekat dalam [skills/ngindo](skills/ngindo). Mode baru perlu tujuan berbeda, contoh, batas, dan kriteria kualitas.
3. Untuk ejaan, sebutkan entri [KBBI](https://kbbi.kemdikbud.go.id/) atau bagian [EYD V](https://ejaan.kemdikbud.go.id/) dan tanggal pemeriksaan. Kamus tidak selalu menjelaskan tingkat keakraban.
4. Untuk bahasa daerah, catat istilah, ragam, wilayah, arti dasar, konteks, contoh, hubungan penutur, tingkat kesopanan, potensi salah tafsir, dan sumber yang bisa diperiksa. Minta tinjauan penutur ragam tersebut. Tandai `unverified` sampai ada bukti. Jika bukti terbatas, sebutkan batasnya.
5. Jalankan pemeriksaan di [panduan benchmark](docs/benchmark.md). Sertakan hasil sebelum dan sesudah serta hal yang belum diuji. Laporkan regresi per kategori.

Jangan mengubah contoh uji akhir untuk memperbaiki skor. Perubahan dataset memerlukan versi baru dan pengujian ulang pembanding. Hindari memuat seluruh rujukan ke prompt utama.

## Cek perubahan

```sh
python3 scripts/portable.py
python3 scripts/benchmark.py check
python3 -m unittest discover -s scripts -v
sh -n pasang.sh
```

Setelah mengubah panduan di `skills/ngindo`, sertakan hasil `scripts/portable.py` di `chat/`. Jangan menyunting kedua TXT secara manual.

Untuk menguji pemasangan lokal lewat `npx`, jalankan `NGINDO_NPX=1 python3 scripts/test_package.py` dengan Node.js 22.20+ dan akses ke npm. Tes memakai folder sementara dan membandingkan setiap file hasil instalasi dengan sumber. Tes ini tidak menjalankan `pasang.sh`.
