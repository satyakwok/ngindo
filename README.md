# Ngindo

Ngindo membantu kamu menulis dan menyunting teks bahasa Indonesia sesuai pembacanya. Kamu juga bisa menerjemahkan teks dari bahasa Inggris ke bahasa Indonesia dan sebaliknya.

**Pakai chatbot biasa?** [Tempel panduan ringkas](chat/ngindo-ringkas.txt) atau [unggah TXT lengkap](chat/ngindo.txt). [Lihat caranya](#pakai-di-chatbot).

**Pakai agent yang mendukung skill?** Jalankan dari folder proyek:

```sh
npx skills add satyakwok/ngindo
```

Misalnya, kamu mau izin kerja besok karena ada urusan keluarga. Coba minta Ngindo bikin dua versi pesannya.

**Buat teman satu tim:**

> Besok gw izin ya, ada urusan keluarga.

**Buat HR:**

> Saya ingin mengajukan izin tidak masuk kerja besok karena ada urusan keluarga. Terima kasih.

[Bandingkan jawaban dengan dan tanpa Ngindo](examples/perbandingan.md) · [Lihat 13 mode](#pilih-mode)

## Anti-slop: buang kalimat yang terasa tempelan

Ngindo v1.1.0 sudah bisa membantu menyunting tulisan yang terasa seperti buatan AI. Misalnya, coba minta: “Rapikan caption ini. Pertahankan gaya bahasaku.”

**Sebelum:**

> Kakek masih pakai radio yang sama sejak 1987. Suaranya udah kresek-kresek. Mungkin itulah cara waktu mengajarkan kita tentang kesetiaan.

**Sesudah:**

> Kakek masih pakai radio yang sama sejak 1987. Suaranya udah kresek-kresek.

Di contoh ini, Ngindo membuang pesan moral di akhir. Detail suara radio dan kata “udah” tetap ada. Kalau penutupnya memang penting buat kamu, bilang saja bagian mana yang mau dipertahankan.

Contoh ini dari [uji penyuntingan](docs/benchmark.md#uji-slop) pada satu model AI. Hasilnya bisa berbeda di model lain.

## Pakai di chatbot

### Atur sekali agar berlaku di chat baru

Pilih cara yang tersedia di akunmu. Mengunjungi repo atau membuka aplikasi tidak otomatis memasang Ngindo. Ulangi pengaturan untuk setiap aplikasi dan akun.

**Kalau bisa mengunggah skill**, ambil `ngindo.zip` jika tersedia di [rilis yang kamu pilih](https://github.com/satyakwok/ngindo/releases). Kamu juga bisa membuat ZIP dari folder `skills/ngindo` di salinan lokal repo. Pastikan di dalam ZIP ada `ngindo/SKILL.md` beserta seluruh isi folder `ngindo`.

- [Claude](https://support.claude.com/en/articles/12512180-use-skills-in-claude): unggah ZIP lewat **Plugins** atau **Customize > Skills**, lalu pastikan Ngindo aktif. Fitur ini memerlukan eksekusi kode.
- [ChatGPT](https://help.openai.com/en/articles/20001066-skills-in-chatgpt): jika tersedia, pilih **Skills > Add > Upload from your computer**. Setelah pemeriksaan selesai, pastikan Ngindo terpasang.

Aplikasi bisa memilih skill saat tugasnya sesuai. Pilihan ini bergantung pada aplikasi, izin akun, dan pengaturan organisasi. Kalau paket sudah terpasang, cek versinya sebelum mengunggah ulang.

**Kalau ada kolom instruksi untuk semua chat**, salin isi [AGENTS.md](AGENTS.md) ke kolom itu, gabungkan dengan instruksi lama, lalu simpan. Isinya bisa dipakai sendiri atau mengarahkan aplikasi ke skill yang sudah terpasang. Menempelkan teks saja hanya memberi aturan dasar.

| Aplikasi | Tempat menyimpan instruksi |
|---|---|
| [ChatGPT](https://help.openai.com/en/articles/8096356-chatgpt-custom-instructions) | Settings > Personalization > Custom instructions |
| [Gemini](https://support.google.com/gemini/answer/16598625) | Settings > Personal Intelligence atau Personal context > Instructions for Gemini. Tidak berlaku di Gems dan Live. |
| [Microsoft 365 Copilot](https://support.microsoft.com/en-US/Microsoft-365-Copilot/customize-how-microsoft-365-copilot-responds-to-you) | Settings > Personalization > Custom instructions |
| [Perplexity](https://www.perplexity.ai/help-center/en/articles/10352993-account-settings) | Settings > Personalization > Custom instructions |
| Aplikasi lain | Cari instruksi khusus yang berlaku untuk seluruh akun. Kalau hanya tersedia di proyek, buka chat baru di proyek itu. |

Untuk mencoba, buka chat baru tanpa lampiran dan tulis: “Bales Rani yang ngajak gw ikut bazar. Gw belum mutusin.” Contoh hasil: “Ran, gw belum mutusin ikut atau nggak.” Cek apakah jawabannya menjaga gaya dan tidak menambahkan janji. Untuk memastikan skill benar-benar dipanggil, cek indikator penggunaan skill jika tersedia.

### Pakai untuk satu percakapan

1. Buka chat baru. Kalau aplikasi menerima lampiran teks, unggah [ngindo.txt](chat/ngindo.txt) yang memuat 13 mode dan rujukannya. Kalau tidak, salin [ngindo-ringkas.txt](chat/ngindo-ringkas.txt) ke chat. Versi ringkas hanya memuat aturan inti. Saat menempel, cukup salin sampai sebelum `===== LICENSE =====`.
2. Kirim permintaan bersama panduannya. Misalnya: “Pakai Ngindo. Balas teman yang minta tukar jadwal. Aku belum memutuskan.”
3. Kalau lampiran tidak terbaca, tempel versi ringkas. Untuk aplikasi dengan kolom instruksi khusus, kamu juga bisa menempelkan panduan di sana.

Panduan berlaku selama masih tersedia dalam konteks percakapan. Chat baru bisa memerlukan panduan lagi. Kemampuan membaca file, batas panjang, dan kepatuhan pada instruksi bergantung pada aplikasi dan model.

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

## Satu panduan untuk beberapa agent

Setelah memasang Ngindo, salin [AGENTS.md](AGENTS.md) ke folder utama proyekmu. Kalau file itu sudah ada, tambahkan bagian **Bahasa Indonesia** saja. Pemasangan skill tidak menyalin instruksi proyek ini secara otomatis.

- [Codex](https://developers.openai.com/codex/guides/agents-md/) dan [OpenCode](https://opencode.ai/docs/rules/) membaca `AGENTS.md` sebagai instruksi proyek.
- [Claude Code](https://code.claude.com/docs/en/memory#agents-md) secara bawaan membaca `AGENTS.md` jika tidak ada `CLAUDE.md` atau `CLAUDE.local.md` di folder kerja atau folder induknya. Kalau proyek sudah memakai `CLAUDE.md` di folder utama, tambahkan `@AGENTS.md` di dalamnya untuk memuat panduan yang sama.
- [Gemini CLI](https://geminicli.com/docs/cli/gemini-md/) memakai `GEMINI.md` secara bawaan. Agar membaca `AGENTS.md` juga, gabungkan pengaturan berikut ke `.gemini/settings.json`. Pertahankan nama file lain yang sudah ada di daftar.

```json
{
  "context": {
    "fileName": ["AGENTS.md", "GEMINI.md"]
  }
}
```

Kalau agent lain tidak membaca `AGENTS.md`, arahkan pengaturan instruksi proyeknya ke file tersebut jika didukung.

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

Uji lokal dengan `skills@1.13.1` memilih Codex, Claude Code, Cursor, Gemini CLI, dan OpenCode. Tes membandingkan setiap file di dua lokasi instalasi bersama dengan sumbernya, termasuk lisensi. Tes terpisah memeriksa `pasang.sh` dan kedua TXT. Pemanggilan otomatis dan hasil tulisan di setiap agent belum diuji. [Rujukan daerah](skills/ngindo/rujukan/daerah/index.md) masih perlu ditinjau penutur setempat.

[Dataset pengujian](docs/benchmark.md) berisi 560 kasus: 240 kasus awal, 20 kasus lintas bidang, dan 300 kasus konteks percakapan. Sebanyak 260 kasus konteks sudah dijalankan sekali pada v1.0.0 dan sekali pada draf revisinya. Hasil keduanya hampir sama, dan kriterianya belum ditinjau penilai lain. Pada uji awal V2, kami mencoba 24 permintaan yang sama dengan dan tanpa Ngindo. Kedua versi lolos pemeriksaan otomatis. Total panjang jawaban turun dari 246 kata tanpa Ngindo menjadi 190 kata dengan V2. Kami belum menilai kualitas bahasa untuk seluruh kasus.

## Ikut berkontribusi

Ketemu kalimat yang terasa aneh? [Kirim contohnya](https://github.com/satyakwok/ngindo/issues/new/choose) beserta permintaan awal dan versi yang menurutmu lebih pas. Samarkan data pribadi dulu.

[Panduan kontribusi](CONTRIBUTING.md) · [Kode etik](CODE_OF_CONDUCT.md) · [Catatan perubahan](CHANGELOG.md)

## Lisensi

[MIT](LICENSE) © 2026 satyakwok dan para kontributor Ngindo.
