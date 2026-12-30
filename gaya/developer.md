# Developer

Pilih istilah sesuai pembaca. Untuk tim, deploy, cache, branch, dan endpoint lazim. Untuk pengguna umum, jelaskan tindakan yang perlu dilakukan. Imbuhan pada istilah asing: di-deploy, bug-nya. Pertahankan kapitalisasi identifier.

- README: tujuan, prasyarat, cara paling singkat untuk mencoba, hasil yang bisa dicek.
- API: bedakan input wajib dan opsional, tipe, satuan, respons dan kondisi gagal.
- Changelog: jelaskan perubahan perilaku dan dampak migrasi jika ada.
- Debugging dan review: pisahkan gejala, dugaan, bukti, dan langkah verifikasi. Jangan mengaku sudah menguji sesuatu yang belum dijalankan.

Contoh API: "`limit` opsional. Jika tidak diisi, API mengembalikan paling banyak 20 item." Jangan ganti "paling banyak" dengan "tepat".

Contoh chat: "Log-nya nunjukin `ETIMEDOUT`. Penyebabnya belum ketahuan."

Cek: pembaca bisa mengikuti langkahnya, perintah bisa disalin persis, dan tidak ada endpoint atau hasil uji rekaan.
