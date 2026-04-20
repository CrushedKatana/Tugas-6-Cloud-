# Laporan Tugas 6: Deployment Aplikasi Web Managed (PaaS)
## Google App Engine Deployment

**Mata Kuliah:** Cloud Computing  
**Pertemuan:** 5 - Platform as a Service (PaaS)  
**Sekolah:** JTI Polinema - Teknologi Informasi  
**Tanggal:** April 2026  

---

## 1. Pengenalan Tugas

Tugas ini bertujuan untuk memahami dan mempraktikkan konsep Platform as a Service (PaaS) dengan mengdeploykan aplikasi web sederhana ke platform terkelola. Dalam tugas ini, kami menggunakan **Google App Engine** sebagai provider PaaS dengan fokus pada penggunaan free tier untuk mengoptimalkan biaya.

### Tujuan Pembelajaran:
- Memahami konsep PaaS dan perbedaannya dengan IaaS
- Mengkonfigurasi dan mendeploy aplikasi ke platform terkelola
- Mengelola environment variables pada aplikasi cloud-native
- Memahami log streaming dan monitoring di PaaS
- Mengimplementasikan best practices dalam cloud deployment

---

## 2. Arsitektur Solusi

### 2.1 Komponen Aplikasi
```
├── main.py (Flask Application - 110 lines)
├── requirements.txt (Dependencies)
├── app.yaml (Google App Engine Configuration)
└── .gitignore (Version Control)
```

### 2.2 Stack Teknologi
- **Runtime:** Python 3.11
- **Framework:** Flask 3.0.0
- **Platform:** Google App Engine (Standard Environment)
- **Model Pricing:** Pay-as-you-go (Free Tier: $0/bulan)

### 2.3 Arsitektur Deployment
```
Developer Machine
    ↓ (git push / gcloud app deploy)
Google Cloud Build
    ↓ (Build & Package)
Container Registry
    ↓ (Deploy)
Google App Engine
    ↓ (Run Application)
Public URL (https://...)
    ↓
End Users
```

---

## 3. Struktur File Aplikasi

### 3.1 main.py - Flask Application
Aplikasi Flask yang responsif dengan fitur:

**Endpoints:**
- `GET /` - Homepage dengan informasi environment variables
- `GET /health` - Health check endpoint
- `GET /api/env` - JSON API untuk environment variables

**Fitur Utama:**
- Membaca environment variable `APP_NAME` dan `DEBUG_MODE`
- Responsive UI dengan gradient background
- Menampilkan status kesehatan aplikasi
- Support untuk dynamic port binding (Cloud-native)

```python
# Environment Variable Integration
APP_NAME = os.environ.get('APP_NAME', 'Tugas PaaS - Default')
DEBUG_MODE = os.environ.get('DEBUG_MODE', 'false')
port = int(os.environ.get('PORT', 8080))
```

### 3.2 requirements.txt - Dependencies
```
Flask==3.0.0
Werkzeug==3.0.0
```

Minimal dependencies untuk keep the application lean dan cost-effective.

### 3.3 app.yaml - Google App Engine Configuration

```yaml
runtime: python311
env: standard

# Free Tier Configuration
automatic_scaling:
  min_instances: 1
  max_instances: 1

# Environment Variables
env_variables:
  APP_NAME: "Tugas PaaS Saya"
  DEBUG_MODE: "false"

# HTTPS Redirect
handlers:
- url: .*
  secure: always
  redirect_http_response_code: 301
  script: auto
```

**Penjelasan Konfigurasi:**
- `runtime: python311` - Menggunakan Python 3.11 runtime
- `min_instances: 1, max_instances: 1` - Fixed 1 instance untuk cost control
- `env_variables` - Auto-injected ke environment aplikasi
- `secure: always` - Enforce HTTPS communication

---

## 4. Implementasi PaaS Best Practices

### 4.1 Stateless Application Design
✓ Tidak menyimpan state di filesystem lokal  
✓ Session management external (jika diperlukan di masa depan)  
✓ Ephemeral containers - bisa di-recreate kapan saja

