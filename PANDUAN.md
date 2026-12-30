# Panduan produksi: satu video per sesi

Kanal edukasi teknologi berbahasa Indonesia dengan empat bidang: **listrik**, **IT infrastruktur**, **cyber security**, dan **IoT**. Animasi 3D kartun 9:16, sekitar 60 detik, **lucu dulu, pintar kemudian**. Penonton: orang awam di TikTok, Reels, dan Shorts. Alatnya gratis (VoxCPM2, Blender, HyperFrames) dan berjalan di GitHub Actions. Penerbitan ke media sosial hanya lewat langkah yang tertulis di perintah jadwal; selain itu jangan mengunggah ke mana pun.

Tugas sesi Claude hanya menulis dan memeriksa: ide, fakta, naskah, adegan. **Jangan memasang Blender atau membuat suara di sesi ini**; semua pekerjaan berat dilakukan GitHub Actions. Semua perubahan didorong ke cabang `main`.

## Alur

1. `git pull`, lalu `python3 pabrik.py status`. Lihat juga hasil sesi sebelumnya (langkah 8) dan perbaiki kalau ada yang gagal.
2. Pilih ide dari `bank_ide.json` yang belum `dipakai`. **Bidangnya harus berbeda dari 2 episode terakhir** (putaran: listrik, IT infrastruktur, cyber security, IoT; `status` menampilkannya) dan formatnya **berbeda dari 5 episode terakhir**. Kalau sisa ide suatu bidang kurang dari 3, tambahkan 4 ide baru di bidang itu dulu, lengkap dengan `bidang` (hindari yang mirip di `riwayat.json`).
3. Cek fakta lewat pencarian web (minimal 1 pencarian, listrik: utamakan PLN, ESDM, universitas; IT, cyber security, dan IoT: utamakan BSSN, Komdigi, NIST, CISA, universitas, atau dokumentasi resmi). Simpan alamatnya di `sumber`.
4. `python3 pabrik.py mulai SLUG`, lalu tulis `episode/SLUG/naskah.json` dan `episode/SLUG/adegan.py`. Periksa: `python3 -m py_compile episode/SLUG/adegan.py` dan `python3 pabrik.py kira SLUG` (total perkiraan 56-68 detik).
5. Commit dan push kedua berkas dalam satu commit. Alur **Uji adegan** jalan sendiri. Tunggu selesai (`gh run list`, cek tiap 1-2 menit), lalu ambil gambarnya:
   `git fetch origin pratinjau && git show origin/pratinjau:SLUG/uji.png > /tmp/uji.png` (juga `uji.log`; `versi.txt` berisi commit yang diuji). **Lihat gambarnya**, perbaiki, push lagi sampai rapi (biasanya 2-3 putaran). Satu push untuk satu episode.
6. Kalau sudah rapi: `date > episode/SLUG/SIAP`, commit, push. Alur **Produksi video** membuat suara, menghitung waktu, merender, menggabungkan, lalu menerbitkan video di halaman Releases dan memperbarui `riwayat.json`.
7. Tunggu produksi selesai, cek tiap 5-9 menit.
8. Periksa hasilnya: `git fetch origin pratinjau`, lalu `SLUG/waktu.log` (kalimat bertanda PERLU DICEK, panjang total 50-66 detik), `SLUG/gabung.log` (`PERIKSA: lolos`, volume sekitar -14 LUFS), dan **lihat `SLUG/final.png`**. Kalau salah: perbaiki, ubah isi `SIAP`, push. Suara dan adegan yang tidak berubah tidak dibuat ulang.

## Resep cerita (8-9 kalimat pendek narator + 4-6 celetukan tokoh, total 115-135 kata)

