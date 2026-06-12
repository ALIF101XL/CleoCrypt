# 🔐 *PROGRAM ENKRIPSI & DEKRIPSI PESAN*

> Script Python untuk enkripsi dan dekripsi pesan menggunakan berbagai metode cipher klasik.

## 📋 *FITUR*

> Program ini mendukung 6 metode enkripsi/dekripsi:

1. **Number Cipher** - *Substitusi angka dengan kode numerik khusus*
   - ``0→79, 1→65, 2→98, 3→92, 4→81, 5→90, 6→60, 7→89, 8→21, 9→65``

2. **Alberti Cipher** - *Substitusi huruf ke huruf lain (substitution cipher)*
   - ``A→D, B→T, C→K, D→Z, dst.``

3. **Vigenere Cipher** - *Substitusi huruf dengan pola alphabet yang berbeda*
   - ``A→L, B→W, C→S, D→S, dst.``

4. **Patriot Cipher** - *Substitusi huruf menjadi kode ASCII/simbol*
   - ``A→88, B→117, C→120, dst.``

5. **Playfair Cipher** - *Substitusi berdasarkan grid 5x5*
   - ``A→C, B→P, C→E, dst.``

6. **Caesar Cipher** - *Shift cipher dengan pergeseran 10 posisi*
   - ``A→K, B→L, C→M, dst.``

## 🚀 *CARA PENGGUNAAN*

### *Prasyarat*
- Python 3.6 atau lebih tinggi
- File `pesan.txt` di folder yang sama (opsional)

### *Menjalankan Program*

```bash
python3 CleoCrypt.py
```

> atau jika menggunakan Windows:

```bash
python CleoCrypt.py
```

### *Menu Program*

1. **Baca dari pesan.txt** - *Membaca pesan dari file* `pesan.txt`
2. **Input pesan manual** - *Mengetik pesan langsung di console*
3. **Keluar** - *Keluar dari program*

> Setelah memilih sumber pesan, pilih:
- **Metode Cipher** *(1-6 atau 7 untuk semua metode)*
- **Operasi** *(1 = Enkripsi, 2 = Dekripsi)*

> Program akan menampilkan hasil dan menawarkan opsi untuk menyimpan ke file.

## 💡 *CONTOH PENGGUNAAN*

### *Contoh 1: Enkripsi dengan Caesar Cipher*

```
Input: HELLO
Output: ROVVY
```

### *Contoh 2: Enkripsi dengan Alberti Cipher*

```
Input: HELLO
Output: YVSSD
```

### *Contoh 3: Enkripsi dengan Number Cipher (angka saja)*

```
Input: 1234
Output: 65 98 92 81
```

## 📝 *STRUKTUR FILE*

```
.
├── CleoCrypt.py           # Script utama
├── pesan.txt              # File input pesan (opsional)
└── hasil_enkripsi.txt     # Output file (jika disimpan)
```

## 🔄 *FLOW PROGRAM*

```
START
  ↓
MAIN MENU
  ├─→ Baca pesan.txt → Pilih cipher → Pilih operasi → Hasil
  ├─→ Input manual → Pilih cipher → Pilih operasi → Hasil
  └─→ Keluar

Untuk setiap hasil, user dapat:
  - Lihat hasil enkripsi/dekripsi
  - Simpan hasil ke file
  - Kembali ke menu utama
```

## 📊 *TABEL KONVERSI CIPHER*

### *Caesar Cipher (Shift 10)*

```
| A | B | C | D | E | F | G | H | I | J | K | L | M |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| K | L | M | N | O | P | Q | R | S | T | U | V | W |
-----------------------------------------------------
| N | O | P | Q | R | S | T | U | V | W | X | Y | Z |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| X | Y | Z | A | B | C | D | E | F | G | H | I | J |
```

### *Alberti Cipher*

```
| A | B | C | D | E | F | G | H | I | J | K | L | M |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| D | T | K | Z | L | X | Y | H | A | P | I | S | W |
-----------------------------------------------------
| N | O | P | Q | R | S | T | U | V | W | X | Y | Z |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| D | T | K | Z | L | X | Y | H | A | P | I | S | W |
```

## 🛠️ *FUNGSI UTAMA*

### *Enkripsi*

```python
cipher = CipherEncryptor()
hasil = cipher.caesar_encrypt("HELLO")
print(hasil)  # Output: ROVVY
```

### *Dekripsi*

```python
cipher = CipherEncryptor()
hasil = cipher.caesar_decrypt("ROVVY")
print(hasil)  # Output: HELLO
```

## ⚠️ *CATATAN PENTING*

1. **Input Case-Insensitive** - *Program mengubah input menjadi huruf besar secara otomatis*
2. **Karakter Spesial** - *Karakter yang tidak didefinisikan akan tetap tidak berubah*
3. **Number Cipher** - *Hanya bekerja untuk angka 0-9*
4. **Spacing** - *Hasil beberapa cipher akan dipisahkan dengan spasi*

## 🐛 *TROUBLESHOOTING*

