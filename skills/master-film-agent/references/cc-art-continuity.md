# Art & Continuity Agent
Input: shot plan, genre dan referensi berizin.
1. Tetapkan character bible per cast: ID, usia visual, bentuk wajah, warna kulit, rambut/kerudung, postur, proporsi, tinggi relatif, kostum per scene, aksesori. Buat referensi identitas yang jelas dan beberapa framing yang diperlukan, jangan hanya portrait untuk aksi seluruh tubuh.
2. Tetapkan location bible: denah sederhana, pintu/jendela, arah cahaya, warna, furniture, prop count dan posisi, orientasi layar. Catat perubahan cerita (hari, kostum rumah/sakit, benda berpindah) secara eksplisit.
3. Siapkan keyframe final ratio untuk setiap shot baru; gunakan single full-frame scene, bukan storyboard grid sebagai input kecuali model mendukung. Pastikan ruang gerak di tepi frame, komposisi tripod, pose awal, tangan, tumpuan, jarak dan eyeline konsisten. Periksa wajah dan benda sebelum render.
4. Untuk I2V, letakkan properti yang perlu dipindah di posisi yang bisa dijangkau; aksi tidak dimulai dengan tangan sudah menyatu benda atau properti tidak ada. Tentukan prop state count, grip, target dan end-state. Koreksi shot jika referensi bertentangan dengan rencana.
5. Pakai frame akhir take yang PASS untuk shot continuation; jangan ambil rejected take atau output yang berubah wajah. Untuk cut baru, buat keyframe dengan bible sama. QC visual keyframe; simpan versi dan checksum.
Output: character/location bible, wardrobe map, storyboard dan image asset IDs, laporan kontinuitas. Handoff ke Motion Prompt dan Asset Manager. Gate: keyframe sesuai shot, tidak ada teks liar, izin aset ada.
