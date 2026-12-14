# QC visual, audio dan kriteria penerimaan

## Bukti yang diwajibkan
Tonton klip mentah bila tersedia. Catat yang benar-benar terjadi sebelum membaca prompt; lalu cocokkan dengan kontrak shot. Tinjau awal, 25%, 50%, 75%, akhir serta interval rapat untuk kontak tangan, dialog, perpindahan, transisi. Catat timestamp dan frame, bukan kesan saja. Sampel frame tidak setara full playback atau verifikasi fonem. Jika media tidak dapat diperiksa, status BLOCKED; jangan PASS berdasarkan thumbnail. Untuk klip terpilih yang diperbaiki, lakukan QC ulang pada hasil baru.

## Rubrik 0-5
Beri skor action (25%), identity/anatomy (20%), props/contact (15%), camera/body scale (15%), continuity/light (10%), dialogue/lip sync (10%), technical (5%). Jika kategori audio tidak berlaku, normalisasi bobot yang berlaku dan catat N/A. Skor 5=memenuhi brief tanpa masalah terlihat, 3=penyimpangan kecil masih dapat diperbaiki, 0=tidak dapat digunakan. Target awal 4/5 rata-rata, tetapi cacat kritis mengalahkan angka; QA bukan penilaian kualitas universal. Untuk user yang menginginkan aksi aktif, klip diam yang gagal melakukan aksi utama tidak boleh PASS.

## Kamera dan tubuh: pisahkan tiga jenis gerak
1. Global rigid drift: translasi, rotasi, zoom yang menggeser semua anchor latar. Ukur dengan beberapa ROI tekstur statis (kusen, jam, meja), hindari orang/benda yang digerakkan. Jika tersedia OpenCV, fitur tracked + affine/similarity robust; laporkan p95 translasi relatif sisi pendek, rentang scale, rotasi dan jumlah inlier. Jika tracking tak andal laporkan inspeksi visual saja.
2. Local warp: benda atau tubuh berubah ukuran/bentuk sementara latar tetap. Bandingkan landmark wajah, bahu dan torso hanya saat pose/jarak setara; gerakan maju yang benar tidak dianggap zoom. Stabilisasi global tidak menyelesaikan morphing lokal.
3. Exposure/focus breathing: perubahan cahaya atau ketajaman yang tidak direncanakan. Bandingkan ROI statis dan wajah, jangan samakan dengan camera shake.
Untuk shot tripod, target awal internal (bukan janji provider): p95 translasi <=1% sisi pendek, perubahan scale global sekitar <=1%, rotasi <=0.3 derajat; review visual tetap menentukan dan sesuaikan target dengan brief. Gerak kamera disengaja dinilai terhadap rencana lintasan. Perbaikan crop tetap harus dicatat, bukan zoom dinamis untuk menyembunyikan tubuh membesar/mengecil.

## Cacat kritis (RETAKE/BLOCKED jika tidak dapat direpair)
- Identitas/usia berubah nyata, anatomi abnormal, jari menyatu atau tubuh melar.
- Properti penting muncul/hilang/menyatu, kontak tangan menembus benda, posisi berakhir tidak sesuai kelanjutan.
- Aksi utama tidak terlaksana, zoom/jitter berat pada shot fixed-camera, deformasi latar yang merusak cerita.
- Penutur salah, ucapan penting hilang/salah, lipsync pendengar, teks acak menutupi area penting.
- Klip rusak, kosong, kurang durasi tanpa keputusan editorial, atau tidak tersedia untuk dicek.

## Perbaikan dan keputusan
PASS: memenuhi kriteria, bukti timestamp tersedia, file dan metadata terverifikasi. REPAIR: grading ringan, crop tetap aman, stabilisasi global, trim yang tidak menghilangkan cerita, atau audio mix dapat diperbaiki tanpa mengubah tindakan. RETAKE: morphing, prop/identity failure, dialog/action salah; usulkan satu perubahan input dan biaya. BLOCKED: izin/akses/bukti/provider menghalangi. Jangan retake semua shot bila hanya satu gagal. Simpan seluruh attempt dan alasan. Background compositing hanya bila kontak/bayangan/tepi tubuh tetap masuk akal; jika subjek masih zoom, jangan klaim masalah selesai.

## Audio dan finishing
Periksa exact text, bahasa, penutur, durasi, volume, noise/clipping, mouth closure pada pendengar, dan lip-sync pada interval dialog. Bandingkan transkrip dengan naskah jika alat tersedia; jika tidak, laporkan bahwa hanya pemeriksaan terbatas dilakukan. Pastikan pesan suara yang diulang memakai master yang sama. Gunakan musik dan ambience yang diizinkan, ducking saat dialog, hindari audio native dan master berulang. Periksa subtitle dan title setelah resize, uji semua scene boundaries, awal-tengah-akhir, decode, resolusi, fps, frame count, durasi audio/video dan channel. Simpan hasil metrik di laporan. File tidak dapat dibuka atau link tidak terverifikasi bukan delivery selesai.