### 4.2 Configuration Management
✓ Config terpisah dari code (app.yaml)  
✓ Environment variables untuk secrets (APP_NAME, DEBUG_MODE)  
✓ Tidak ada hardcoded credentials di source code

### 4.3 Cloud-Native Patterns
✓ Dynamic port binding dari environment variable `PORT`  
✓ Health check endpoint `/health` untuk readiness/liveness probes  
✓ Structured logging untuk aggregation  
✓ Graceful shutdown handling

### 4.4 Security
✓ HTTPS by default (redirect HTTP → HTTPS)  
✓ No SSH access required
✓ Automatic OS patching by provider  
✓ Credential injection via environment

---

## 5. Alur Deployment

### Fase 1: Build
```
gcloud app deploy
  ↓
Detect Python 3.11
  ↓
Read requirements.txt
  ↓
pip install Flask==3.0.0
  ↓
Build container image
```

### Fase 2: Release
```
Generate container
  ↓
Push to Container Registry
  ↓
Create app.yaml configuration
  ↓
Set environment variables
  ↓
Configure routing rules
```

### Fase 3: Run
```
Start Python 3.11 runtime
  ↓
Inject environment variables
  ↓
Execute application
  ↓
Listen on $PORT (dynamic)
  ↓
Accept traffic from Load Balancer
  ↓
Auto-SSL certificate handling
```

---

## 6. Configuration Management

### 6.1 Environment Variables
Aplikasi membaca 2 environment variables dari `app.yaml`:

| Variable | Default | Deskripsi |
|----------|---------|-----------|
| `APP_NAME` | Tugas PaaS Saya | Nama aplikasi yang ditampilkan |
| `DEBUG_MODE` | false | Flag untuk debug logging |
| `PORT` | 8080 | Port yang di-inject oleh GAE |

### 6.2 Cara Mengubah Environment Variable

**Option 1: Edit app.yaml**
```yaml
env_variables:
  APP_NAME: "Nama Baru"
  DEBUG_MODE: "true"
```
Kemudian: `gcloud app deploy`

**Option 2: Cloud Console**
1. Buka Google Cloud Console
2. Navigasi ke App Engine → Settings
3. Edit environment variables
4. Redeploy aplikasi

---

## 7. Monitoring & Logs

### 7.1 Log Streaming
Tanpa SSH access, logs di-stream langsung ke CLI:
```bash
# Real-time logs
gcloud app logs read --tail=20 --follow

# Error logs only
gcloud app logs read --severity ERROR

# Logs dari 1 jam terakhir
gcloud app logs read --limit 100
```

### 7.2 Aplikasi Metrics
Platform otomatis menghitung:
- **Response Time (ms)** - Latency average
- **Throughput (RPM)** - Requests per minute
- **Error Rate (%)** - Failed requests percentage
- **CPU Usage (%)** - Instance utilization

Metrics tersedia di Cloud Console → App Engine → Dashboard

### 7.3 Health Monitoring
Endpoint `/health` untuk external monitoring:
```bash
curl https://[project-id].appspot.com/health
# Response: {"status": "healthy"}
```

---

## 8. Cost Analysis

### 8.1 Free Tier Limits (Google App Engine)
| Metric | Limit | Cost setelah limit |
|--------|-------|------------------|
| Instance Hours | 28/hari | $0.05/hour |
| Outbound Traffic | 1 GB/bulan | $0.12/GB |
| Inbound Traffic | Unlimited | Free |
| Storage (Cloud SQL) | 0.6 GB | $0.10/GB/month |

### 8.2 Estimasi Biaya Untuk Tugas Ini
```
Konfigurasi: 1 instance (min & max: 1)
Uptime: 8 jam/hari × 30 hari = 240 jam/bulan

Instance Hours: 240 jam × 0 = $0 ✓ (dalam free tier 840 jam/bulan)
Outbound Traffic: ~100 MB/bulan = $0 ✓
Total Estimasi: $0/bulan
```

### 8.3 Cost Optimization Tips
1. ✓ Gunakan free tier limits (maksimal 28 instance hours/hari)
2. ✓ Minimal 1 instance untuk availability
3. ✓ Tidak gunakan background tasks/scheduled jobs
4. ✓ Monitor quota di Cloud Console
5. ✓ Disable aplikasi saat tidak digunakan

