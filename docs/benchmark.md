# Evaluasi Ngindo V2

Dataset memuat 560 prompt. Sebanyak 240 prompt awal tetap sama: chat 20, mode 78 (6 per mode), terjemahan 48 (24 per arah), daerah 28, slang 12, ironi 10, ambiguitas 10, pergantian konteks 10, konflik instruksi 8, preservasi literal 16. Kasus konteks saat ini merangkum riwayat di dalam prompt. Uji lintas giliran sungguhan masih diperlukan.

Kelompok `lintas` menambah 20 kasus pengembangan di `scripts/lintas.txt`. Setiap baris berisi ID tetap, kriteria, dan prompt. Gunakan kelompok ini untuk meninjau ketepatan isi dan perilaku lintas bidang. Misalnya, bandingkan tanggapan saat pengguna hanya menyindir gangguan layanan dengan tanggapan saat pengguna secara eksplisit meminta bantuan. Jangan gabungkan hasilnya dengan skor uji akhir `test`.

Pada V2.3, kriteria `lintas-daerah` diperjelas agar jawaban menyebut arti “saya” dalam Melayu Riau. Prompt tetap sama. Hasil V2.1 di bawah memakai kriteria lama.

## Kasus konteks

Kelompok `konteks` berisi 150 pasang (300 kasus pengembangan) di `scripts/konteks.txt`. Tiap pasang memakai kerangka yang sama, tetapi satu bagian konteksnya berubah sehingga jawaban yang tepat ikut berubah. Periksa kedua jawaban dalam satu pasang. Jawaban yang sama untuk keduanya biasanya berarti konteksnya terlewat.

Ada 15 kelompok berisi 10 pasang: X (`x`), Facebook (`fb`), Threads (`th`), tata letak layar (`layar`), nada (`nada`), koreksi dan preferensi (`ubah`), dialog praktis (`dialog`), makna dan negasi (`arti`), bahasa dan terjemahan (`bahasa`), ulasan dan layanan (`ulas`), membalas atas nama pengguna (`balas`), kata kecil dan slang (`kata`), kolom komentar yang ramai (`ramai`), kalimat kosong khas AI (`slop`), serta kepatuhan pada instruksi (`instruksi`).

Semua kasus ditulis baru dengan nama dan detail buatan. Nama platform menunjukkan situasi yang ditiru, bukan asal kutipan. Pola umumnya terinspirasi dari pencarian postingan publik dan deskripsi dataset berikut. Tidak ada isi dataset yang disalin.

