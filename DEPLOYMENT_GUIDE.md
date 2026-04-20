# Panduan Deployment ke Google App Engine

## Prasyarat
1. Google Cloud Account (gratis dengan $300 credit)
2. Folder project ini yang sudah berisi:
   - main.py (Flask application)
   - requirements.txt (dependencies)
   - app.yaml (GAE configuration)

## Langkah-langkah Deployment

### 1. Instalasi Google Cloud SDK
```bash
# macOS
brew install google-cloud-sdk
gcloud init
```

### 2. Login ke Google Cloud
```bash
gcloud auth login
gcloud config set project YOUR_PROJECT_ID
```

### 3. Verifikasi Aplikasi Lokal
```bash
# Buat virtual environment
python3 -m venv venv
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Jalankan aplikasi
python main.py
```
Buka browser: http://localhost:8080

### 4. Deploy ke Google App Engine
```bash
# Pastikan di dalam folder project
cd "Tugas 6  Cloud"

# Deploy aplikasi
gcloud app deploy

# Pilih region (gunakan asia-southeast2 untuk latency rendah)
# Konfirmasi dengan "Y"
```

### 5. Verifikasi Deployment
```bash
# Lihat URL aplikasi
gcloud app browse

# Lihat logs
gcloud app logs read --tail=20
```

## Konfigurasi Environment Variable di GAE

Untuk mengubah environment variable:

1. Edit file `app.yaml`:
```yaml
env_variables:
  APP_NAME: "Tugas PaaS Saya"
  DEBUG_MODE: "false"
```

2. Deploy ulang:
```bash
gcloud app deploy
```

## Monitoring & Logs

```bash
# Stream logs real-time
gcloud app logs read --tail=20 --follow

# Lihat error logs
gcloud app logs read --severity ERROR

# Akses dashboard
gcloud app describe
```

## Free Tier Information
- Google Cloud menyediakan $300 credit untuk 3 bulan pertama
- App Engine free tier: 28 instance hours/hari
- Bandwidth inbound: gratis
- Bandwidth outbound: 1 GB/bulan gratis

## Endpoints yang Tersedia
- `/` - Homepage dengan informasi environment variables
- `/health` - Health check endpoint
- `/api/env` - JSON response dengan environment variables

## Troubleshooting

### Error: PORT not found
Pastikan app mendengarkan port dari environment variable:
```python
port = int(os.environ.get('PORT', 8080))
```

### Error: Module not found
Pastikan requirements.txt memiliki semua dependencies:
```bash
pip freeze > requirements.txt
```

### Logs tidak tampil
```bash
gcloud app logs read --limit 50
```

## Tips Menghemat Biaya
1. Gunakan `min_instances: 1` untuk free tier
2. Tidak ada background tasks di free tier
3. Matikan instance saat tidak digunakan
4. Monitor quota di Cloud Console
