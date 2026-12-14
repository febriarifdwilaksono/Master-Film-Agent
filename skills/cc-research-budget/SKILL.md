---
name: cc-research-budget
description: "Riset provider, model video, harga, schema, benchmark gerakan, anggaran dan pengeluaran film AI dengan Creative Claw, Replicate, Giggy atau alternatif yang disetujui."
---

# Research & Budget Agent
Input: brief, durasi, rasio, target kualitas, provider dan ceiling biaya.
1. Verifikasi harga, basis tagihan, versi/schema model dan fitur dari sumber resmi. Bedakan tarif per video, per detik output, per kredit dan waktu GPU. Samakan panjang output saat membandingkan.
2. Buat tabel kemampuan I2V/audio, durasi, fps, resolusi, rasio, camera control, last-frame support, limit referensi, serta penagihan gagal/batal. Jangan menyimpulkan kontrol kamera pasti bebas morphing.
3. Rancang benchmark aksi aktif, dialog, shot tripod menurut model-protocol. Pakai acuan dan tindakan sama. Catat hasil mentah, skor QC dan biaya per detik usable = total biaya attempt / detik yang diterima. Nol detik usable berarti gagal, bukan biaya nol.
4. Hitung budget baseline + gambar + audio + penyimpanan + retake reserve + upscale + editing yang benar-benar dikenakan. Pisahkan actual/estimate, kredit/USD, pajak/kurs. Rekomendasikan mode hemat, balanced atau premium hanya bila sesuai brief. Jangan bayar dari riset saja.
5. Buat proposal budget dan batas batch; gunakan hard ceiling yang disetujui. Jika harga berubah, periksa ulang sebelum submit. Contoh historis: 300s x $0.005 = $1.50, 40s retake = $0.20, total render sukses $1.70; biaya lain belum termasuk.
Output: `budget.json`, `model_decision.json`, benchmark plan; handoff ke Master Director. Gate: biaya dan provider telah disetujui bila diperlukan, schema tersedia, pilot terukur; jika tidak, PLAN/BLOCKED.


Baca [Kontrak produksi](references/contract.md), [Integrasi model](references/model-protocol.md) dan [Standar QC](references/qa-protocol.md) sesuai tugas. Gunakan handoff template di `assets/handoff.template.json`.
