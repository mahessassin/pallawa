# Alih Aksara Pallawa

Kode sumber situs **[aksara.terus.in/pallawa](https://aksara.terus.in/pallawa/)**: alat gratis untuk menulis aksara Pallawa, aksara prasasti tertua di Nusantara (Yupa Kutai, Tarumanagara).

Aksara Pallawa **belum ada di Unicode** (baru ada proposal awal L2/18-083 oleh Anshuman Pandey, 2018). Karena itu situs ini menulis Pallawa dengan **kode Unicode Kawi**, aksara turunannya yang strukturnya sama. Font **Yupa** buatan situs ini menampilkan kode itu dengan bentuk huruf Pallawa. Teks yang disalin ke tempat lain tampil sebagai aksara Kawi.

- **Alih aksara**: ubah tulisan Latin ke aksara Pallawa dan sebaliknya. Ejaan bawaan Sanskerta (IAST), dengan pilihan ejaan sehari-hari. Konsonan rangkap ditulis bertumpuk; r sebelum konsonan ditulis dengan ra dan pasangan, bukan layar.
- **Gambar**: jadikan tulisan aksara gambar untuk media sosial.
- **Dokumen**: tulis dokumen beraksara Pallawa, sisipkan gambar, lalu cetak atau simpan PDF.
- **Kutipan**: petikan prasasti Yupa, Ciaruteun, dan seloka Sanskerta.

## Font Yupa

Huruf, tanda vokal, virama, dan penyambung pasangan memakai kode Kawi U+11F00 sampai U+11F44. Pasangan dibentuk lewat ligatur `ccmp` (penyambung U+11F42 + konsonan), tanda menempel lewat GPOS `mark`/`mkmk`. Angka dan tanda hiasan (U+11F45 sampai U+11F5F) belum digambar dan ditampilkan dengan Noto Sans Kawi.

Bentuk hurufnya mengacu pada bagan proposal awal Unicode Pallava (Pandey 2018) dan daftar huruf Pallawa Georg Bühler (1892), digambar ulang dengan goresan bulat. Fontnya dibangun oleh `_alat/buat-font.py` dengan FontForge (`fontforge -lang=py -script _alat/buat-font.py`).

## Cara kerja

Situs ini hanya berisi HTML, CSS, dan JavaScript biasa. Mesin alih aksara ada di `transliterasi.js` (`AksaraPallawa.alihAksara(teks)`, `AksaraPallawa.analisis(teks)`, `AksaraPallawa.balik(aksara)`). `index.html` dibangun oleh `_alat/buat-pallawa.py` dari halaman [Alih Aksara Jawa](https://github.com/mahessassin/jawa), dan `dokumen/index.html` oleh `_alat/buat-dokumen.py` dari halaman Dokumen [Alih Aksara Kawi](https://github.com/mahessassin/kawi). Ubah skrip itu, jangan berkas HTML-nya langsung. Semua pengolahan teks terjadi di browser pengguna.

## Lisensi

- **Kode program**: MIT
- **Materi dan tulisan**: CC BY-NC-SA 4.0
- **Font Yupa**: SIL Open Font License 1.1
- **Font Noto Sans Kawi**: SIL Open Font License 1.1, © The Noto Project Authors

Rinciannya ada di [LICENSE](LICENSE).

Dibuat oleh **Mahesa Muhammad Elba**.
