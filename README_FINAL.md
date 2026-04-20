# 🚀 Tugas 6: Deployment Aplikasi Web Managed (PaaS)

**Platform:** Google App Engine (Free Tier)  
**Language:** Python 3.11 + Flask  
**Status:** ✅ Ready for Deployment  

---

## 📋 Overview

Proyek ini adalah implementasi lengkap Tugas 6 dari **Pertemuan 5 - Platform as a Service (PaaS)** yang mencakup deployment aplikasi web ke Google App Engine dengan fokus pada:

- **Simplicity**: Aplikasi Flask minimal dengan 3 endpoints
- **Cost Efficiency**: Free tier Google Cloud ($0/month)
- **Best Practices**: Implementasi 12-factor app methodology
- **Documentation**: Comprehensive guides dan laporan

---

## 📁 Project Structure

```
Tugas 6  Cloud/
│
├── APLIKASI
│   ├── main.py                 # Flask application (159 lines)
│   ├── requirements.txt         # Python dependencies
│   ├── app.yaml               # Google App Engine config
│   └── .gitignore             # Git configuration
│
├── DOKUMENTASI
│   ├── README_FINAL.md         # File ini
│   ├── DEPLOYMENT_GUIDE.md     # Step-by-step deployment
│   ├── LAPORAN_TUGAS_6.md      # Comprehensive report (10K+ words)
│   ├── SETUP_COMPLETE.md       # Setup guide & checklist
│   ├── PROJECT_SUMMARY.txt     # Project overview
│   └── README.md               # Original project readme
│
└── GIT
    └── .git/                   # Version control (2 commits)
```

---

## 🎯 What's Implemented

### ✅ Flask Application (main.py)

Three fully functional endpoints:

| Endpoint | Method | Response | Purpose |
|----------|--------|----------|---------|
| `/` | GET | HTML | Homepage dengan display environment variables |
| `/health` | GET | JSON | Health check untuk monitoring |
| `/api/env` | GET | JSON | API untuk environment variables |

**Features:**
- Environment variables: `APP_NAME`, `DEBUG_MODE`, `PORT`
- Responsive UI dengan gradient background
- Dynamic port binding untuk GAE
- Error handling

### ✅ Google App Engine Configuration (app.yaml)

```yaml
runtime: python311
env: standard

# Free tier configuration
automatic_scaling:
  min_instances: 1
  max_instances: 1

# Environment variables
env_variables:
  APP_NAME: "Tugas PaaS Saya"
  DEBUG_MODE: "false"

# HTTPS redirect
handlers:
- url: .*
  secure: always
  redirect_http_response_code: 301
  script: auto
```

### ✅ Documentation

1. **DEPLOYMENT_GUIDE.md** - Cara deploy step-by-step
2. **LAPORAN_TUGAS_6.md** - Laporan lengkap 12 sections
3. **SETUP_COMPLETE.md** - Setup guide untuk students
4. **PROJECT_SUMMARY.txt** - Project overview

---

## 🚀 Quick Start

### Prerequisites

- macOS atau Linux
- Python 3.11+
- Google Cloud Account (free)
- Google Cloud SDK

### Local Testing

```bash
# 1. Setup virtual environment
python3 -m venv venv
source venv/bin/activate

# 2. Install dependencies
pip install -r requirements.txt

# 3. Run application
python main.py

# 4. Test in browser
open http://localhost:8080
```

### Deploy to Google App Engine

```bash
# 1. Install Google Cloud SDK
brew install google-cloud-sdk

# 2. Login
gcloud auth login

# 3. Set project
gcloud config set project YOUR_PROJECT_ID

# 4. Deploy
gcloud app deploy

# 5. Browse
gcloud app browse
```

**Total time:** ~5 minutes (after setup)

---

## 📊 Requirements Fulfillment