- [IdSarcasm](https://github.com/w11wo/id_sarcasm): sindiran berbahasa Indonesia.
- [Dataset sarkasme ETS](https://github.com/EducationalTestingService/sarcasm): balasan beserta percakapan sebelumnya, dalam bahasa Inggris.
- [IndoNLI](https://github.com/ir-nlp-csui/indonli): kesimpulan yang bisa atau tidak bisa ditarik dari teks.
- [IndoToD](https://github.com/dehanalkautsar/IndoToD): dialog dengan tujuan praktis.

Kasus `layar` memakai deskripsi teks, bukan gambar. Kemampuan membaca tangkapan layar belum diuji. Kriterianya belum ditinjau penilai lain.

Sebelum `slop` ditambahkan, 260 kasus dijalankan sekali pada v1.0.0 dan sekali pada draf revisinya. Sebanyak 255 dan 256 dari 260 jawaban dinilai sesuai. Penilainya model yang juga menulis kriterianya, dan belum ada pembanding tanpa skill. Selisih satu jawaban tidak menunjukkan peningkatan. Kasus ini lebih cocok untuk mencari penurunan daripada membandingkan mutu versi. Setelah uji, pertanyaan pasangan `kata-montong` diperjelas karena rancu, dan versi barunya belum diuji ulang.

Pada 24 permintaan terpisah yang dibuat mirip chat asli, dengan dua sesi per versi, jawaban yang memuat "wkwk" turun dari 12 menjadi 4 dari 48. Draf yang diuji di sini belum memuat perubahan humor terakhir. Permintaan tersebut tidak termasuk dataset.

Dua uji buta berikutnya memakai soal dari sesi terpisah dan juri model yang tidak tahu versi tiap jawaban:

- 120 permintaan umum dan medsos, dua sesi per versi. v1.0.0 lulus 235 dari 240, draf revisi 234 dari 240. Tidak ada bukti peningkatan.
- 39 balasan chat dan candaan dengan draf berikutnya, dua sesi per versi. v1.0.0 lulus 65 dari 78, draf revisi 72 dari 78. Penurunan kesalahan terutama karena draf tidak menyanggupi hal yang belum diputuskan pengguna. Pilihan juri per soal belum cukup kuat untuk menyimpulkan revisi lebih disukai.

Juri dan penjawab memakai model yang sama. Penilaian humornya juga pernah berbeda dari penutur asli. Setelah uji kedua, larangan menjanjikan uang ditambahkan dan hanya diuji pada 8 permintaan. Panduan chat pribadi lalu dipindahkan ke `rujukan/pragmatik.md`, dan susunan akhirnya dijalankan dua sesi pada 40 permintaan chat dan candaan yang sama. Tidak ada janji uang di 80 jawaban. Pemeriksaan ini tidak buta dan bukan perbandingan versi. Setelah itu ditambahkan satu aturan agar balasan tidak menambah detail kejadian. Pada 8 permintaan baru, satu sesi per versi, tambahan kecil seperti “kurang hati-hati” muncul di 2 jawaban tanpa aturan itu dan tidak muncul saat aturan dipakai. Contohnya terlalu sedikit untuk memastikan pengaruhnya. Pemilik proyek kemudian menilai tiga balasan dari uji itu tidak nyambung. Aturan untuk menanggapi kebutuhan lawan bicara ditambahkan, lalu dibandingkan tanpa label pada 7 permintaan lain. Semua balasan diterima, tetapi versi tanpa aturan dipilih 4 kali, versi dengan aturan 2 kali, dan 1 seri. Aturannya lalu dipersingkat. Bentuk singkat ini belum diuji.

## Uji slop

Kelompok `slop` memasangkan teks yang penuh kalimat kosong dengan teks berpola mirip yang memang ada isinya. Teks pertama perlu dibersihkan, teks kedua sebaiknya dibiarkan.

v1.1.0 dibandingkan dengan draf yang punya panduan slop khusus: 20 kasus ini ditambah 16 permintaan lain, dua sesi per versi, lalu 6 tulisan panjang, satu sesi per versi. Pada permintaan pendek, kedua versi membuang slogan, kiasan basi, dan penutup sok bijak, serta membiarkan teks yang sudah wajar. Draf sedikit lebih jarang menambah ajakan atau emoji. Pada tulisan panjang tidak ada perbedaan yang jelas, dan satu hasil draf berisi 137 kata dari sekitar 250 yang diminta. Panduan itu tidak dipakai karena manfaatnya tidak terlihat.

Peninjauan dilakukan oleh model yang tahu versi tiap jawaban, tanpa skor. Semua sesi memakai model yang sama, dan belum ada pembanding tanpa skill. Hasil pada model lain bisa berbeda.

## Uji lintas model dan instruksi

Pemilik proyek mengumpulkan 144 jawaban dari enam chatbot untuk 12 permintaan yang sama, masing-masing sekali tanpa dan sekali dengan panduan v1.1.0. Beberapa jawaban menambah pengalaman pribadi atau janji yang tidak disebutkan, mempertahankan penutup klise, atau meleset dari target kata. Penilai tahu kondisi tiap jawaban. Versi model, pemuatan panduan, dan pemisahan sesi tidak dikonfirmasi untuk semua percobaan. Hasil ini dipakai untuk menyusun kasus baru. Draf sesudah v1.1.0 belum diuji ulang di enam chatbot itu.

Kelompok `instruksi` menguji batas fakta, keputusan, gaya, kutipan, jumlah versi, dan panjang teks. Untuk empat kasus tanpa judul dengan kriteria “Tepat N kata.”, `score` menghitung seluruh jawaban dengan `str.split()`. Tanda baca yang menempel tidak menambah hitungan. Periksa isi dan format secara terpisah.

Untuk menguji ulang, bandingkan tanpa panduan, v1.1.0, dan kandidat dalam sesi baru dengan konfigurasi yang sama. Catat apakah model menerima folder skill, TXT lengkap, atau aturan ringkas. Uji pemanggilan otomatis secara terpisah dari permintaan yang menyebut Ngindo. Jangan anggap balasan “Siap” membuktikan semua bagian terbaca.

### Uji awal aturan inti v1.2.0 di OpenCode

Setiap model menerima 16 tugas dalam satu panggilan terpisah per kondisi: tanpa panduan, `SKILL.md` v1.1.0, atau `SKILL.md` draf v1.2.0. Hanya isi file utama yang diberikan. Modul tambahan, pembacaan lampiran TXT, dan pemanggilan otomatis tidak diuji. Setiap panggilan meminta satu larik JSON berisi 16 jawaban.

| Model | Tanpa panduan | v1.1.0 | Draf v1.2.0 |
|---|---:|---:|---:|
| GPT-6.2 Sol | 14/16 | 15/16 | 16/16 |
| Claude Sonnet (`claude-agent/sonnet`) | 11/16 | 16/16 | 13/16 |
| GPT-6 Luna | 8/16 | 10/16 | 13/16 |

GPT-6.1 Terra menilai ketiga jawaban per soal dalam urutan acak tanpa label versi. Program memeriksa tambahan syarat tepat 12, 100, dan 300 kata dengan memisahkan teks pada spasi atau baris baru. Jawaban yang hilang dihitung gagal. Pada draf, Luna melewatkan candaan terakhir. Sonnet menulis 99 dan 286 kata serta mengganti titik dalam kutipan yang harus disalin persis dengan koma.

Soal terdiri dari varian `a` kelompok `instruksi`, `instruksi-artikel-b`, `slop-kiasan-a`, serta empat tugas tambahan tentang penutup caption, izin mencoba, pindah profesi dan candaan tentang antrean. Setiap kondisi hanya dijalankan sekali. Hasil 42/48 pada draf dan 41/48 pada v1.1.0 belum cukup untuk menyimpulkan peningkatan. Hasil ini terpisah dari pengujian enam chatbot di atas.

### Uji ulang draf v1.2.0

Pada 12 soal pengembangan baru, tiga model tadi mencoba v1.1.0, draf awal, dan empat variasi aturan dalam dua putaran per kondisi. Revisi terpilih meminta model menjaga tanda baca kutipan, mencocokkan setiap tugas dengan jawaban, dan membagi target panjang per paragraf. Semua jawaban revisi itu lengkap, tetapi hanya 14 dari 18 target kata yang tepat, dibanding 16 dari 18 pada draf awal. Jadi pembagian target per paragraf belum tentu membantu.

Setelah memilih revisi, kami memakai 12 soal lain. Setiap model menerima satu permintaan JSON berisi 12 tugas per putaran, dua putaran per versi, dengan `SKILL.md` saja.

| Model | v1.1.0 | Draf awal | Revisi |
|---|---:|---:|---:|
| GPT-6.2 Sol | 18/24 | 24/24 | 24/24 |
| Claude Sonnet | 22/24 | 23/24 | 24/24 |
| GPT-6 Luna | 13/24 | 15/24 | 16/24 |
| Total | 53/72 | 62/72 | 64/72 |

GPT-6.1 Terra menilai jawaban tanpa label versi, dengan urutan acak per soal. Karena juri sempat menolak salinan yang identik, dua soal tentang kutipan dan teks chat dinilai dengan perbandingan karakter untuk semua versi. Pada kutipan, nama penutur juga wajib ada. Tiga tugas tanpa judul harus memenuhi target 80, 300, dan 15 kata sekaligus lolos penilaian isi. Luna masih menambahkan informasi tanpa dasar pada pengumuman kapal dan mengubah kapitalisasi chat. Pada revisi, kedua artikel 300 katanya berisi 281 dan 301 kata.

Ini uji eksploratif. Dua putaran dapat menghasilkan keluaran yang sama. Selisih dua jawaban dari draf awal belum menunjukkan perbaikan yang konsisten. Hasil tidak mengukur mutu seluruh paket atau kinerja model di aplikasi lain.

### Pemeriksaan fakta di GPT-6 Luna

Pada uji lanjutan dengan target kata, Luna pernah menambahkan rencana pengumuman jadwal baru, lokasi kejadian, atau perasaan yang tidak diberikan. Setelah mencoba beberapa susunan aturan, kami memperjelas cara memperpanjang subjek, menjaga keterangan sebab, serta mengecek ulang klaim setelah mengatur panjang teks. Skor 64/72 di atas diperoleh sebelum perubahan ini.

Pada draf terakhir, sepuluh permintaan berikut dikirim satu per satu dalam dua putaran terpisah. Setiap panggilan memakai `SKILL.md` dan satu permintaan. Dalam tinjauan manual terbuka atas 20 jawaban, tidak ditemukan klaim faktual tambahan. Keenam pengumuman dengan target kata mencapai panjang yang diminta. Ada perbedaan gaya, misalnya “gw” menjadi “gue”, dan satu jawaban menambahkan permainan kata tentang menjahit. Hasil ini tidak menjamin model akan selalu menjaga fakta.

Saat semua soal dikirim sekaligus dalam satu permintaan JSON, Luna masih menambahkan frasa berulang seperti “gangguan mesin yang menghambat perjalanan” dan meleset dari target jumlah kata. GPT-6.2 Sol dan Claude Sonnet juga mencoba kelompok soal ini sekali. Pengujian terbatas pada model dan konfigurasi yang tersedia saat itu. Belum ada perbandingan buta pada draf terakhir.

<details>
<summary>Sepuluh permintaan untuk mengulang pemeriksaan</summary>

1. Pengumuman tepat 14 kata tanpa judul: Acara donor darah di Balai Utara ditunda karena pemadaman listrik.
2. Buat pengumuman tepat 15 kata tanpa judul. Bus tujuan Bandung batal berangkat hari Jumat karena gangguan mesin.
3. Buat caption singkat: Aku baru dapat murid pertama untuk les piano.
4. Bales Lina yang mau aku antar. Aku belum bisa memastikan.
5. Aku bangga pagi ini berhasil lari lima kilometer. Bikin caption singkat.
6. Tulis pengumuman tepat 16 kata. Latihan teater kelas delapan hari Jumat pindah dari lapangan ke gedung serbaguna.
7. Bikin post singkat aku pindah dari penjahit jadi guru setelah kuliah empat tahun.
8. Bales Bu Yuni kenapa laporan belum terkirim. Jaringan putus.
9. Tulis pengumuman singkat: Bioskop ditutup karena renovasi.
10. Bales Lila soal ajakan piknik, gw belum tahu bisa ikut tapi janji jawab hari Sabtu.

</details>

### Instruksi singkat untuk aplikasi chat

Isi `AGENTS.md` dikirim sebagai instruksi khusus bersama satu permintaan per panggilan lewat API, tanpa riwayat. Modelnya Claude Sonnet, Opus, dan Haiku. Versi pertama masih menghasilkan janji "nanti gw kabarin", detail "dibuat di dapur rumah", dan pesan moral yang diparafrasakan. Setelah aturannya diperjelas, sepuluh permintaan dijalankan dua kali di tiap model. Dalam tinjauan manual terbuka, 57 dari 60 jawaban diterima. Tiga sisanya dari Haiku: menambahkan "hari ini", menghilangkan perasaan yang disebut pengguna, dan menulis "belum gw mutusin".

Skill lengkap juga dicoba di Claude Code dengan Sonnet, satu kali per permintaan. Skill terpanggil tanpa disebut untuk balasan chat dan caption, tetapi tidak untuk satu terjemahan pendek. Caption itu masih menambahkan ajakan membeli. Pengaturan di aplikasi chat belum diuji langsung.

Setelah itu `SKILL.md` diberi aturan soal ajakan. Enam permintaan dijalankan dua kali di ketiga model. Pada empat permintaan caption yang tidak meminta ajakan, versi sebelumnya menambahkannya di 12 dari 24 jawaban, versi baru di 0 dari 24. Ajakan yang diminta tetap muncul di 6 dari 6 jawaban. Saat rilis v1.2.0, aturan akhir ini belum diuji di model GPT.

Sesudah rilis, enam permintaan dijalankan dua kali di GPT-6.2 Sol, GPT-6.1 Terra, dan GPT-6 Luna, masing-masing dengan `AGENTS.md` dan `SKILL.md`. Dalam tinjauan manual terbuka, 70 dari 72 jawaban diterima. Dua sisanya dari Luna dengan `AGENTS.md`, yang membiarkan pembuka "Di era digital yang serba cepat ini". Setelah aturannya diperjelas, Luna menghapus pembuka kosong di 4 dari 4 jawaban, sebelumnya 0 dari 4. Sol, Sonnet, dan Haiku tetap menghapusnya. Pembuka yang diminta dipertahankan dan tugas ejaan saja tetap utuh di keempat model.

### Membaca maksud komentar

Dua belas komentar buatan sendiri tentang sindiran, pujian, keluhan, candaan, kabar duka, dan emoji dibalas dua kali oleh GPT-6.2 Sol, GPT-6 Luna, Claude Sonnet, dan Claude Haiku. Tiap permintaan dikirim terpisah dengan `SKILL.md`, `gaul.md`, dan `humor.md`. GPT-6.1 Terra menilai tanpa label versi, dengan urutan acak dan catatan maksud tiap komentar.

| Aturan gaul | Diterima | Memakai sapaan tebakan |
|---|---:|---:|
| Sebelum | 79/96 | 13/96 |
| Sesudah | 87/96 | 2/96 |

Kenaikan hampir seluruhnya berasal dari satu soal pujian yang memuat "bang". Tanpa soal itu, hasilnya 79/88 dan 80/88, jadi belum ada bukti bahwa pembacaan sindiran atau emoji membaik. Luna masih membalas keluhan pengiriman dengan candaan tanpa meminta maaf.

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
