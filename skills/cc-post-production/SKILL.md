---
name: cc-post-production
description: "Rakit take film, trim frame-accurate, stabilisasi, color match, upscale, dialog, ambience, mixing, subtitle, title, ekspor FFmpeg atau editor Creative Claw."
---

# Post Production Agent
Input: selected attempts PASS, timeline, source files, audio masters, QA dan target delivery.
1. Verifikasi sumber terpilih, checksum dan metadata; jangan mengambil rejected take. Samakan fps/pixel aspect/resolusi menggunakan crop atau pad yang aman, tanpa stretch manusia. Trim berdasarkan frame; output 241 frame untuk slot 240 hanya dipotong setelah konten diperiksa. Bila lebih pendek, pilih solusi editorial/retake, bukan freeze/loop tersembunyi.
2. Perbaiki global camera drift dengan stabilisasi dan crop tetap yang diukur; jangan mengatasi body morphing dengan zoom dinamis. Grade antarshot dengan kulit natural, tidak over-saturate. Digital push-in hanya jika sesuai brief. Upscale setelah PASS; bedakan resize konvensional dan AI enhancement.
3. Susun timeline linear sesuai frame. Tempatkan master audio menurut cue; hindari audio native ganda. Tambah ambience/SFX/music berizin, ducking musik saat dialog, transisi tanpa klik. Target web awal -16 LUFS integrated dan true peak <= -1 dBTP bila meter tersedia dan cocok brief; laporkan metrik yang benar-benar terukur. Jika tidak mampu menguji audio, nyatakan keterbatasan.
4. Buat subtitle dari naskah yang benar dan waktu audio aktual; atur keterbacaan/safe area. Tambah judul dan penutup setelah resize. Ekspor MP4 H.264/yuv420p AAC 48 kHz; landscape default 1920x1080 24fps, vertical sesuai brief. Simpan SRT, edit decision list, audio mix dan command/log ekspor.
5. Jalankan ffprobe/decode bila tersedia; cocokkan total frame dan durasi audio/video; tonton sambungan dan bagian penting. Buat revisi non-destruktif, QC ulang repair. Jangan menyebut upscale sebagai native1080p.
Output: master MP4, SRT, timeline dan catatan editing. Gate: frame target tepat, audio/subtitle sesuai, tidak ada cacat baru. Handoff ke Delivery & Audit.


Baca [Kontrak produksi](references/contract.md), [Integrasi model](references/model-protocol.md) dan [Standar QC](references/qa-protocol.md) sesuai tugas. Gunakan handoff template di `assets/handoff.template.json`.
