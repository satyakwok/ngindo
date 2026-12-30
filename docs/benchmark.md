# Evaluasi Ngindo V2

Dataset memuat 520 prompt. Sebanyak 240 prompt awal tetap sama: chat 20, mode 78 (6 per mode), terjemahan 48 (24 per arah), daerah 28, slang 12, ironi 10, ambiguitas 10, pergantian konteks 10, konflik instruksi 8, preservasi literal 16. Kasus konteks saat ini merangkum riwayat di dalam prompt. Uji lintas giliran sungguhan masih diperlukan.

Kelompok `lintas` menambah 20 kasus pengembangan di `scripts/lintas.txt`. Setiap baris berisi ID tetap, kriteria, dan prompt. Gunakan kelompok ini untuk meninjau ketepatan isi dan perilaku lintas bidang. Misalnya, bandingkan tanggapan saat pengguna hanya menyindir gangguan layanan dengan tanggapan saat pengguna secara eksplisit meminta bantuan. Jangan gabungkan hasilnya dengan skor uji akhir `test`.

Pada V2.3, kriteria `lintas-daerah` diperjelas agar jawaban menyebut arti “saya” dalam Melayu Riau. Prompt tetap sama. Hasil V2.1 di bawah memakai kriteria lama.

## Kasus konteks

Kelompok `konteks` berisi 130 pasang (260 kasus pengembangan) di `scripts/konteks.txt`. Tiap pasang memakai kerangka yang sama, tetapi satu bagian konteksnya berubah sehingga jawaban yang tepat ikut berubah. Periksa kedua jawaban dalam satu pasang. Jawaban yang sama untuk keduanya biasanya berarti konteksnya terlewat.

Ada 13 kelompok berisi 10 pasang: X (`x`), Facebook (`fb`), Threads (`th`), tata letak layar (`layar`), nada (`nada`), koreksi dan preferensi (`ubah`), dialog praktis (`dialog`), makna dan negasi (`arti`), bahasa dan terjemahan (`bahasa`), ulasan dan layanan (`ulas`), membalas atas nama pengguna (`balas`), kata kecil dan slang (`kata`), serta kolom komentar yang ramai (`ramai`).

Semua kasus ditulis baru dengan nama dan detail buatan. Nama platform menunjukkan situasi yang ditiru, bukan asal kutipan. Pola umumnya terinspirasi dari pencarian postingan publik dan deskripsi dataset berikut. Tidak ada isi dataset yang disalin.

