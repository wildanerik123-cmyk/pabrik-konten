# Materi harian englishlearn.wuaze.com

Folder ini terpisah dari produksi video. Website mengambil `materi.json` dari cabang `main` paling sering sekali per jam. Setiap entri tampil pada `tanggal`-nya (WIB); semua entri yang sudah lewat ikut masuk ke Vocabulary, Lessons, Quiz, Speaking, dan Game. Yang diubah hanya `website/materi.json`.

Pembaca: orang Indonesia, pemula sampai menengah, segala umur.

## Bentuk satu entri
- `tanggal` YYYY-MM-DD, `tema` (maks. 40 huruf), `ikon` satu emoji.
- `kosakata`: tepat 8 baris `kata|arti|contoh kalimat`. Minimal 5 dari 8 berupa satu kata tanpa spasi (dipakai game).
- `grammar`: `[judul, penjelasan, ["Inggris|Indonesia", ...2-3]]`.
- `dialog`: 6 baris `Nama|Inggris|Indonesia`, tepat 2 tokoh. Minimal 3 baris berupa satu kalimat berisi 3-8 kata (dipakai game Susun Kalimat).
- `kuis`: 3 baris `soal|A|B|C|nomor|penjelasan`, nomor 0, 1, atau 2. Letak jawaban benar divariasikan.
- `pelajaran`: `[judul, "Beginner|Elementary|Intermediate", penjelasan, 2 contoh, 3 latihan]`; bentuk latihan sama dengan kuis. Levelnya bergantian.
- `suasana`: `palet` (hijau laut ungu bata mawar hutan malam kopi; beda dari hari sebelumnya dan cocok dengan tema), `judul` (maks. 70 huruf), `kalimat` (maks. 180 huruf), `game` (susun memori balap tebak).

## Mutu
- Bahasa Inggris alami dan benar (ejaan Amerika), arti Indonesia wajar. Tiap soal hanya punya SATU jawaban benar; uji dengan memasukkan ketiga pilihan ke kalimatnya. Penjelasan menyebut alasannya.
- Tema, kata, judul grammar, dan judul pelajaran tidak boleh mengulang `dasar.json` atau entri lama. Sesuaikan dengan hari besar di Indonesia bila ada, dengan sopan dan netral; pastikan tanggalnya lewat pencarian web.
- Tanpa merek, tokoh nyata, lirik lagu, politik, isi dewasa, data pribadi, ejekan, atau tanda `<` `>`.

## Pemeriksaan
`python3 website/periksa.py` harus menampilkan LOLOS sebelum push.
