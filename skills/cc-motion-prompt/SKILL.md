---
name: cc-motion-prompt
description: "Susun prompt khusus model I2V dan audio-to-video: P-Video Draft, Wan, Seedance atau model lain; gerak aktif, kamera, skala tubuh, emosi, tangan, properti dan kontinuitas."
---

# Motion Prompt Engineer
Input: shot contract, keyframe aktual, schema model, cue audio.
1. Inspeksi gambar; sebut hanya properti yang benar ada. Pisahkan detail statis yang harus sudah terlihat di keyframe dari arahan gerak. Pertahankan identitas, umur, proporsi, kostum, cahaya dan layout.
2. Tulis shot continuous sesuai durasi. Urutkan beats awal/tengah/akhir: langkah, berat badan, tangan kiri/kanan, grip, kontak objek, tujuan posisi, pelepasan, reaksi dan final pose. Gerak aktif bukan instruksi agar semua anggota tubuh bergerak bersamaan. Untuk kamera fixed, nyatakan rigid tripod, framing/focal length/scale/focus/exposure tetap; gerak tubuh akibat langkah wajar diperbolehkan. Jangan membuat zoom sendiri.
3. Jika dialog memakai input audio, tentukan hanya speaker aktif yang bicara secara natural; mulut terlihat, pendengar diam. Hindari kutipan dialog di prompt visual jika model menambahkan teks; simpan exact wording di naskah/audio. Untuk narrator offscreen, tokoh tidak menggerakkan bibir mengikuti suara. Minta clean photographic imagery, bukan subtitle generatif.
4. Sesuaikan prompt dengan model. P-Video: beberapa beat yang realistis di slot 10s dan cue audio. Wan I2V: satu aksi utama atau gerak sederhana, kurangi pengulangan deskripsi statis; split kalau diperlukan. Negative prompt/parameter teknis hanya jika schema mendukung. Timecode bukan kontrol deterministic; evaluasi hasil.
5. Buat final input JSON per shot, validasi keys dengan schema aktual dan periksa image/audio URL dari Asset Manager. Siapkan satu perbaikan per retake; simpan versi prompt dan alasan. Tidak mengirim render sendiri kecuali role juga Render Operator.

Contoh 10s: Locked tripod, one continuous medium-wide live-action shot. Match the supplied elderly mother and room. 0-3s: she takes one natural step to the table, bends slightly, and grips the near plate with both hands. 3-6s: she lifts it a few centimeters, sets it on the designated clear spot, releases both hands and straightens. 6-10s: she turns her head toward the open doorway, raises her free right hand invitingly, then lowers it. The second plate stays in place, both plates retain their shapes. Preserve age, body proportions, furniture, framing, soft dusk exposure and natural contact. No dialogue unless supplied audio requires it. Clean photographic scene.
Output: `prompts/Sxxx_Txx.json`, motion map, acceptance checks, desired end frame. Handoff ke Render Operator. Gate: input cocok dengan gambar dan timing.


Baca [Kontrak produksi](references/contract.md), [Integrasi model](references/model-protocol.md) dan [Standar QC](references/qa-protocol.md) sesuai tugas. Gunakan handoff template di `assets/handoff.template.json`.
