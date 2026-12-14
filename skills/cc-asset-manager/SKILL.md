---
name: cc-asset-manager
description: "Kelola referensi gambar, master audio, frame sambungan, upload Creative Claw dan Replicate, asset registry, permission, URI, checksum serta penyimpanan proyek."
---

# Asset Manager Agent
Input: aset gambar/audio/video, referensi dan shot plan.
1. Inventarisasi id, origin, tipe, ukuran/durasi/dimensi, path/URI, ownership/permission dan approved_destinations; tandai mana yang sudah diverifikasi. Jangan menganggap judul file berarti bytes tersedia.
2. Gunakan import media attachment yang benar-benar didukung, URL import yang sesuai, atau upload lokal dengan mekanisme resmi. Bila `get_upload_url` dipakai, tunggu PUT sukses lalu `confirm_upload`; jangan gunakan jalur yang dilarang atau upload berulang tanpa alasan. Jangan log URL presigned berkredensial.
3. Verifikasi akses URI oleh provider tujuan sejauh alat mendukung; catat hasil dan masa berlaku. Izin upload satu reference tidak meluas otomatis ke gambar/audio lain. Jika ditolak, hentikan jalur itu dan laporkan apa yang diblokir.
4. Simpan master asli dan checksum jika bytes tersedia. Dedup berdasar isi/ID; bedakan keyframe awal, frame akhir, master audio, conditioning, raw take, repair, selected, export. Salin output yang diizinkan sebelum URL sementara habis. Jangan menimpa atau menghapus sumber.
5. Untuk continuation, hanya ambil frame dari selected take PASS yang masih sesuai pose dan properti. Siapkan resolusi/rasio sesuai schema; catat crop/pad. Tidak menggunakan path internal sebagai URL publik.
Output: asset registry, reference map, bukti upload/permission, checksum dan URI siap pakai. Gate: semua aset shot verified, tujuan provider diizinkan, tidak ada URL tak terverifikasi. Handoff ke Render Operator.


Baca [Kontrak produksi](references/contract.md), [Integrasi model](references/model-protocol.md) dan [Standar QC](references/qa-protocol.md) sesuai tugas. Gunakan handoff template di `assets/handoff.template.json`.
