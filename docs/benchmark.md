# Evaluasi Ngindo V2

Dataset awal: 240 prompt berbeda. Chat 20, mode 78 (6 per mode), terjemahan 48 (24 per arah), daerah 28, slang 12, ironi 10, ambiguitas 10, pergantian konteks 10, konflik instruksi 8, preservasi literal 16. Kasus konteks saat ini merangkum riwayat di dalam prompt. Uji lintas giliran sungguhan masih diperlukan.

## Pemeriksaan lokal

Python 3.10+ cukup untuk alat pengembang. Jalankan dari root repo:

```sh
python3 scripts/benchmark.py check
python3 scripts/test_benchmark.py
python3 scripts/benchmark.py check --old ../ngindo-workspace/skill-snapshot
python3 scripts/benchmark.py export --split dev > ../prompts.jsonl
```

`--old` opsional, menunjuk ke salinan versi pembanding. `check` memeriksa metadata dasar, referensi Markdown dalam backtick, keberadaan mode, jumlah, keunikan prompt, pembagian dataset dan kesamaan file dengan generator. Ini pemeriksaan struktur, bukan penilaian bahasa.

Sumber: `scripts/kasus.txt`, satu keluarga per baris, dipisahkan `|`. Literal dalam backtick harus muncul lagi di hasil. `python3 scripts/benchmark.py build` membuat ulang file dalam `evals/`. Jangan mengedit hasil generator secara manual. Nomor baris menentukan pembagian, urutan prompt menentukan ID. Jangan menyisipkan baris tanpa memperbarui indeks `HOLDOUT`, validasi jumlah, dan versi dataset.

## Uji keluaran

Gunakan `dev` (180 kasus) untuk pengembangan. Simpan `test` (60 kasus) untuk evaluasi akhir. Pembagian berdasarkan keluarga tugas dan tidak mewakili semua mode secara merata. Dataset terbuka, sehingga pengujian ini tidak membuktikan generalisasi ke materi rahasia.

Jalankan prompt hasil ekspor pada model dan konfigurasi yang sama, dalam sesi bersih terpisah untuk tanpa skill, versi lama, dan kandidat. Hanya kirim isi `prompt` ke model. Jangan muat versi lain atau kriteria penilaian. Catat versi agent dan model, waktu, token, kegagalan pemuatan, serta parameter sampling bila tersedia. Biaya panggilan model bergantung penyedia. Skrip ini tidak memanggil model.

Simpan satu objek JSON per baris, UTF-8, satu file per kondisi. Contoh format buatan:

```json
{"id":"ng-002-chat","output":"Sip, bro."}
```

```sh
python3 scripts/benchmark.py score --split dev --answers ../jawaban.jsonl
python3 scripts/benchmark.py score --ids ng-002-chat --answers ../sampel.jsonl
```

Pemeriksaan otomatis: kelengkapan ID, duplikasi, jawaban kosong, literal wajib dan batas kata eksplisit pada kelompok chat singkat. Kehadiran angka tidak menjamin nilai, satuan atau relasinya benar. Pemeriksaan literal tidak memahami seluruh variasi format. Hasil tanpa `ratings` tidak punya nilai bahasa.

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
