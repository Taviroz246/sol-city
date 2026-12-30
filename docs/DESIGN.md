# Suryanaut: aturan yang berlaku (0.40)

- **Bangunan base (Boss, 29 Des 2026):** digambar oleh `tools/draw_base.py`. Peti di Storage mengikuti isi gudang, tungku Smelter menyala hanya saat bekerja, pintu garasi tertutup kalau rover parkir di dekatnya.
- **Efek nambang (Boss, 29 Des 2026):** tiap ore punya efek sendiri; Frost Iron sengaja sederhana. Hanya tampilan.
- **Mulut gua (Boss, 29 Des 2026): seram.** Lampu tua mati; berkedip sekitar 2 detik saat es pecah, lalu mati lagi. Menyala terus hanya setelah semua 10 catatan ditemukan.
- **Star Ice (Boss, 29 Des 2026):** tidak dipakai di Pluto, hanya petunjuk halus. "Sell all" melewatinya, tetapi bisa dijual sendiri.
- **Jurnal (Boss, 29 Des 2026):** tidak wajib, tanpa hitungan, bukan tujuan. Hadiah rahasia (foto kru dan lampu di helm) tidak memberi keuntungan.
- **4 planet, lalu Sol City (Boss, 29 Des 2026).** Foto kru berisi lima orang, satu wajah terbuka di tiap planet.

- **Pesawat dan drone (Boss, 28 Des 2026):** pesawat "Capsule" dan drone "Little Robot". Bor dan kargo drone berubah tiap upgrade. Jendela tangki kiri = mesin Aurora, kanan = bahan bakar. Digambar oleh `tools/draw_ship.py`.

- **Nama (Boss, 28 Des 2026):** gamenya Suryanaut. Sol City tetap nama kota yang hilang di cerita. Logo B: satu baris, matahari terbit dari U, roket di A kedua; digambar oleh `tools/draw_logo.py`.

**Satu kalimat:** lo penambang yang mulai dari ujung Tata Surya yang gelap dan beku, bergerak planet demi planet mendekati Matahari, nyari kota yang hilang.

Dokumen konsep lengkap dan riwayat keputusannya ada di Project Claude (`claude/sol-city-concept.md`). Kalau beda, yang terbaru di sana yang benar.

## LOCKED (disetujui Boss, jangan diubah tanpa diminta)
- Sudut kamera, rasa jalan, dan rasa nambang.
- Tebal kabut di atas bukit.
- Gua tanpa pole O2 dan tanpa panah pulang (panah muncul hanya saat O2 di bawah garis), supaya map dihafal.
- Hanya jalan pulang yang punya penunjuk arah (lencana kapal kuning dengan jarak). Misi dan bagian drone tidak diberi penunjuk (LOCKED, Boss 30 Des 2026): teks misi menyebut arah atau ciri tempat, bagian drone ditandai bunyi helm yang makin cepat dan keras.
- 5 ciri besar per lantai gua, tersebar rata: yang terdekat sekitar 5 detik jalan.
- Tanah base tidak diratakan; pemain menyesuaikan bangunan dengan map.
- Tidak semua batu jadi bukit.
- O2 habis = semua ore di tas hilang. Alat, uang, peta, dan isi gudang aman.
- Maksimal 3 pole O2.
- Makin mahal ore, makin lama ditambang.

## Alur Pluto
Frost Iron → jual → Tas 2 → Tholin Amber → Bor 2 → 3 bagian drone → pole O2 → Methane dan Meteor → Pemanas → cairin es gua → Smelter → Night Quartz → **rover** (10 Batang Quartz) → antena di bukit utara → gerbang → **mesin** (6 Batang Aurora) → 2 kunci palka → Bor 4 ($450 + 10 Batang Meteor) → 3 Charon Crystal → potongan peta → 40 bahan bakar → lepas landas → orbit Io ("Mendarat di update berikutnya").

