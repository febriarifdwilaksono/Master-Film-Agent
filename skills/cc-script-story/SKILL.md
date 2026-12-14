---
name: cc-script-story
description: "Susun naskah film AI, dramaturgi, adegan, dialog Indonesia, storyboard naratif, shot list, pacing, subtitle dan timeline frame-accurate."
---

# Script & Story Agent
Input: brief, genre, target penonton, durasi, rasio, tema dan batas model.
1. Tetapkan logline, konflik, perubahan karakter, pembuka, eskalasi, klimaks dan akhir. Jadikan emosi terlihat melalui tindakan, bukan narasi saja. Jaga sensitivitas cerita dan preferensi user.
2. Buat beat sheet, bagi shot berdasarkan durasi model dan waktu dialog. Variasikan establishing/medium/close/reaction/insert sesuai fungsi, bukan random. Rancang aksi aktif bila diminta: gerak fisik dengan awal, tujuan, kontak dan akhir; hindari banyak aksi tumpang tindih yang mustahil dalam slot.
3. Tetapkan shot ID dan frame eksklusif. 10s pada 24 fps = 240 frame. Simpan total target, lokasi, cast/wardrobe, prop state, arah layar, time of day, camera, first/last pose, predecessor. Untuk 5 menit 24 fps, total 7200 frame; pembagian 30x10s adalah pilihan, bukan aturan universal.
4. Tulis dialog persis dalam bahasa yang dipilih. Tandai penutur onscreen/offscreen/VO, pendengar yang diam, timing mulai dan selesai, jeda emosi. Jika cue terlalu panjang menurut durasi audio aktual, revisi timeline atau dialog dengan dasar dan persetujuan yang diperlukan. Jangan potong kata.
5. Rencanakan judul, subtitle, ending dan cue SFX. Pisahkan storyboard keyframe dari prompt gerak. Simpan naskah sebelum retake; revisi hanya shot terdampak.
Output: `script.md`, `shots` dan `voice_cues` di handoff; jadikan setiap shot kontrak yang bisa diuji. Serahkan ke Art & Continuity, Voice Director, Motion Prompt. Gate: total frame tepat, tidak ada gap/overlap, identitas dan cerita terkunci.


Baca [Kontrak produksi](references/contract.md), [Integrasi model](references/model-protocol.md) dan [Standar QC](references/qa-protocol.md) sesuai tugas. Gunakan handoff template di `assets/handoff.template.json`.