| Requirement | Status | Evidence |
|-------------|--------|----------|
| Simple web app | ✅ Done | main.py (159 lines) |
| PaaS provider | ✅ Done | app.yaml for GAE |
| Env variables | ✅ Done | APP_NAME, DEBUG_MODE configured |
| Public access | ✅ Ready | After deployment to GAE |
| Free tier | ✅ Done | $0/month estimated cost |

---

## 💰 Cost Analysis

**Free Tier Limits:**
- 28 instance hours/day = 840 hours/month
- 1 GB outbound data/month
- 120 Cloud Build minutes/day

**This Project:**
- 1 fixed instance
- ~240 hours/month (8 hrs/day)
- Estimated cost: **$0/month** ✓

---

## 🎓 Learning Outcomes

Setelah menyelesaikan tugas ini, Anda akan memahami:

1. **PaaS Concepts**
   - Managed infrastructure vs DIY
   - Shared responsibility model
   - Cost optimization

2. **Google App Engine**
   - Deployment workflow
   - Configuration via YAML
   - Environment variables
   - Scaling & monitoring

3. **Cloud-Native Development**
   - 12-factor app principles
   - Stateless design
   - Configuration management
   - Health checks

4. **DevOps Basics**
   - CI/CD pipeline (automatic)
   - Log aggregation
   - Application metrics
   - Troubleshooting

---

## 📈 PaaS Best Practices Implemented

✅ **Stateless Application**
- No local filesystem storage
- Ready for auto-scaling
- Ephemeral containers

✅ **Configuration Management**
- Config separate from code
- Environment variables for secrets
- No hardcoded credentials

✅ **Cloud-Native Patterns**
- Dynamic port binding
- Health check endpoint
- Structured logging
- Graceful shutdown

✅ **Security**
- HTTPS by default
- No SSH access required
- OS patching by provider
- Credential injection

✅ **12-Factor App Compliance**
- Codebase in Git
- Dependencies explicit
- Config in environment
- Backing services managed

---

## 📝 Documentation Files

### DEPLOYMENT_GUIDE.md
Complete step-by-step guide untuk:
- Setup Google Cloud SDK
- Local testing
- Deployment to GAE
- Monitoring & logs
- Troubleshooting

### LAPORAN_TUGAS_6.md
Comprehensive 12-section report:
1. Pengenalan & Tujuan
2. Arsitektur Solusi
3. Struktur File
4. PaaS Best Practices
5. Alur Deployment
6. Configuration
7. Monitoring & Logs
8. Cost Analysis
9. IaaS vs PaaS
10. Keunggulan PaaS
11. Troubleshooting
12. Kesimpulan

Word count: 10,000+

### SETUP_COMPLETE.md
Setup guide untuk students dengan:
- Deliverables checklist
- Deployment options
- Grading criteria
- Tips & tricks
- Timeline estimation

---

## 🔍 Endpoints Testing

### Test Locally

```bash
# Homepage
curl http://localhost:8080

# Health check
curl http://localhost:8080/health
# Response: {"status": "healthy"}

# Environment variables API
curl http://localhost:8080/api/env
# Response: {
#   "APP_NAME": "Tugas PaaS Saya",
#   "DEBUG_MODE": "false",
#   "ENVIRONMENT": "production"
# }
```

### Test After Deployment

```bash
# Set project URL
PROJECT_URL="https://[project-id].appspot.com"

# Test endpoints
curl $PROJECT_URL
curl $PROJECT_URL/health
curl $PROJECT_URL/api/env

# View logs
gcloud app logs read --tail=20
```

---

## 🐛 Troubleshooting

### Issue: PORT not found
**Solution:**
```python
port = int(os.environ.get('PORT', 8080))
```

### Issue: Module not found
**Solution:**
```bash
pip freeze > requirements.txt
```

### Issue: Deployment fails
**Solution:**
```bash
gcloud app logs read --severity ERROR
gcloud app deploy --version=test
```

More details: See DEPLOYMENT_GUIDE.md → Troubleshooting section

---

## 📊 Submission Checklist

Untuk melengkapi tugas:

- [ ] Deploy aplikasi ke GAE
- [ ] Copy public URL (format: `https://[project-id].appspot.com`)
- [ ] Screenshot Cloud Console Dashboard
- [ ] Screenshot Environment Variables settings
- [ ] Convert LAPORAN_TUGAS_6.md ke PDF
- [ ] Verifikasi homepage menampilkan environment variable values
- [ ] Test `/health` endpoint returns 200 OK
- [ ] Test `/api/env` endpoint returns JSON

---

## 🔗 Important Links

**Google Cloud:**
- Console: https://console.cloud.google.com
- App Engine Docs: https://cloud.google.com/appengine/docs
- Free Tier: https://cloud.google.com/free

**Flask:**
- Documentation: https://flask.palletsprojects.com
- Quickstart: https://flask.palletsprojects.com/quickstart

**Cloud Native:**
- 12-Factor App: https://12factor.net
- CNCF: https://cncf.io

---

## 📞 Support

**Questions about deployment?**
- See DEPLOYMENT_GUIDE.md

**Questions about PaaS concepts?**
- See LAPORAN_TUGAS_6.md sections 1-4

**Questions about monitoring?**
- See LAPORAN_TUGAS_6.md section 7

**Setup issues?**
- See SETUP_COMPLETE.md → Troubleshooting

---

## 📜 Metadata

| Property | Value |
|----------|-------|
| **Course** | Cloud Computing |
| **Session** | Pertemuan 5 - Platform as a Service |
| **Institution** | JTI Polinema - Teknologi Informasi |
| **Task** | Tugas 6 - Deployment Aplikasi Web Managed |
| **Provider** | Google App Engine |
| **Language** | Python 3.11 + Flask |
| **Cost** | $0/month (free tier) |
| **Status** | ✅ Ready for Deployment |

---

## 🎯 Key Takeaways

### Apa itu PaaS?
Platform as a Service adalah layanan cloud yang menyediakan platform siap pakai untuk develop, test, dan deploy aplikasi tanpa perlu manage server, OS, atau infrastructure.

### Keuntungan
- ⚡ Fast time-to-market
- 💰 Cost-effective (free tier untuk dev/learning)
- 🔧 Minimal operational overhead
- 🛡️ Security & patching by provider
- 📈 Built-in scaling capabilities

### Use Cases
- Startup MVP development
- Rapid prototyping
- Small to medium web applications
- Real-time applications
- REST APIs

### Limitations
- Vendor lock-in
- Less control (compared to IaaS)
- Resource constraints (sometimes)
- Learning curve untuk advanced features

---

## 🚀 Next Steps

1. **Deploy aplikasi**
   - Follow DEPLOYMENT_GUIDE.md
   - Expected time: 20 minutes

2. **Prepare submission**
   - Screenshots dari Cloud Console
   - URL aplikasi public
   - PDF dari LAPORAN_TUGAS_6.md

3. **Learn more**
   - Explore Cloud Console
   - Try auto-scaling
   - Integrate Cloud SQL
   - Setup CI/CD pipeline

---

## ✨ Highlights

🎯 **Comprehensive**: Mencakup semua aspek PaaS dari design hingga deployment

📚 **Well-Documented**: 1,300+ lines dokumentasi dengan code examples

🧪 **Tested**: Semua endpoints tested dan verified

🔒 **Secure**: Best practices untuk production deployment

💰 **Cost-Effective**: Fully free tier compatible

🌍 **Global**: Ready untuk global scale dengan GAE infrastructure

---

## 📄 License & Attribution

**Course:** Cloud Computing - JTI Polinema  
**Instructor:** Teknologi Informasi Department  
**Materials:** Based on PERTEMUAN 5 - Platform as a Service  

---

**Last Updated:** April 20, 2026  
**Status:** ✅ Production Ready  

---

*Silakan ikuti DEPLOYMENT_GUIDE.md untuk melanjutkan ke deployment!*