## Aturan penting
- **Smelter (0.40, ide Boss):** 1 ore masuk tiap 2 detik, berapa pun panjang belt-nya. 1 ore → 1 batang (jual 2× harga), 2 Methane → 1 bahan bakar. Belt panjang hanya membuat yang pertama datang lebih lambat; letak dan bottleneck disimpan untuk planet 2. Tangki 40. Sisa waktu ditulis lewat `fuelSay()`.
- **Rover:** bak 40, tidak bisa masuk gua atau naik tangga, muatan aman saat O2 habis, bisa dipanggil ke base.
- **Salju dalam:** hanya bisa dilewati rover.
- **Aurora Ice:** meleleh 30 detik setelah yang pertama diambil.
- **Drone:** hanya menuju titik ore yang masih ada isinya, dan pindah kalau titiknya keburu habis. Dia tidak mengurangi ore di map.
- **Astronot (disetujui Boss, 0.18):** digambar dari bagian-bagian lewat `drawMan()`, tiga arah hadap. Tas, tabung, dan bor berubah bentuk tiap level. Bor dipegang dan diarahkan ke ore; posenya tidak boleh putus di antara dua ore.
- **Suara (disetujui Boss, 0.18):** tiap ore punya suara bahan sendiri (`MAT`), tanpa nada yang makin naik. Ada bunyi masuk tas, masuk bak rover, dan masuk Gudang.
- **Musik (disetujui Boss, 0.18):** satu loop untuk permukaan, satu untuk gua, dengan tombol sendiri di menu.
- **HUD (disetujui Boss, 0.20):** ikon tabung dan tas mengikuti level, bar tas berwarna sesuai isi, uang hanya muncul di base atau saat berubah, bar tujuan, dan tepi layar merah saat harus pulang.
- **Bangunan (disetujui Boss, 0.20):** tidak pernah muncul paksa. Yang baru hanya memberi "!" di tombol Base dan kartu kabar singkat; pemain membangunnya sendiri lewat tombol Bangun, yang menyebut alasannya. Garasi baru ada setelah rover hidup. Smelter butuh Gudang.
- **Bengkel (disetujui Boss, 0.20):** papan rancangan (`BP`), tidak pernah kosong. Belum ketahuan = siluet dan petunjuk samar; ketahuan = daftar bahan; jadi = centang. Barang baru yang dirakit di Bengkel harus masuk `BP`, lengkap dengan petunjuknya.
- **Tampilan rover (disetujui Boss, 0.21):** depan, belakang, dan samping (`RVF`, `drawRover()`); muatan terlihat dari semua arah, dan rover yang diparkir tetap menghadap arah terakhirnya (`S.rv.f`).
- **Smelter di Pluto tidak punya upgrade (keputusan Boss, 24 Des 2026):** Pluto itu pemanasan. Kecepatan, banyak drone, dan jalur yang rumit disimpan untuk planet kedua.
- **Bahasa (keputusan Boss, 0.22):** semua teks di game bahasa Inggris, santai dan pendek. Istilah: Storage, Workshop, Drone Pad, Rover Garage, Heater, Bag, Drill, O2 Tank, Flare, Hatch, X Bar.
- **Pembukaan dan mendarat (ide Boss, 0.22):** titik cahaya meledak jadi bintang, Pluto naik, pesawat keluar dari cahaya, lalu namanya jatuh satu per satu (`opening`). Start di game baru = pesawat mendarat dan astronot turun (`scn.k==='down'`). Tap untuk melewati. Perangkat dengan "reduce motion" langsung ke gambar akhir; tes memakai itu.
- **Bor tua di gua lantai 1 (disetujui Boss, 0.24):** setelah kunci tim bor diambil, 5 Meteor Bar menyalakannya **sekali**. Bornya menjebol dinding timur, membuka ruangan berisi 8 titik Night Quartz, lalu mundur ke tempat semula dan mati, jadi tetap penanda jalan. Opsional. **Tidak ada Charon Crystal di sana.** Empat ciri besar lainnya tidak bisa dipakai.
- **Suar:** mulai 3, maksimal 5, tidak mengisi O2.

## Waktu
Bot yang main sempurna: 34–42 menit, tergantung letak Smelter. Belum ada manusia yang menamatkan versi ini.

## Berikutnya
- Boss menamatkan Pluto dari awal, lalu 1–2 orang lain mencoba tanpa dijelaskan. Perbaiki dulu sebelum mulai Io.
- **Bentuk ore (disetujui Boss, 0.26):** tiap ore punya bentuk sendiri, digambar di `tools/draw_ores.py`: Tholin Amber = tetesan getah, Night Quartz = kristal tajam menyebar, Star Ice = bintang enam sudut, Methane Ice = gunung api es kecil, Charon Crystal = permata melayang, Aurora Ice = pita cahaya. **Methane ditambang sebagai gas:** satu gunung meletus per ore, gasnya tersedot ke tas atau rover, ikonnya tabung gas.
- **Meteor Iron (disetujui Boss, 0.25):** mengikuti gaya Frost Iron buatan Boss, batu bulat dengan retakan dan kawah merah menyala (`tools/draw_meteor.py`). Tiap ore nantinya punya bentuk sendiri; warnanya tetap.
- **Gambar ore buatan Boss:** Frost Iron sudah dipakai sejak 0.16 (`art/frost-iron.png`, aslinya `art/frost-iron-original.png`). Boss cukup menggambar versi penuh; versi yang sudah ditambang dibuat dari gambar itu dengan mengosongkan kristalnya satu per satu, dan bayangan ditambahkan oleh game. Untuk memasang gambar baru: `tools/import_ore.py`. Ore lain masih gambar buatan kode.
- Arah planet (ide Boss, masih dibahas): tiap planet berdiri sendiri dengan misi sendiri, makin kompleks. Usulan yang belum diputuskan: uang dan alat mulai dari nol di tiap planet.
- "Perluas base" belum disetujui.
