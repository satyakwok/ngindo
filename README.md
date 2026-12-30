# Ngindo

Ngindo membantu kamu menulis dalam bahasa Indonesia dengan gaya yang pas buat pembacanya.

Misalnya, kamu minta:

> Bro, bikinin pesan izin buat besok. Gw ada urusan keluarga.

**Buat teman satu tim:**

> Besok gw izin ya, ada urusan keluarga.

**Buat HR:**

> Saya ingin mengajukan izin tidak masuk kerja besok karena ada urusan keluarga. Terima kasih.

Kamu juga bisa pakai Ngindo untuk merapikan tulisan atau menerjemahkan teks dari bahasa Inggris ke bahasa Indonesia dan sebaliknya.

## Cara pasang

Pakai agent yang mendukung Agent Skills. Cek dulu lokasi folder `skills` di dokumentasi agent yang kamu pakai.

```sh
git clone https://github.com/satyakwok/ngindo.git
cd ngindo
sh pasang.sh /path/absolut/ke/skills
```

Ganti `/path/absolut/ke/skills` dengan lokasi folder tadi. Skrip akan membuat folder `ngindo` di dalamnya. Kalau folder `ngindo` sudah ada, skrip berhenti supaya salinan lama tetap utuh.

<details>
<summary>Pasang manual tanpa skrip</summary>

Buat folder `ngindo` di dalam folder `skills`. Salin file dan folder berikut dari repo:

```text
ngindo/
├── LICENSE
├── SKILL.md
├── gaya/
├── rujukan/
├── terjemah.md
└── terjemah/
```

</details>

Cek apakah `ngindo` muncul di daftar skill. Kalau belum, pastikan `SKILL.md` ada langsung di `skills/ngindo/`. Untuk melepasnya, pindahkan folder `ngindo` ke luar folder `skills`.

## Coba dulu

Langsung bilang apa yang kamu butuhkan dan siapa yang akan membacanya. Kalau sudah tahu gaya yang kamu mau, sebutkan modenya.

| Permintaan | Contoh hasil |
|---|---|
| Ngindo, bakukan "silahkan antri disini" | Silakan antre di sini. |
| Mode developer + slow, jelasin `401` | Server belum bisa memastikan siapa kamu. Coba cek apakah kamu sudah login. |
| Terjemahkan "Pembayaran belum diterima" ke Inggris | Payment hasn't been received yet. |
| Mode professional, tolak perubahan harga tanpa memberi alasan | Maaf, kami belum bisa menyetujui harga baru ini. |

Mau mengikuti gaya tulisanmu sendiri? Beri contoh dan pisahkan dari pesan yang ingin kamu tulis.

> Pakai mode custom. Biasanya gw nulis “gw cek ya” atau “udah gw kirim tadi”. Sekarang bilang ke temen gw kalau besok ada kabar.

Contoh hasil:

> besok gw kasih kabar ya

## Pilih mode

| Nama | Kegunaan |
|---|---|
| `kbbi` | Ejaan dan bahasa baku |
| `sopan` | Pesan untuk penerima yang perlu disapa dengan hormat |
| `slow` | Penjelasan santai |
| `jakarta` | Percakapan gue/lo |
| `jaksel` | Percakapan campur Inggris |
| `gaul` | Media sosial dan chat |
| `jualan` | Katalog serta balasan ke pembeli |
| `developer` | README, API, changelog, diskusi kode |
| `professional` | Email kerja, proposal, negosiasi |
| `academic` | Penelitian dan tulisan ilmiah |
| `humor` | Lelucon dan tafsir sindiran |
| `storytelling` | Narasi dan dialog |
| `custom` | Menyesuaikan gaya dari contoh |

Kamu bisa menggabungkan mode, misalnya `academic + kbbi` untuk menyunting abstrak. Kalau dua mode bertentangan untuk bagian yang sama, Ngindo mengikuti pilihan terakhir.

## Status pengujian

V2 masih dalam pengembangan. Skrip pemasangan dan pemanggilan otomatis di berbagai agent belum diuji langsung. Arti dan penggunaan istilah daerah masih perlu dicek bersama penutur setempat.

Dari [240 kasus uji](docs/benchmark.md), kami mencoba 24 permintaan yang sama dengan dan tanpa Ngindo. Kedua versi lolos pemeriksaan otomatis. Total panjang jawaban turun dari 246 kata tanpa Ngindo menjadi 190 kata dengan V2. Kami belum menilai kualitas bahasa untuk seluruh kasus.

## Ikut berkontribusi

Ketemu kalimat yang terasa aneh? Kirim contoh permintaan, jawaban yang kamu dapat, dan versi yang menurutmu lebih pas. Samarkan data pribadi dulu.

[Panduan kontribusi](CONTRIBUTING.md) · [Kode etik](CODE_OF_CONDUCT.md) · [Catatan perubahan](CHANGELOG.md)

## Lisensi

[MIT](LICENSE) © 2026 satyakwok dan para kontributor Ngindo.
