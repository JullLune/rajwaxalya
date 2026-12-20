# ALYA / NECA

ALYA / NECA adalah proyek edukasi berbahasa Indonesia untuk memahami cara *convolutional neural network* (CNN) mengelompokkan citra MRI otak. Dr. Alya adalah karakter edukasi fiktif.

**Bukan alat diagnosis.** Skor model bersifat relatif. Aplikasi tidak bisa memastikan bahwa gambar yang dikirim memang citra MRI dan hasilnya tidak boleh dipakai untuk mengambil keputusan medis.

## Status repositori

Preview browser: [Buka NECA Portable v0.5](https://rajwarifarabbani.vercel.app/projects/neca/preview). Muat hanya bila ingin mencoba; ukuran unduhan terkompresi sekitar 14 MB.

Folder [portable](portable/) menyimpan HTML portabel asli dalam bagian-bagian terkompresi. Repositori ini hanya memuat portable preview, bukan ZIP aplikasi desktop, checkpoint pelatihan terpisah, atau kode sumber desktop. Kredit komponen pihak ketiga tetap tertanam di HTML asli.

### Buat ulang HTML portabel

Clone atau unduh ZIP repositori, lalu dari folder proyek jalankan:

```sh
python portable/unpack.py
```

Skrip memeriksa ukuran dan SHA-256, lalu membuat `NECA_Portable.html` yang sama persis dengan rilis dan bisa dibuka di browser modern.

Versi kerja portabel dirancang untuk melakukan inferensi di browser dan menggunakan catatan edukasi luring. Pada versi desktop, integrasi chat eksternal bersifat opsional. Jangan masukkan data pribadi atau hasil pemeriksaan ke fitur chat.