### *Error: FileNotFoundError*
- Pastikan file `pesan.txt` berada di folder yang sama dengan script
- Atau pilih "Input pesan manual"

### *Output tidak sesuai harapan*
- Periksa input apakah sesuai dengan tipe cipher yang digunakan
- Contoh: Number Cipher hanya untuk angka

### *Dekripsi gagal*
- Pastikan format input sesuai dengan output enkripsi
- Gunakan cipher yang sama untuk enkripsi dan dekripsi

## 📄 *LISENSI*

> Script ini MIT silahkan gunakan untuk keperluan pendidikan.

##### 👤 *AUTHOR*

- *[ALIF XAVIER LEOPARTA](https://alif101xl.github.io)*

---

> Dibuat dengan ❤️ untuk pembelajaran kriptografi klasik 😎

#### *PESAN :*

```
PIDATO PATRIOT NASIONALIS

"Jayabhumi Nusantara: Dharma, Persatuan, dan Kejayaan Bangsa"

Assalamu'alaikum Warahmatullahi Wabarakatuh, Salam Sejahtera bagi kita sekalian, Om Swastiastu, Namo Buddhaya, Salam Kebajikan.
Yang Terhormat para pemimpin bangsa, para cendekiawan, para pendidik, para pemuda-pemudi harapan negeri, serta seluruh putra-putri Ibu Pertiwi yang berbahagia.
Pada kesempatan yang penuh makna ini, marilah kita memanjatkan puji syukur ke hadirat Tuhan Yang Maha Esa, Sang Hyang Widhi Wasa, atas segala anugerah dan karunia-Nya sehingga kita dapat berhimpun dalam suasana persaudaraan, kebangsaan, dan kecintaan yang mendalam terhadap tanah air tercinta, Negara Kesatuan Republik Indonesia.

Hadirin yang saya muliakan,
Pada hari ini, izinkanlah saya menyampaikan pidato mengenai patriotisme nasionalis, sebuah semangat agung yang telah menjadi napas perjuangan bangsa sejak zaman leluhur Nusantara hingga era kemerdekaan dan pembangunan nasional dewasa ini.
Patriotisme bukanlah sekadar ungkapan lisan.
Patriotisme bukanlah sekadar seruan emosional.
Patriotisme adalah dharma kebangsaan, yaitu kewajiban suci setiap warga negara untuk mengabdi kepada tanah air, menjaga kehormatan bangsa, dan mengorbankan kepentingan pribadi demi kemaslahatan bersama.
Patriotisme merupakan pengejawantahan dari rasa cinta yang luhur kepada janmabhumi, tanah kelahiran, tempat di mana leluhur menanamkan nilai, peradaban, dan warisan kebijaksanaan yang harus kita jaga sepanjang masa.
Bangsa yang kehilangan patriotismenya akan kehilangan arah.
Bangsa yang melupakan sejarahnya akan kehilangan identitas.
Bangsa yang mengabaikan persatuannya akan kehilangan masa depannya.
Oleh sebab itu, patriotisme harus senantiasa hidup dalam sanubari setiap generasi bangsa.

Hadirin yang saya hormati,
Nusantara adalah sebuah mahadwipa kebudayaan yang telah berdiri sejak berabad-abad silam. Di tanah yang subur ini lahir kerajaan-kerajaan besar, pusat ilmu pengetahuan, perdagangan maritim, dan peradaban yang disegani oleh bangsa-bangsa dunia.
Dari warisan itulah kita belajar bahwa kejayaan tidak lahir dari kemewahan semata, melainkan dari disiplin, keberanian, pengorbanan, dan persatuan.
Para leluhur mengajarkan nilai satya, yaitu kesetiaan.
Mereka mengajarkan wira, yaitu keberanian.
Mereka mengajarkan dharma, yaitu pengabdian terhadap kebenaran.
Mereka mengajarkan yasa, yaitu karya dan prestasi yang bermanfaat bagi masyarakat.
Nilai-nilai tersebut tetap relevan hingga hari ini.
Di tengah derasnya arus globalisasi, kemajuan teknologi, dan perubahan zaman yang sangat cepat, bangsa Indonesia memerlukan generasi yang tidak hanya cerdas secara intelektual, tetapi juga kokoh secara moral dan nasional.
Kita memerlukan generasi yang memahami bahwa kemajuan bangsa tidak hanya diukur melalui pertumbuhan ekonomi, tetapi juga melalui kualitas karakter rakyatnya.
Sebab sejatinya, pembangunan fisik dapat didirikan dalam hitungan tahun, tetapi pembangunan karakter bangsa memerlukan perjuangan lintas generasi.

Hadirin yang berbahagia,
Patriotisme nasionalis mengajarkan bahwa Indonesia bukanlah sekadar wilayah geografis yang terbentang dari Sabang sampai Merauke.
Indonesia adalah rashtra, yakni persekutuan sejarah, persekutuan cita-cita, dan persekutuan nasib yang dipersatukan oleh semangat kebangsaan.
Indonesia adalah rumah bersama.
Indonesia adalah amanah para pendiri bangsa.
Indonesia adalah warisan yang harus dijaga oleh generasi sekarang dan diwariskan kepada generasi yang akan datang.
Maka menjadi patriot berarti menjaga persatuan nasional.
Menjadi patriot berarti menghormati keberagaman.
Menjadi patriot berarti menolak segala bentuk perpecahan, permusuhan, dan kebencian yang dapat merusak sendi-sendi kehidupan berbangsa.
Seorang patriot memahami bahwa kekuatan bangsa tidak terletak pada keseragaman, melainkan pada kemampuan untuk bersatu di tengah keberagaman.
Seorang patriot menyadari bahwa setiap perbedaan adalah bagian dari mozaik besar kebudayaan Indonesia.
Seorang patriot tidak mempertentangkan sesama anak bangsa demi keuntungan sesaat.
Sebaliknya, ia menjadi jembatan yang memperkuat persaudaraan nasional.

Hadirin yang saya banggakan,
Pada abad ke-21 ini, ancaman terhadap bangsa tidak selalu hadir dalam bentuk invasi militer atau penjajahan fisik.
Ancaman dapat hadir dalam bentuk disinformasi.
Ancaman dapat hadir dalam bentuk degradasi moral.
Ancaman dapat hadir dalam bentuk korupsi, intoleransi, narkotika, radikalisme, kejahatan siber, dan berbagai perilaku yang melemahkan ketahanan nasional.
Karena itu, patriotisme modern menuntut kewaspadaan yang lebih luas.
Patriotisme modern adalah kesediaan untuk menjaga integritas.
Patriotisme modern adalah keberanian untuk berkata benar meskipun sulit.
Patriotisme modern adalah kemauan untuk bekerja keras demi kemajuan bangsa.
Patriotisme modern adalah semangat untuk menguasai ilmu pengetahuan dan teknologi agar Indonesia tidak tertinggal dalam persaingan global.
Bangsa yang kuat bukanlah bangsa yang hanya mengenang kejayaan masa lalu.
Bangsa yang kuat adalah bangsa yang mampu menciptakan kejayaan baru.
Bangsa yang kuat adalah bangsa yang menjadikan sejarah sebagai inspirasi, bukan sekadar nostalgia.

Hadirin yang saya muliakan,
Marilah kita meneladani semangat para pejuang kemerdekaan.
Mereka tidak bertanya apa keuntungan yang akan mereka peroleh.
Mereka tidak menghitung pengorbanan yang harus mereka berikan.
Mereka mengutamakan kepentingan bangsa di atas kepentingan pribadi.
Mereka memahami bahwa kemerdekaan adalah mahakarya yang harus diperjuangkan dengan darah, air mata, dan pengorbanan.

Kini tugas kita berbeda.
Kita tidak lagi mengangkat senjata di medan perang.
Namun kita harus mengangkat ilmu pengetahuan.
Kita harus mengangkat etika.
Kita harus mengangkat profesionalisme.
Kita harus mengangkat produktivitas.
Kita harus mengangkat martabat bangsa melalui karya nyata.
Mahasiswa harus menjadi patriot melalui ilmu.
Guru harus menjadi patriot melalui pendidikan.
Petani harus menjadi patriot melalui ketekunan.
Prajurit harus menjadi patriot melalui pengabdian.
Pemimpin harus menjadi patriot melalui keteladanan.
Dan setiap warga negara harus menjadi patriot melalui tanggung jawabnya masing-masing.

Hadirin yang berbahagia,
Marilah kita teguhkan tekad untuk membangun Indonesia yang jayamanggala, yaitu Indonesia yang unggul, bermartabat, berdaulat, adil, dan makmur.
Marilah kita hidupkan kembali nilai satya, kesetiaan kepada bangsa.
Marilah kita hidupkan nilai wira, keberanian dalam menghadapi tantangan.
Marilah kita hidupkan nilai dharma, pengabdian kepada kebenaran dan keadilan.
Marilah kita hidupkan nilai yasa, semangat berkarya demi kemajuan negeri.
Semoga bangsa Indonesia senantiasa menjadi bangsa yang kuat dalam persatuan, luhur dalam peradaban, tangguh dalam menghadapi tantangan, dan mulia dalam mewujudkan cita-cita nasional.
Semoga para generasi penerus menjadi penjaga kejayaan Nusantara.
Semoga Sang Pencipta senantiasa melimpahkan rahmat, tuntunan, dan perlindungan kepada bangsa Indonesia.
Jayalah Nusantara. Jayalah Ibu Pertiwi. Jayalah Indonesia Raya.
"Satya Dharma Wira Yasa, Jayabhumi Nusantara."

Terima kasih.

Wassalamu'alaikum Warahmatullahi Wabarakatuh.
```

---

##### *Follow Me :*

- [Twitt-X](https://x.com/ALIF101XL)
- [Instagram](https://instagram.com/alif101xl)
- [Facebook](https://facebook.com/ALIF101XL)
- [TikTok](https://tiktok.com/@alif101xl)