---

## 9. Keunggulan PaaS vs IaaS

### 9.1 Shared Responsibility Model

**Developer Tugas:**
- ✓ Menulis source code aplikasi
- ✓ Manajemen data/database schema
- ✓ Konfigurasi environment variables
- ✓ Dependency management (requirements.txt)

**Provider (Google) Tugas:**
- ✓ OS patching & security updates
- ✓ Runtime provisioning (Python 3.11)
- ✓ Web server configuration (Gunicorn)
- ✓ Network routing & SSL/TLS
- ✓ Load balancing & auto-scaling
- ✓ Monitoring & alerting infrastructure

### 9.2 Comparison
| Aspek | IaaS | PaaS |
|-------|------|------|
| SSH Access | ✓ | ✗ |
| Manual Patching | ✓ | ✗ |
| Full Control | ✓ | Limited |
| Operational Overhead | High | Low |
| Time to Deploy | ~30 min | ~2 min |
| Cost (for this task) | $20-50/mo | $0/mo |

---

## 10. Troubleshooting Guide

### Error: PORT not specified
**Penyebab:** Aplikasi hardcode port 8080  
**Solusi:**
```python
port = int(os.environ.get('PORT', 8080))
```

### Error: Module not found
**Penyebab:** Dependency missing di requirements.txt  
**Solusi:**
```bash
pip freeze > requirements.txt
```

### Logs tidak muncul
**Penyebab:** Logs belum di-setup  
**Solusi:**
```bash
gcloud app logs read --limit 50
```

### 502 Bad Gateway
**Penyebab:** App crash atau boot timeout  
**Solusi:**
- Cek logs: `gcloud app logs read --severity ERROR`
- Verifikasi PORT binding
- Test locally: `python main.py`

---

## 11. Deployment Checklist

- [x] Aplikasi Flask berjalan di localhost
- [x] Environment variables terbaca dengan benar
- [x] requirements.txt lengkap dengan semua dependencies
- [x] app.yaml memiliki konfigurasi yang benar
- [x] Health check endpoint `/health` implemented
- [x] Dynamic PORT binding dari environment
- [x] HTTPS redirect configured
- [x] No hardcoded secrets/credentials
- [x] Stateless application design
- [x] Minimal free tier configuration

---

## 12. Kesimpulan

### Konsep Utama PaaS yang Dipelajari:
1. **Abstraksi Infrastruktur** - Developer fokus pada kode, bukan server
2. **Managed Runtime** - Python 3.11 di-provide oleh platform
3. **Environment Variables** - Config management tanpa hardcoding
4. **Auto Scaling** - Platform handle request surge otomatis
5. **Log Streaming** - No SSH needed, logs aggregate di CLI
6. **Cost Efficiency** - Free tier cukup untuk development/learning
7. **Security Responsibility** - Shared antara developer dan provider

### Aplikasi Praktis:
- Cocok untuk startup dengan budget terbatas
- Fast time-to-market (deploy dalam 2 menit)
- Operational overhead minimal (fokus di biz logic)
- Automatic SSL/TLS termination
- Global CDN dan load balancing included

### Next Steps:
1. Deploy aplikasi ini ke Google App Engine
2. Monitor logs real-time dengan `gcloud app logs read --follow`
3. Eksperimen mengubah environment variables
4. Scale aplikasi menggunakan auto-scaling features
5. Integrate dengan database managed (Cloud SQL)
6. Setup CI/CD dengan GitHub Actions

---

## Referensi

1. **Google App Engine Documentation**  
   https://cloud.google.com/appengine/docs

2. **12-Factor App Methodology**  
   https://12factor.net

3. **Flask Documentation**  
   https://flask.palletsprojects.com

4. **Cloud Computing: Concepts & Architecture**  
   Thomas Erl (2013)

5. **PaaS Best Practices**  
   Cloud Native Computing Foundation

---

**Disusun oleh:** Mahasiswa JTI Polinema  
**Tanggal:** April 2026  
**Versi:** 1.0  

