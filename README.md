# Ngindo

Ngindo membantu kamu menulis dan menyunting teks bahasa Indonesia sesuai pembacanya. Kamu juga bisa menerjemahkan teks dari bahasa Inggris ke bahasa Indonesia dan sebaliknya.

```sh
npx skills add satyakwok/ngindo
```

Misalnya, kamu mau izin kerja besok karena ada urusan keluarga. Coba minta Ngindo bikin dua versi pesannya.

**Buat teman satu tim:**

> Besok gw izin ya, ada urusan keluarga.

**Buat HR:**

> Saya ingin mengajukan izin tidak masuk kerja besok karena ada urusan keluarga. Terima kasih.

[Bandingkan jawaban dengan dan tanpa Ngindo](examples/perbandingan.md) · [Lihat 13 mode](#pilih-mode)

## Cara pasang

Jalankan perintah di atas dari folder proyek, lalu pilih agent dan lokasi pemasangan. Untuk CLI `skills` versi 1.13.1, gunakan Node.js 22.20 atau lebih baru.

Kalau mau memasang versi tertentu, pilih [rilis di GitHub](https://github.com/satyakwok/ngindo/releases). Impor `ngindo.skill` jika agent mendukungnya, atau ekstrak `ngindo.zip` ke folder `skills` milik agent.

Untuk memeriksa daftar skill tanpa memasangnya:

```sh
npx skills add satyakwok/ngindo --list
```

<details>
<summary>Pasang tanpa Node.js</summary>

Cari lokasi folder `skills` di dokumentasi agent. Di Linux atau macOS, ganti `/path/absolut/ke/skills` dengan lokasi folder itu.

```sh
git clone https://github.com/satyakwok/ngindo.git
cd ngindo
sh pasang.sh /path/absolut/ke/skills
```

Skrip berhenti jika folder `ngindo` sudah ada. Untuk memasang secara manual di sistem apa pun, salin folder [skills/ngindo](skills/ngindo) ke dalam folder `skills` milik agent. Susunannya seperti ini:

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
| Omzet 12 juta, harga pokok barang terjual 9 juta. Berapa laba bersihnya? | Laba kotornya Rp3 juta. Untuk menghitung laba bersih, kita masih perlu tahu biaya lain dan pajaknya. |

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

Uji lokal dengan `skills@1.13.1` membandingkan setiap file yang terpasang dengan sumbernya, termasuk lisensi. Folder pengujian tidak ikut terpasang. Kami belum menguji pemanggilan otomatis di setiap agent atau menjalankan `pasang.sh`. [Rujukan daerah](skills/ngindo/rujukan/daerah/index.md) masih perlu ditinjau penutur setempat.

[Dataset pengujian](docs/benchmark.md) berisi 520 kasus: 240 kasus awal, 20 kasus lintas bidang, dan 260 kasus konteks percakapan. Kasus konteks sudah dijalankan sekali pada v1.0.0 dan sekali pada draf revisinya. Hasil keduanya hampir sama, dan kriterianya belum ditinjau penilai lain. Pada uji awal V2, kami mencoba 24 permintaan yang sama dengan dan tanpa Ngindo. Kedua versi lolos pemeriksaan otomatis. Total panjang jawaban turun dari 246 kata tanpa Ngindo menjadi 190 kata dengan V2. Kami belum menilai kualitas bahasa untuk seluruh kasus.

## Ikut berkontribusi

Ketemu kalimat yang terasa aneh? [Kirim contohnya](https://github.com/satyakwok/ngindo/issues/new/choose) beserta permintaan awal dan versi yang menurutmu lebih pas. Samarkan data pribadi dulu.

[Panduan kontribusi](CONTRIBUTING.md) · [Kode etik](CODE_OF_CONDUCT.md) · [Catatan perubahan](CHANGELOG.md)

## Lisensi

[MIT](LICENSE) © 2026 satyakwok dan para kontributor Ngindo.
