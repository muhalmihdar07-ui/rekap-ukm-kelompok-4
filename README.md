# Rekap dan Klasifikasi Laporan Kegiatan Organisasi / UKM

Proyek Sprint 1 Mata Kuliah Kecerdasan Buatan — Kelompok 4.

Program ini membaca laporan singkat panitia atau divisi UKM dan menggunakan
Gemini API untuk menghasilkan rekap JSON. Rekap berisi nama kegiatan atau
divisi, ringkasan progres, status kendala, dan kebutuhan tindak lanjut.
Pengurus inti memeriksa hasilnya sebelum memasukkannya ke rekap kegiatan.

## Cara menjalankan di Windows

Siapkan Python, Git, dan kunci Gemini API yang dapat mengakses model proyek.

1. Salin repositori ke laptop. Ganti `URL_REPO` dengan tautan HTTPS repositori kelompok.

   ```powershell
   https://github.com/muhalmihdar07-ui/rekap-ukm-kelompok-4.git
   cd rekap-ukm-kelompok-4
   ```

2. Buat dan aktifkan lingkungan Python khusus proyek.

   ```powershell
   py -m venv .venv
   .\.venv\Scripts\Activate.ps1
   ```

   Jika PowerShell memblokir aktivasi, buka terminal **Command Prompt**
   di folder proyek dan jalankan `.venv\Scripts\activate.bat`.

3. Pasang pustaka yang dibutuhkan.

   ```powershell
   python -m pip install -r requirements.txt
   ```

4. Pada pengaturan pertama, salin `.env.example` menjadi `.env`.

   Di PowerShell:
   ```powershell
   Copy-Item .env.example .env
   ```

   Di Command Prompt:
   ```cmd
   copy .env.example .env
   ```

   Buka `.env` dan isi `GEMINI_API_KEY` dengan kunci milik pengguna.
   Isi `GEMINI_MODEL` dengan `gemini-3.5-flash-lite`, model yang digunakan
   pada pengujian kelompok. Simpan kunci hanya di `.env` pada laptop masing-masing.

5. Jalankan program dari folder proyek.

   ```powershell
   python core.py
   ```

   Ketika terminal menampilkan `Masukkan laporan kegiatan UKM:`,
   ketik laporan lalu tekan Enter. Untuk menguji laporan berikutnya,
   jalankan kembali `python core.py`.

## Contoh pengujian

Masukan: Divisi Publikasi sudah mengunggah poster seminar. Tidak ada kendala.

Keluaran aktual pada pengujian U2:

```json
{
  "nama_kegiatan_atau_divisi": "Divisi Publikasi",
  "ringkasan_progres": "Sudah mengunggah poster seminar.",
  "status_kendala": "Tidak Ada",
  "kebutuhan_tindak_lanjut": "Tidak Diketahui"
}
```