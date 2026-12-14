# Production map

| Gate | Input | Role | Handoff |
|---|---|---|---|
| G0 | Brief dan ceiling | Research & Budget | Harga, schema, budget, benchmark |
| G1 | Premis + batas model | Script & Story | Naskah dan timeline eksklusif |
| G2a | Shot dan bible | Art & Continuity | Keyframe sesuai action |
| G2b | Script/cue | Voice Director | Master dan durasi audio |
| G2c | Keyframe + audio | Asset Manager | Registry dan permission |
| G3 | Aset + schema | Motion Prompt, Render, QC | Pilot aktif/dialog/tripod |
| G4 | Pilot PASS | Render Operator, QC | Raw takes, receipts, evidence |
| G5 | QA semua take | Master | Pilihan take, continuity |
| G6 | Selected takes | Post Production | Master MP4, SRT, edit log |
| G7 | MP4 dan project data | Delivery & Audit | File terverifikasi, biaya |

G2a dan G2b dapat paralel. G2c menunggu aset relevan. Shot independen dapat berjalan paralel dalam concurrency dan anggaran. Shot dependent wajib menunggu PASS predecessor. Master satu-satunya penulis manifest.

## Decision examples

- Camera global drift: audit anchor latar, repair stabilisasi yang terukur, cek crop dan QC ulang.
- Ibu tampak membesar/mengecil meski latar tetap: local body morphing; stabilisasi latar tidak cukup. Perbaiki keyframe/prompt, lakukan retake selektif sesuai budget.
- Dialog muncul sebagai tulisan: hapus quoted dialogue dari prompt visual bila memicu teks; gunakan input audio yang tepat bila tersedia, subtitle saat edit.
- Piring menyatu: perbaiki prop state dan titik kontak; jangan menyembunyikan deformasi dengan upscale.
- Job submit response hilang: submission_unknown, cek provider dan receipt sebelum mengulang.
- Unduhan terlalu besar: verifikasi file tersimpan dan referensi Library yang dapat dibuka; jangan mengarang link runtime. Laporkan stored, not delivered jika akses belum terverifikasi.

## Handoff

Gunakan template JSON yang menyertai setiap skill. Masukkan artifact IDs, hasil probe, waktu bukti, estimasi/actual charge yang tersedia, dan next action. Master menerima patch sesuai revision manifest dan menyelesaikan konflik. Jangan menimpa hasil lama atau menyatukan dua attempt sebagai satu job.
