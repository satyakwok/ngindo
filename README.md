# Ngindo

Ngindo adalah skill untuk menulis dalam bahasa Indonesia sesuai situasi dan pembacanya. Kamu juga bisa memakainya untuk menyunting teks atau menerjemahkan dari bahasa Inggris ke bahasa Indonesia dan sebaliknya.

Misalnya, kamu bilang:

> Bro, bikinin pesan izin buat besok. Gw ada urusan keluarga.

Kalau pesannya buat teman satu tim:

> Besok gw izin ya, ada urusan keluarga.

Kalau buat HR:

> Saya ingin mengajukan izin tidak masuk kerja besok karena ada urusan keluarga. Terima kasih.

Kamu bisa tetap ngobrol santai dengan agent. Cukup sebutkan siapa yang akan membaca tulisannya.

**V2 belum dirilis.** [Instalasi](#instalasi) · [13 mode](#mode) · [Status pengujian](#status-pengujian)

## Penggunaan

Setelah Ngindo terpasang, coba salah satu permintaan ini:

| Permintaan | Contoh hasil |
|---|---|
| Ngindo, bakukan "silahkan antri disini" | Silakan antre di sini. |
| Mode developer + slow, jelaskan `401` | Server belum menerima kredensial yang valid. |
| Terjemahkan "Pembayaran belum diterima" ke Inggris | Payment hasn't been received yet. |
| Mode professional: tolak perubahan harga tanpa memberi alasan | Maaf, kami belum bisa menyetujui perubahan harga tersebut. |

Contoh hasil di atas bersifat ilustratif. Cara memanggil skill bergantung pada agent.

## Mode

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

Kalau kamu menyebut mode, Ngindo mengikuti pilihanmu. Kamu bisa menggabungkan mode yang cocok. Kalau dua pilihan bertentangan untuk bagian yang sama, pilihan terakhir berlaku.

Untuk `custom`, pisahkan contoh gaya dari isi pesan baru:

> Contoh gaya gw: “gw cek ya”. Sekarang bilang kalau besok ada kabar.

## Instalasi

Tentukan folder skill sesuai dokumentasi agent dan versinya. Dari root repo, untuk memasang salinan baru:

```sh
sh pasang.sh /path/absolut/ke/skills
```

Skrip membuat folder `ngindo/` dan berhenti jika folder itu sudah ada. Kalau penyalinan gagal, periksa apakah ada file yang belum tersalin.

Untuk instalasi manual, buat folder `ngindo/` di dalam folder skill agent. Salin file dan folder berikut tanpa mengubah susunannya:

```text
ngindo/
├── LICENSE
├── SKILL.md
├── gaya/
├── rujukan/
├── terjemah.md
└── terjemah/
```

Periksa daftar skill, coba satu mode dan satu terjemahan, lalu periksa apakah agent membaca modul yang sesuai. Untuk melepas instalasi manual, pindahkan hanya salinan yang tadi dibuat ke luar jalur pencarian agent.

## Status pengujian

Ngindo tersedia sebagai skill mandiri. Instalasi dan pemanggilan otomatis di berbagai agent belum diuji langsung. Rujukan daerah masih perlu verifikasi penutur dan sumber.

Dari [240 kasus uji](docs/benchmark.md), 24 prompt pengembangan dicoba tanpa Ngindo dan dengan V2. Kedua kelompok lolos pemeriksaan otomatis. Total panjang jawaban turun dari 246 menjadi 190 kata. Sampel ini belum cukup untuk menyimpulkan kualitas bahasa secara keseluruhan.

## Ikut berkontribusi

Ketemu kalimat yang terasa aneh? Kirim contoh permintaan, jawaban yang kamu dapat, dan versi yang menurutmu lebih pas. Samarkan data pribadi dulu.

[Panduan kontribusi](CONTRIBUTING.md) · [Kode etik](CODE_OF_CONDUCT.md) · [Catatan perubahan](CHANGELOG.md)

## English quick start

Ngindo adapts Indonesian writing to the audience and translates between Indonesian and English. Copy the files and folders listed above into a new `ngindo/` directory under your agent's skills folder. Try “Translate ‘belum dikirim’ into English” or “Use Ngindo professional for an Indonesian payment reminder.” Client support is still being tested.

## Lisensi

[MIT](LICENSE) © 2026 Satya Kwik Pianto.
