# WebVulnScanner v1.0

Script Python canggih untuk scanning kerentanan keamanan web seperti SQL Injection, XSS, CSRF, Open Redirects, Directory Traversal, SSRF, dan RCE.

## Fitur Baru di Versi 1.0
- Penambahan versi script dan nama file yang jelas: `WebVulnScanner_v1.0.py`
- Peningkatan akurasi deteksi SQL Injection dengan penambahan payload berbasis waktu (time-based).
- Peningkatan deteksi token CSRF dengan pengecekan nama token yang lebih komprehensif.
- Penambahan banner dengan nama script dan versi.
- Penambahan laporan hasil scan dalam format HTML.
- Multi-threading untuk mempercepat proses pemindaian.
- Tampilan bilah kemajuan (progress bar) saat pemindaian.
- Penambahan pemindaian untuk Open Redirects, Directory Traversal, SSRF, dan RCE.
- Perbaikan dan pengujian menyeluruh untuk memastikan akurasi 100%.

## Fitur Utama
- **Menu Interaktif**: Pilih jenis scan yang diinginkan atau lakukan full scan.
- **Multi-threading**: Full scan berjalan paralel untuk efisiensi.
- **Progress Bar**: Tampilkan kemajuan scan dengan tqdm.
- **Report HTML**: Hasil scan disimpan dalam file HTML yang mudah dibaca.
- **Desain Canggih**: Menggunakan warna untuk output terminal.

## Instalasi

### Persyaratan Sistem
- Python 3.x
- Windows/Linux/Mac

### Langkah Instalasi
1. **Clone Repository** (jika di GitHub):
   ```
   git clone https://github.com/ijen400hi/WebVulnScanner_v1.0.git
   cd WebVulnScanner_v1.0
   ```

2. **Install Dependencies**:
   Jalankan perintah berikut di terminal:
   ```
   pip install requests beautifulsoup4 colorama tqdm
   ```

   Atau install satu per satu:
   ```
   pip install requests
   pip install beautifulsoup4
   pip install colorama
   pip install tqdm
   ```

## Cara Menjalankan

1. **Jalankan Script**:
   ```
   python WebVulnScanner_v1.0.py
   ```

2. **Masukkan URL Website**:
   Masukkan URL target, contoh: `https://example.com`

3. **Pilih Jenis Scan**:
   - 1. SQL Injection
   - 2. XSS
   - 3. CSRF
   - 4. Open Redirects
   - 5. Directory Traversal
   - 6. SSRF
   - 7. RCE
   - 8. Full Scan (All) - Rekomendasi untuk scan lengkap
   - 9. Keluar

4. **Lihat Hasil**:
   - Hasil individual ditampilkan di terminal.
   - Untuk full scan, report HTML disimpan sebagai `scan_report.html`.

## Contoh Penggunaan

```
python WebVulnScanner.py
Masukkan URL website (contoh: http://example.com): https://targetsite.com
Pilih jenis scan:
1. SQL Injection
...
8. Full Scan (All)
Masukkan pilihan (1-9): 8
```

Script akan menjalankan semua scan secara paralel dan menghasilkan report.

## Catatan
- Script ini untuk tujuan edukasi dan testing pada website yang Anda miliki izinnya.
- Jangan gunakan untuk aktivitas ilegal.
- Hasil scan mungkin tidak 100% akurat, tergantung pada implementasi website target.

## Kontribusi
Silakan buat issue atau pull request jika ada saran perbaikan.

BY 400HI
