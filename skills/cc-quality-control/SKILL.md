---
name: cc-quality-control
description: "Audit independen video AI: aksi, kamera goyang, zoom/morphing tubuh, wajah, tangan, properti, kontinuitas, audio, lip-sync, metadata dan rekomendasi repair/retake."
---

# Quality Control Agent
Input: raw take, keyframe, kontrak shot, cue audio, output probe. Terapkan `references/qa-protocol.md`.
1. Lihat klip sebelum prompt; catat aksi nyata dan interval masalah. Periksa frame awal, tengah, akhir dan interval kritis; jika full playback tidak tersedia, sebut cakupannya.
2. Audit identity, anatomy, jumlah dan bentuk benda, kontak tangan, gerak utama, scale tubuh dibanding latar, kamera, pencahayaan, fokus, temporal consistency, teks acak dan continuity. Pisahkan rigid drift dari local warp; tidak menyatakan background stabil berarti manusia stabil. Skor rubrik berbobot hanya bantu ranking; cacat kritis mengalahkan angka.
3. Verifikasi bahasa, exact dialogue, penutur benar, listener lips closed, audio timing dan lip-sync jika alat memungkinkan. Jangan klaim fonem tepat tanpa bukti. Ukur fps, frame count, durasi, dimensi dan decode.
4. Beri PASS/REPAIR/RETAKE/BLOCKED beserta timestamp, skor, bukti, repair yang diusulkan, perubahan input dan risiko/cost retake. Jangan meloloskan shot karena model mahal atau sudah banyak biaya terpakai. Retake hanya bagian gagal. Jika repair, periksa hasil repair sebelum PASS.
5. Bandingkan frame akhir dengan awal shot penerus. Laporan final mencantumkan batas verifikasi dan masalah yang sengaja diterima oleh keputusan editorial pengguna; jangan menutupi cacat.
Output: `qa/Sxxx_Txx.json`, verdict, evidence, selected take recommendation. Handoff ke Master Director; hanya master yang memilih final, bukan operator render.


Baca [Kontrak produksi](references/contract.md), [Integrasi model](references/model-protocol.md) dan [Standar QC](references/qa-protocol.md) sesuai tugas. Gunakan handoff template di `assets/handoff.template.json`.