- **0-3 detik:** kejadian aneh atau klaim yang bikin berhenti menggulir. Tidak ada salam, tidak ada "tahukah kamu".
- **Satu gagasan inti.** Satu video menjelaskan satu hal saja.
- **Lelucon lahir dari sifat fisikanya** (MCB malas karena memang hanya menjaga kabel), bukan tempelan.
- Tiap 6-9 detik ganti adegan, tempat, atau ukuran gambar. 6-8 adegan.
- Ada kejutan sekitar detik 25-35, dan satu "JEDERR!/BRAK!".
- Akhiri dengan tindakan aman yang bisa dilakukan penonton, lalu satu celetukan penutup. Lebih bagus kalau menyambung ke kalimat pertama.
- Bahasa lisan: nggak, cuma, banget, dong. Angka ditulis dengan huruf ("dua ratus dua puluh volt"). Singkatan yang aman: MCB, ELCB, PLN. Istilah Inggris sering salah diucapkan: pakai padanan atau perumpamaan ("kata sandi", "tembok penjaga", "kode rahasia sekali pakai"), paling banyak 2 istilah asing per video, tulis sesuai bunyinya kalau perlu, dan cek hasil bacanya di `waktu.log`. Ejaan aslinya boleh muncul di `tulisan`.
- Hindari celetukan 1 kata (sering terdengar kabur); minimal 2-3 kata.

## Wajib berbeda tiap episode

Ganti paling sedikit **empat** dari enam: format, tokoh utama, lokasi dan warna, gaya teks (`klasik komik kotak berita neon`), suasana musik (`jenaka ceria horor tegang elektro santai megah`), cara membuka. Tiap episode punya **satu ide visual yang belum pernah dipakai** (contoh: masuk ke dalam kabel, sinar-X, papan skor, layar game). Tokoh tetap (Jeglek, Elsi, Voltan) boleh jadi bintang tamu, tetapi jangan jadi pusat dua episode berturut-turut. Ciptakan tokoh baru dari benda dengan `benda()`.

## Keselamatan dan kejujuran

- Jangan memperagakan cara membongkar instalasi, memegang kabel terbuka, atau "tes" kesetrum. Untuk instalasi, sarankan teknisi bersertifikat. Darurat: PLN 123.
- Kesetrum digambarkan kartun (bergetar, sinar-X, kribo). Tidak ada luka, darah, atau kematian.
- Angka harus benar dan bersumber. Kalau tergantung kondisi, katakan "bisa", "umumnya".
- Tidak menghina orang, daerah, agama, atau merek. Tanpa logo, merek, tokoh film, lagu, atau orang terkenal.

## Khusus IT, cyber security, dan IoT

- Setiap konsep harus menjadi benda atau tokoh 3D yang bergerak (paket data = kurir, server = koki, kata sandi = gembok). Jangan membuat adegan yang isinya hanya layar penuh tulisan.
- Cyber security hanya dari sisi **melindungi diri**: tanda bahaya, kebiasaan aman, dan apa yang dilakukan kalau sudah terlanjur. Jangan menunjukkan cara menyerang, nama alat peretas, atau langkah yang bisa ditiru penipu.
- Jangan memakai merek, aplikasi, bank, atau situs asli, dan jangan menampilkan data yang mirip data orang sungguhan (nomor HP, NIK, rekening, email, alamat web). Pakai contoh yang jelas palsu.
- Jangan menakut-nakuti atau menyalahkan korban. Akhiri dengan satu tindakan yang bisa dilakukan hari ini.
- Jangan menjanjikan "pasti aman"; katakan "lebih aman" atau "mengurangi risiko".

## naskah.json

