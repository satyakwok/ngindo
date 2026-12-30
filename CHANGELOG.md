# Catatan perubahan

## v1.2.1

Perbaikan untuk balasan komentar dan penyuntingan. Jumlah mode dan cara pasang tidak berubah.

- Perjelas `AGENTS.md` agar pembuka kosong seperti "Di era digital ini" ikut dihapus saat merapikan tulisan.
- Di mode gaul, kenali dulu maksud komentar. Pujian singkat seperti "GOKIL WKWK" cukup dibalas terima kasih.
- Di mode gaul, baca sindiran dan emoji dari isi post, dan jangan menebak sapaan seperti "bang" ke orang yang tidak dikenal.

## v1.2.0

Ngindo sekarang lebih ketat menjaga fakta dan membuang kalimat kosong khas AI. Tetap ada 13 mode.

- Tambahkan panduan TXT lengkap dan ringkas untuk chatbot yang tidak memuat skill.
- Perjelas cara menjaga fakta pribadi, menangani keputusan yang belum dibuat, menyunting kalimat kosong, dan memeriksa panjang jawaban.
- Jangan menambah perasaan, waktu, lokasi, atau imbauan ke caption dan pengumuman. Ajakan membeli hanya ditulis kalau diminta.
- Tambahkan `AGENTS.md` sebagai satu instruksi untuk beberapa agent, serta panduan agar Ngindo berlaku di chat baru.
- Tambahkan 20 kasus uji untuk kalimat kosong khas AI dan 20 untuk kepatuhan pada instruksi. Periksa jumlah kata pada empat kasus dengan target pasti.

## v1.1.0

Ngindo sekarang lebih hati-hati saat membalas chat dan komentar atas nama pengguna. Jumlah mode dan cara pasang tidak berubah.

- Tambahkan 260 kasus uji konteks dalam 130 pasang. Tiap pasang memakai kerangka permintaan yang sama dengan konteks berbeda. ID dan isi 260 kasus sebelumnya tetap sama.
- Perjelas cara membalas di mode gaul: "wkwk" bukan pembuka otomatis, keluhan diakui tanpa tertawa, dan balasan berhenti tanpa ajakan atau info yang tidak ditanya.
- Saat membalas atas nama pengguna, jangan menyanggupi ajakan, permintaan, atau pembayaran yang belum dia putuskan.
- Tambahkan panduan membalas chat pribadi: beri perhatian seperlunya, akui kesalahan, dan jangan menambah kejadian atau janji ganti rugi.
- Untuk aturan yang tanggal mulainya tidak disebut, jelaskan cara menghitungnya tanpa memperkirakan hasil.
- Tambahkan variasi contoh humor dan hindari rumus lelucon yang berulang.
- Jaga sudut bicara dalam terjemahan, supaya cerita tentang niat tidak berubah menjadi pesan langsung.

## v1.0.0

Rilis publik pertama Ngindo mencakup 13 mode penulisan, penyesuaian gaya berdasarkan contoh, serta terjemahan Indonesia dan Inggris dua arah. Paket `ngindo.skill` dan `ngindo.zip` berisi panduan dan lisensi MIT.

V2 sampai V2.3 di bawah ini adalah nama tahap pengembangan sebelum rilis pertama. Penomoran rilis publik dimulai dari v1.0.0.

### V2.3

- Ganti demo GIF di README dengan contoh pesan yang bisa langsung disalin.
- Tambahkan panduan untuk menafsirkan pesan singkat, membedakan permintaan dari janji, dan menjaga acuan kata ganti.
- Sertakan rujukan EYD V serta contoh penulisan partikel dan gabungan kata.
- Catat “awak” yang berarti “saya” dalam pemakaian Melayu Riau yang dilaporkan pengguna dan dalam contoh tertulis bahasa Minangkabau.

### V2.2

- Pindahkan paket ke `skills/ngindo/` agar kasus uji dan alat pengembang tidak ikut terpasang. Jika sebelumnya membuka `SKILL.md` dari root repo, gunakan `skills/ngindo/SKILL.md`.
- Tambahkan demo, contoh hasil dalam bentuk teks dan panduan pemasangan lewat `npx`.
- Siapkan pemeriksaan struktur, tautan lokal, kasus uji, dan isi paket hasil instalasi pada setiap pull request. Sediakan formulir untuk melaporkan masalah bahasa dan instalasi.

### V2.1

- Bedakan curhat, sindiran, permintaan bantuan, dan keadaan yang berisiko.
- Pisahkan teks siap kirim dari templat. Pertahankan maksud penagihan dan waktu dalam terjemahan.
- Tambahkan panduan untuk menjelaskan angka, membandingkan pilihan, menilai bukti, dan menyampaikan risiko sesuai kebutuhan pembaca.
- Tambahkan 20 kasus lintas bidang. ID dan pembagian 240 kasus awal tetap sama.

### V2

- Pemilihan ragam mempertimbangkan penerima, tujuan, cakupan instruksi, dan contoh penulis.
- Tujuh mode lama dipertahankan. Ditambahkan developer, professional, academic, humor, storytelling, dan custom.
- Terjemahan mendukung dua arah. Panduan membedakan kemungkinan, izin, kewajiban, dan tingkat kepastian.
- Rujukan slang dan tujuh kelompok wilayah tersedia untuk ditinjau. Entri wilayah belum terverifikasi.
- Tersedia 240 definisi kasus, pemeriksaan struktur dan alat penilaian keluaran.
- Perbandingan eksploratif lima prompt menemukan tambahan klaim kegunaan kaus. Setelah revisi, uji ulang kaus dan ransel menghasilkan templat tanpa klaim kegunaan tambahan. Belum ada penilaian penuh atau bukti keunggulan V2.
- Installer lokal tersedia. Belum dijalankan. Dukungan lintas agent masih perlu diuji.
- Pada 24 prompt pengembangan yang sama, jawaban tanpa Ngindo dan dengan V2 lolos pemeriksaan otomatis. Belum ada penilaian lengkap untuk tujuh dimensi kualitas.