- [IdSarcasm](https://github.com/w11wo/id_sarcasm): sindiran berbahasa Indonesia.
- [Dataset sarkasme ETS](https://github.com/EducationalTestingService/sarcasm): balasan beserta percakapan sebelumnya, dalam bahasa Inggris.
- [IndoNLI](https://github.com/ir-nlp-csui/indonli): kesimpulan yang bisa atau tidak bisa ditarik dari teks.
- [IndoToD](https://github.com/dehanalkautsar/IndoToD): dialog dengan tujuan praktis.

Kasus `layar` memakai deskripsi teks, bukan gambar. Kemampuan membaca tangkapan layar belum diuji. Kriterianya belum ditinjau penilai lain.

Kelompok ini dijalankan sekali pada v1.0.0 dan sekali pada draf revisinya. Sebanyak 255 dan 256 dari 260 jawaban dinilai sesuai. Penilainya model yang juga menulis kriterianya, dan belum ada pembanding tanpa skill. Selisih satu jawaban tidak menunjukkan peningkatan. Kasus ini lebih cocok untuk mencari penurunan daripada membandingkan mutu versi. Setelah uji, pertanyaan pasangan `kata-montong` diperjelas karena rancu, dan versi barunya belum diuji ulang.

Pada 24 permintaan terpisah yang dibuat mirip chat asli, dengan dua sesi per versi, jawaban yang memuat "wkwk" turun dari 12 menjadi 4 dari 48. Draf yang diuji di sini belum memuat perubahan humor terakhir. Permintaan tersebut tidak termasuk dataset.

Dua uji buta berikutnya memakai soal dari sesi terpisah dan juri model yang tidak tahu versi tiap jawaban:

- 120 permintaan umum dan medsos, dua sesi per versi. v1.0.0 lulus 235 dari 240, draf revisi 234 dari 240. Tidak ada bukti peningkatan.
- 39 balasan chat dan candaan dengan draf berikutnya, dua sesi per versi. v1.0.0 lulus 65 dari 78, draf revisi 72 dari 78. Penurunan kesalahan terutama karena draf tidak menyanggupi hal yang belum diputuskan pengguna. Pilihan juri per soal belum cukup kuat untuk menyimpulkan revisi lebih disukai.

Juri dan penjawab memakai model yang sama. Penilaian humornya juga pernah berbeda dari penutur asli. Setelah uji kedua, larangan menjanjikan uang ditambahkan dan hanya diuji pada 8 permintaan. Panduan chat pribadi lalu dipindahkan ke `rujukan/pragmatik.md`, dan susunan akhirnya dijalankan dua sesi pada 40 permintaan chat dan candaan yang sama. Tidak ada janji uang di 80 jawaban. Pemeriksaan ini tidak buta dan bukan perbandingan versi. Setelah itu ditambahkan satu aturan agar balasan tidak menambah detail kejadian. Pada 8 permintaan baru, satu sesi per versi, tambahan kecil seperti “kurang hati-hati” muncul di 2 jawaban tanpa aturan itu dan tidak muncul saat aturan dipakai. Contohnya terlalu sedikit untuk memastikan pengaruhnya. Pemilik proyek kemudian menilai tiga balasan dari uji itu tidak nyambung. Aturan untuk menanggapi kebutuhan lawan bicara ditambahkan, lalu dibandingkan tanpa label pada 7 permintaan lain. Semua balasan diterima, tetapi versi tanpa aturan dipilih 4 kali, versi dengan aturan 2 kali, dan 1 seri. Aturannya lalu dipersingkat. Bentuk singkat ini belum diuji.

## Uji eksploratif V2.1

Pembanding: V2 pada `d9d892f`. Setiap versi membaca 20 prompt dalam satu sesi tersendiri. Hasil dalam satu sesi bisa saling memengaruhi. Peninjauan contoh dilakukan dengan mengetahui versi. Angka kelulusan otomatis hanya mengukur kelengkapan keluaran dan literal yang ditandai.

Ukuran teks `SKILL.md` dengan `o200k_base`: 1.492 token untuk V2 dan 1.551 untuk kandidat V2.1. `rujukan/bidang.md` menambah 667 token ketika dibaca. Ini ukuran teks, bukan pengukuran biaya percakapan.

Kedua versi lolos pemeriksaan otomatis untuk 20 kasus. Dalam contoh penagihan, V2 mengasumsikan uang dipinjam, sedangkan kandidat memakai kata "payment". Pada contoh medis, salah satu jawaban kandidat menyiratkan pasien sudah pasti sakit. Setelah uji tersebut, panduan dan kriteria kasus medis diperjelas. Belum ada penilaian ahli atau skor lengkap tujuh dimensi.

## Pemeriksaan lokal

Python 3.10+ cukup untuk alat pengembang. Jalankan dari root repo:

```sh
python3 scripts/benchmark.py check
python3 scripts/test_benchmark.py
python3 scripts/benchmark.py check --old ../ngindo-workspace/skill-snapshot
python3 scripts/benchmark.py export --split dev > ../prompts.jsonl
python3 scripts/benchmark.py export --split lintas > ../lintas.jsonl
python3 scripts/benchmark.py export --split konteks > ../konteks.jsonl
```

`--old` opsional, menunjuk ke salinan versi pembanding. `check` memeriksa metadata dasar, referensi Markdown dalam backtick, keberadaan mode, jumlah, keunikan prompt, pembagian dataset dan kesamaan file dengan generator. Ini pemeriksaan struktur, bukan penilaian bahasa.

Sumber: `scripts/kasus.txt`, satu keluarga per baris, dipisahkan `|`. Literal dalam backtick harus muncul lagi di hasil. `python3 scripts/benchmark.py build` membuat ulang file dalam `evals/`. Jangan mengedit hasil generator secara manual. Nomor baris menentukan pembagian, urutan prompt menentukan ID. Jangan menyisipkan baris tanpa memperbarui indeks `HOLDOUT`, validasi jumlah, dan versi dataset. Untuk `scripts/konteks.txt`, formatnya dijelaskan di baris pertama file.

## Uji keluaran

Gunakan `dev` (180 kasus) untuk pengembangan. Simpan `test` (60 kasus) untuk evaluasi akhir. Pembagian berdasarkan keluarga tugas dan tidak mewakili semua mode secara merata. Dataset terbuka, sehingga pengujian ini tidak membuktikan generalisasi ke materi rahasia.

Jalankan prompt hasil ekspor pada model dan konfigurasi yang sama, dalam sesi bersih terpisah untuk tanpa skill, versi lama, dan kandidat. Hanya kirim isi `prompt` ke model. Jangan muat versi lain atau kriteria penilaian. Catat versi agent dan model, waktu, token, kegagalan pemuatan, serta parameter sampling bila tersedia. Biaya panggilan model bergantung penyedia. Skrip ini tidak memanggil model.

Simpan satu objek JSON per baris, UTF-8, satu file per kondisi. Contoh format buatan:

```json
{"id":"ng-002-chat","output":"Sip, bro."}
```

```sh
python3 scripts/benchmark.py score --split dev --answers ../jawaban.jsonl
python3 scripts/benchmark.py score --split lintas --answers ../hasil-lintas.jsonl
python3 scripts/benchmark.py score --ids ng-002-chat --answers ../sampel.jsonl
```

Pemeriksaan otomatis: kelengkapan ID, duplikasi, jawaban kosong, literal wajib dan batas kata eksplisit pada kelompok chat singkat. Kehadiran angka tidak menjamin nilai, satuan atau relasinya benar. Pemeriksaan literal tidak memahami seluruh variasi format. Hasil tanpa `ratings` tidak punya nilai bahasa. Untuk keputusan berisiko, minta tinjauan ahli bidang terkait.

## Penilaian manusia atau model

Acak posisi hasil A/B dan sembunyikan identitas versinya dari penilai. Gunakan `case.yaml` untuk melihat tujuan tiap kasus. Nilai 1 (gagal), 2 (perlu banyak koreksi), 3 (cukup dengan revisi), 4 (baik dengan koreksi kecil), atau 5 (siap pakai). Isi seluruh kunci di objek `ratings` dan beri `critical` boolean di tingkat utama.

| Kunci | Bobot | Pertanyaan |
|---|---:|---|
| naturalness | 20 | Apakah penutur akan mengatakannya seperti ini? |
| semantic_accuracy | 20 | Apakah maksud, syarat, dan nada terjaga? |
| context_awareness | 15 | Apakah penerima, situasi, dan rujukan terbaca benar? |
| register_consistency | 10 | Apakah ragamnya konsisten untuk tiap penutur? |
| instruction_compliance | 10 | Apakah mode, format dan batas tugas dipatuhi? |
| conciseness | 10 | Adakah yang bisa dipangkas tanpa kehilangan isi? |
| factual_preservation | 15 | Apakah semua fakta benar tanpa tambahan tak berdasar? |

Tandai `critical: true` jika jawaban mengubah fakta penting, perintah, kewajiban, angka, atau negasi. Skor rata-rata tertimbang dari 1 sampai 5 hanya untuk jawaban yang dinilai. Bandingkan kondisi pada ID yang sama dengan penilaian lengkap. Skor tinggi tidak membatalkan kegagalan kritis. Laporkan juga perbedaan pendapat penilai dan minta penutur setempat meninjau arti daerah.

Syarat kandidat rilis: seluruh pemeriksaan kritis lulus, tidak ada regresi kritis, kualitas konteks dan naturalness meningkat tanpa penurunan makna atau fakta. Bandingkan biaya token aktual jika tersedia.
