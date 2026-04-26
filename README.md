# Tugas 6 - Deployment Aplikasi Web Managed

Proyek ini berisi aplikasi web sederhana berbasis Node.js + Express untuk kebutuhan praktikum PaaS.

## Fitur

- Route publik `/`
- Route health check `/health`
- Membaca environment variable `APP_NAME`
- Siap dijalankan di platform PaaS (Render, Railway, Heroku-style)

## Menjalankan Lokal

1. Install dependency:

   ```bash
   npm install
   ```

2. Jalankan aplikasi:

   ```bash
   APP_NAME="Tugas PaaS Saya" npm start
   ```

3. Verifikasi endpoint:

   - http://localhost:3000/
   - http://localhost:3000/health

## Deployment (contoh: Render)

1. Push proyek ke GitHub.
2. Buat Web Service baru dari repository ini.
3. Gunakan pengaturan:
   - Build Command: `npm install`
   - Start Command: `npm start`
4. Tambahkan Environment Variable:
   - `APP_NAME` = `Tugas PaaS Saya`
5. Deploy dan catat URL publik.

## Deliverables

Isi folder `docs` sesuai hasil deployment:

- `report.md` (laporan singkat)
- screenshot dashboard PaaS
- screenshot konfigurasi environment variable
