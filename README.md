# Automation Testing - Login (Selenium + PyTest)

Proyek latihan Minggu 13 - Implementasi dan Pengujian Perangkat Lunak (25KD1502).
Pemilik: Riko Apriliyawan (1224628) - Kelas Karyawan Reguler Sore, STMIK Bandung.

## Deskripsi
Automation test untuk fitur login memakai Selenium, PyTest, dan Page Object Model (POM).
Aplikasi uji berupa halaman contoh di folder `app_uji/`.

## Prasyarat
- Python 3.10+ dan pip
- Google Chrome (driver diunduh otomatis oleh Selenium Manager)
- Git

## Langkah Instalasi
```bash
git clone <URL-REPO-ANDA>
cd <nama-repo>

# 1. Virtual environment
python -m venv venv
venv\Scripts\activate          # Windows
# source venv/bin/activate     # Linux / macOS

# 2. Dependensi
pip install -r requirements.txt

# 3. Konfigurasi
copy .env.example .env         # Windows  (Linux/macOS: cp .env.example .env)
# lalu edit .env (BASE_URL, TEST_USER, TEST_PASS, ...)
```

## Menjalankan Aplikasi Uji
```bash
cd app_uji
python -m http.server 8000
```

## Menjalankan Test
```bash
pytest                         # mode biasa
set HEADLESS=true && pytest    # headless (Windows);  HEADLESS=true pytest di Linux/macOS
```

## Struktur Proyek
```
pages/    Page Object      tests/   test case + conftest.py
utils/    config, health   app_uji/ aplikasi contoh
.github/workflows/         pipeline CI
```

## CI/CD
Workflow `ui-tests.yml` berjalan pada push dan pull request. Atur secrets di
Settings > Secrets and variables > Actions: `BASE_URL`, `TEST_USER`, `TEST_PASS`.

## Troubleshooting
- `ERR_CONNECTION_REFUSED`: aplikasi uji belum berjalan; jalankan server dan cek BASE_URL.
- `ModuleNotFoundError`: venv belum aktif atau dependensi belum terpasang.
- Aktivasi venv diblokir PowerShell: `Set-ExecutionPolicy -Scope Process Bypass`.

## Lisensi / Kontak
Proyek pembelajaran. Kontak: (isi email kampus).
