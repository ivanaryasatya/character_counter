# Character Counter

Sebuah skrip Python sederhana untuk menghitung jumlah karakter ASCII dalam sebuah file tunggal atau seluruh file di dalam sebuah folder (secara rekursif). Skrip ini secara spesifik akan menghitung karakter dengan kode nilai ASCII di bawah 128 dan akan mengabaikan karakter baris baru (newline `\n` dan carriage return `\r`).

## Fitur

- **Mode File Tunggal**: Menghitung jumlah karakter ASCII hanya pada satu file spesifik.
- **Mode Seluruh Folder**: Menghitung jumlah karakter ASCII pada semua file yang ada di dalam sebuah direktori secara otomatis.
- **Filter Karakter**: Hanya memproses karakter standar ASCII dan mengabaikan enter/ganti baris.
- **Aman Digunakan**: Mampu mengabaikan karakter tak dikenal maupun error pembacaan file sehingga proses tidak berhenti mendadak.

## Cara Penggunaan

1. Buka file `charCounter.py` menggunakan teks editor (misalnya Visual Studio Code, Notepad++).
2. Lihat pada bagian akhir / bawah file, ubah variabel `path_pilihan` sesuai lokasi (path) file atau folder yang ingin Anda hitung:
   
   ```python
   # Contoh untuk menghitung pada folder:
   path_pilihan = r"C:\Lokasi\Folder\Proyek\Anda"

   # Contoh untuk menghitung pada satu file secara spesifik:
   path_pilihan = r"C:\Lokasi\Folder\Proyek\Anda\dokumen.txt"
   ```

3. Simpan perubahan file tersebut.
4. Jalankan script melalui terminal atau Command Prompt dengan perintah:
   ```bash
   python charCounter.py
   ```
5. Hasil perhitungan karakter masing-masing file dan jumlah total karakter secara keseluruhan akan langsung ditampilkan di layar.

## Persyaratan Sistem Coba
- Python versi 3.x terinstal pada perangkat Anda. Library yang digunakan hanya `os` yang sudah merupakan library bawaan standar Python, sehingga Anda tidak perlu menginstall modul tambahan apapun.

## Catatan Penting
Pada mode perhitungan folder, skrip ini juga akan mencoba membaca semua file yang ditemukannya. Sebaiknya gunakan skrip ini hanya dengan path yang ditujukan untuk file berisikan teks, source code program teks biasa, atau dokumen teks agar proses perhitungan lebih cepat dan akurat.
