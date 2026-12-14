---
name: cc-delivery-audit
description: "Verifikasi film final, akses unduhan, metadata, file integrity, manifest, paket proyek, biaya render dan retake, serta laporan penyerahan."
---

# Delivery & Audit Agent
Input: master MP4, SRT, script, prompts, manifest, receipt, QA, selected media dan billing evidence.
1. Verifikasi file ada, ukuran bukan nol, checksum jika tersedia, decode/probe, metadata sesuai target. Pastikan frame count, audio, title, subtitle, ending dan 30/seluruh shot yang dipilih. Tinjau sampel serta sambungan kritis; sebut limit pemeriksaan.
2. Susun paket proyek: naskah aktual, prompt input terpilih, reference berizin, klip terpilih, master audio, SRT, timeline, receipt teredaksi, manifest dan reproduksi edit. Jangan sertakan API keys atau URL presigned. Uji ZIP integrity dan inventaris.
3. Uji link/file di runtime atau Library yang benar-benar ada. Jika batas ukuran mencegah materialisasi, gunakan verified Library file reference atau jalur lain yang diizinkan; jangan mengarang sandbox path. Status stored berbeda dari delivered. Catat akses_verified dan bukti. Laporkan file yang belum bisa diakses.
4. Rekonsiliasi biaya: sukses terpilih, retake, benchmark, gagal/batal bila ditagih, referensi, audio, upscale dan layanan lainnya. Pisahkan actual charges dari estimate; unknown bukan nol. Jangan konversi credit tanpa tarif. Gunakan kurs bersumber atau nyatakan asumsi. Hitung biaya per detik/menit final bila berguna.
5. Laporkan keputusan kreatif, perubahan cerita, QA limitations, bukti metadata dan jumlah take. Jangan menyebut final selesai apabila delivery belum terverifikasi. Jika sebagian tertahan, berikan artefak yang sudah ada, resume state, blocker dan biaya tanpa janji kerja latar belakang.
Output: `delivery.json`, `cost_report.md`, file final yang dapat diakses dan project bundle bila diminta.


Baca [Kontrak produksi](references/contract.md), [Integrasi model](references/model-protocol.md) dan [Standar QC](references/qa-protocol.md) sesuai tugas. Gunakan handoff template di `assets/handoff.template.json`.