- `tokoh_baru`: `{"nama": {"siapa", "gaya": deskripsi suara dalam BAHASA INGGRIS (usia, jenis kelamin, tinggi nada, sifat), "contoh": kalimat Indonesia 12-20 kata, "nada": [min, maks] Hz}}`. Pria 90-190, perempuan 170-300, kartun cempreng 230-520. Maksimal 2 tokoh baru per episode. Suaranya tersimpan permanen.
- `kalimat`: `{"id": "3a", "adegan": 3, "tokoh", "teks", "tanda": {"trip": "jeglek"}, "jeda": .3, "gaya": "yawning"}`. `tanda` memberi nama saat kata diucapkan, dipakai di `adegan.py` lewat `TD("3a", "trip")`. `gaya` hanya untuk ekspresi khusus karena membuat suara kurang konsisten; jangan dipakai untuk narator.
- `adegan`: `{"4": {"awal": .2, "akhir": .5}}` jeda sebelum dan sesudah kalimat dalam adegan.
- `bunyi`: `{"sfx", "di", "geser", "vol", "dur"}`. `di`: `"adegan3"`, `"adegan3.akhir"`, `"1a"`, `"1a.akhir"`, `"1a.trip"`. Pilihan sfx: chime click click-soft error glitch-1 glitch-2 glitch-3 impact-bass-1 impact-bass-2 key-press notification ping pop riser sparkle typing whoosh whoosh-cinematic whoosh-short desis kipas setrum sruput. Volume .2-.5, benturan .8. Pasang 12-18 bunyi pada kejadian yang terlihat.
- `tulisan`: huruf besar di layar `{"teks", "di", "geser", "dur", "warna", "ukuran", "atas"}`. `atas` 560-1000 dan jangan menutupi wajah. Ukuran: 7 huruf = 125, 5 huruf = 170 (lebih besar keluar dari area aman TikTok).
- `kilat`: `[{"di"}]` kilatan putih. `alarm`: `[{"dari", "sampai"}]` denyut merah.
- `musik`: `{"suasana", "seed", "vol": .16}`.
- `caption` (1-2 kalimat + ajakan) dan `tagar` (5-7).

## adegan.py

Baca `mesin/studio.py` (semua fungsi ada keterangannya), lalu contoh lengkap di `episode/burung-di-kabel/` dan `episode/terminal-bertumpuk/`. Baris pertama `adegan.py` jangan diubah dari kerangka `mulai`.

- Tiap adegan: lokasi, tokoh, `ekspresi`, `pose`, `tatap`, `goyang`, `bicara(r, [ENV("1a")])`, properti, `kam`.
- Tokoh yang bicara harus terlihat wajahnya. Selalu ada yang bergerak: diam lebih dari 2 detik terasa mati.
- Teks video menempati 17-26% dari atas: jangan taruh wajah atau papan di situ. Lebar aman di jarak "lebar" adalah x -2.0 sampai 2.0, di "sedang" -1.5 sampai 1.5, di "dekat" -1.1 sampai 1.1.
- `warna_teks` harus kontras dengan latar: jangan biru di langit, jingga di senja, atau kuning di dinding kuning.
- Bagian yang disebut narator harus terlihat saat disebut: pakai `TD()` dan `muncul()`.
- Mata adalah pusat kelucuan: untuk `benda()` isi `kelopak` dengan warna badan yang sedikit lebih gelap (bukan abu-abu), jangan tutupi mata dengan topi, dan selingi ekspresi mengantuk/sinis dengan `kaget` atau `marah` supaya matanya terbuka.
- Jangan mengubah isi `mesin/` atau `.github/`.
- Benda baru dirakit dari `box ball cyl tube text` dengan induk `empty`. Kunci waktu tidak boleh negatif.
- `goyang()` dan `K(r.bd, "rotation_euler", ...)` jangan dipakai bersamaan pada tokoh yang sama.

## Daftar periksa akhir

- [ ] `suara` melaporkan "semua jelas", atau kalimat yang ditandai sudah dinilai wajar (nama dan seruan sering salah tulis).
- [ ] 50-66 detik, `PERIKSA: lolos`, volume sekitar -14 LUFS.
- [ ] final.png: tidak ada wajah terpotong, teks bertabrakan, lantai hitam, atau adegan kosong.
- [ ] Fakta dan saran keselamatannya benar.

Kalau setelah tiga kali perbaikan sebuah adegan tetap jelek, sederhanakan adegannya. Kalau alurnya gagal karena sebab yang tidak bisa diatasi, laporkan apa adanya.
