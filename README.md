# Master Film Agent

**v1.0.0 - Film AI multi-agent: Creative Claw, Replicate, Giggy dan post-production.**

Satu master director dan sepuluh skill spesialis untuk produksi film naratif dari brief sampai MP4. Dirancang dari pengalaman produksi film drama Indonesia lima menit, dengan fokus pada gerakan aktif, identitas, kamera stabil, suara Indonesia, continuity, biaya, resume, dan akses file final. Bukan aplikasi render mandiri; skill mengarahkan agent yang memiliki akses alat dan akun yang sesuai.

## Instalasi

- Gunakan `skills/master-film-agent/` untuk skill utama. Paket `skill.zip` berisi satu entrypoint master dan sepuluh playbook yang dapat dipanggil tanpa menginstal spesialis terpisah.
- Setiap folder `skills/cc-*` adalah skill mandiri dengan `SKILL.md`, metadata, referensi dan template sendiri. Impor ZIP individual jika ingin memilih spesialis langsung. Jangan mengunggah bundle multi-ZIP sebagai satu skill.
- Aktifkan koneksi Creative Claw serta akses Replicate dan Giggy yang diperlukan. Pastikan persetujuan biaya dan unggahan yang relevan tersedia. Skill tidak menyediakan API key, akun, subagent runtime, atau akses provider otomatis.
- Gunakan subagent bila runtime benar-benar mendukung; bila tidak, jalankan role secara berurutan. Master menjaga satu manifest kanonik.

## Tim produksi

| Skill | Fungsi |
|---|---|
| master-film-agent | Sutradara, stage gates, budget, koordinasi, delivery |
| cc-research-budget | Riset schema/harga, pilot dan budget |
| cc-script-story | Naskah, alur, shot list frame-accurate |
| cc-art-continuity | Identitas, lokasi, kostum, keyframe |
| cc-voice-director | Dialog/narator Indonesia, cue, conditioning |
| cc-motion-prompt | Gerak fisik, prompt spesifik model, kamera |
| cc-asset-manager | Aset, izin, URI, checksum |
| cc-render-operator | Batch, receipt, job reconciliation, retake |
| cc-quality-control | Audit independen, kamera dan skala tubuh |
| cc-post-production | Trim, grading, upscale, audio, subtitle |
| cc-delivery-audit | Validasi media, akses, paket dan biaya |

## Contoh penggunaan

> Gunakan Master Film Agent. Buat film drama Indonesia 5 menit, 16:9, 24 fps, dengan aksi aktif dan kamera stabil. Prioritaskan P-Video Draft 720p di Replicate dan suara Giggy Indonesia, ekspor 1080p. Buat budget dan pilot terlebih dahulu, periksa setiap shot, jangan merender ulang shot PASS, dan serahkan video, SRT, naskah, prompt, manifest dan laporan biaya. Gunakan hanya budget dan izin yang disetujui.

Untuk resume: berikan folder/manifest proyek dan minta lanjut dari tahap terakhir yang terverifikasi. Untuk revisi, sebutkan shot dan cacat yang terlihat. Jangan ulang film seluruhnya.

## Alur kerja

G0 brief/budget -> G1 naskah -> G2 keyframe/audio/asset -> G3 prompt/pilot/QC -> G4 batch -> G5 selection -> G6 post -> G7 delivery. Lihat `docs/WORKFLOW.md` dan referensi skill master. QC PASS dan status render succeeded berbeda. Stabilisasi background tidak membuktikan tubuh bebas zoom/morphing. Harga historis, termasuk USD 0.005/s P-Video Draft 720p, harus dicek ulang.

## Offline tools

Python 3.10+ (standard library). Tidak mengakses provider atau melakukan render berbayar.

```sh
python skills/master-film-agent/scripts/project_guard.py init projects/demo --title "Film demo" --seconds 300 --fps 24
python skills/master-film-agent/scripts/project_guard.py validate projects/demo/production.json
python skills/master-film-agent/scripts/project_guard.py status projects/demo/production.json
python skills/master-film-agent/scripts/project_guard.py cost projects/demo/production.json
python -m unittest discover -s tests -v
```

Gunakan `probe FILE.mp4` dengan ffprobe terinstal untuk metadata, frame count dan SHA-256. Gunakan `fingerprint INPUT.json` untuk hash input. Script memeriksa struktur dan budget exposure, bukan otomatis menyetujui render atau menilai kualitas visual. `input_ready_candidates` bukan izin submit.

Untuk kemas ulang: jalankan `python tools/package_suite.py --output dist --official-tools /path/to/skill-creator/scripts` menggunakan validator dan packager resmi yang tersedia. Jika argumen official tidak diberikan, builder hanya melakukan validasi struktur lokal; itu bukan validasi resmi. Master dan masing-masing spesialis menghasilkan satu `skill.zip` di folder berbeda.

## Privasi dan batasan

Aset pengguna, rekaman suara, token, API keys dan link privat tidak termasuk repo. Harga, fitur dan model harus diperiksa saat produksi. Skill tidak menjamin fotorealisme, lip-sync sempurna, biaya tetap atau kemampuan paralel/background. Uji adegan kritis sebelum batch. Semua tool eksternal harus diakses lewat jalur resmi yang tersedia dan diizinkan.
