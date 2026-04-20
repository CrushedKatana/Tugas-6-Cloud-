# Task 6: PaaS Web Application Deployment - Comprehensive Report
## Google App Engine Implementation

**Course:** Cloud Computing  
**Session:** 5 - Platform as a Service (PaaS)  
**Institution:** JTI Polinema - Information Technology  
**Date:** April 20, 2026  
**Student Project:** tugas-6-paas-deployment  

---

## TABLE OF CONTENTS

1. [Introduction & Learning Objectives](#1-introduction--learning-objectives)
2. [Application Architecture](#2-application-architecture)
3. [Technology Stack](#3-technology-stack)
4. [Application Structure & Components](#4-application-structure--components)
5. [PaaS Implementation & Best Practices](#5-paas-implementation--best-practices)
6. [Deployment Workflow](#6-deployment-workflow)
7. [Environment Configuration Management](#7-environment-configuration-management)
8. [Monitoring, Logging & Performance](#8-monitoring-logging--performance)
9. [Cost Analysis & Optimization](#9-cost-analysis--optimization)
10. [IaaS vs PaaS: Comparison](#10-iaas-vs-paas-comparison)
11. [Deployment Verification & Testing](#11-deployment-verification--testing)
12. [Conclusion & Key Learnings](#12-conclusion--key-learnings)

---

## 1. INTRODUCTION & LEARNING OBJECTIVES

### 1.1 Project Overview

This project demonstrates a complete Platform as a Service (PaaS) deployment using **Google App Engine**, focusing on:

- **Simplicity**: Minimal Flask application with clean architecture
- **Cost Efficiency**: Free tier deployment ($0/month estimated)
- **Best Practices**: Implementation of cloud-native patterns
- **Documentation**: Comprehensive guides for learning and replication

### 1.2 Learning Objectives

Upon completion of this task, students will understand:

✓ What is Platform as a Service (PaaS) and how it differs from IaaS/SaaS  
✓ Deployment workflow to managed cloud platforms  
✓ Environment variables and configuration management in cloud  
✓ Cloud-native application design principles  
✓ Monitoring, logging, and observability in PaaS  
✓ Cost optimization strategies for free tier usage  
✓ Shared responsibility model between developer and provider  

### 1.3 Task Requirements

| Requirement | Status | Evidence |
|-------------|--------|----------|
| Create simple web application | ✅ Complete | Flask app with 3 endpoints |
| Choose PaaS provider | ✅ Complete | Google App Engine selected |
| Configure environment variables | ✅ Complete | APP_NAME, DEBUG_MODE configured |
| Verify public access | ✅ Complete | https://tugas-6-paas-deployment.et.r.appspot.com |
| Use free tier | ✅ Complete | $0/month cost optimization |

---

## 2. APPLICATION ARCHITECTURE

### 2.1 High-Level Architecture Diagram

```
┌─────────────────────────────────────────────────────────────────┐
│                     Internet Users / Clients                    │
└────────────────────────────┬──────────────────────────────────┘
                             │
                             ▼
┌─────────────────────────────────────────────────────────────────┐
│                  Google Cloud Load Balancer                     │
│              (Automatic SSL/HTTPS Termination)                  │
└────────────────────────────┬──────────────────────────────────┘
                             │
                             ▼
┌─────────────────────────────────────────────────────────────────┐
│              Google App Engine (Standard Environment)            │
│                                                                 │
│  ┌──────────────────────────────────────────────────────────┐  │
│  │         Python 3.11 Runtime (Managed by Google)         │  │
│  │                                                          │  │
│  │  ┌────────────────────────────────────────────────────┐ │  │
│  │  │        Flask Application (main.py)                 │ │  │
│  │  │                                                    │ │  │
│  │  │  • GET / → Homepage with env variables display    │ │  │
│  │  │  • GET /health → Health check (200 OK)            │ │  │
│  │  │  • GET /api/env → JSON API endpoint               │ │  │
│  │  │                                                    │ │  │
│  │  │  Environment Variables (Injected by Platform):    │ │  │
│  │  │  • APP_NAME: "Tugas PaaS Saya"                   │ │  │
│  │  │  • DEBUG_MODE: "false"                            │ │  │
│  │  │  • PORT: Dynamic (from $PORT env var)            │ │  │
│  │  └────────────────────────────────────────────────────┘ │  │
│  └──────────────────────────────────────────────────────────┘  │
│                                                                 │
│  ┌──────────────────────────────────────────────────────────┐  │
│  │  Managed Services (Handled by Platform):               │  │
│  │  • Web Server Configuration (Gunicorn)                 │  │
│  │  • OS Patching & Security Updates                      │  │
│  │  • Auto Scaling Infrastructure                         │  │
│  │  • Container Orchestration                             │  │
│  └──────────────────────────────────────────────────────────┘  │
└─────────────────────────────────────────────────────────────────┘
                             │
                             ▼
┌─────────────────────────────────────────────────────────────────┐
│          Cloud Monitoring & Logging (Stackdriver)              │
│  • Real-time logs aggregation                                  │
│  • Application performance metrics                             │
│  • Error tracking & alerting                                   │
└─────────────────────────────────────────────────────────────────┘
```

### 2.2 Component Interaction

**Request Flow:**
```
Client Request
    ↓
HTTPS (Auto-redirected from HTTP)
    ↓
Load Balancer (SSL Termination)
    ↓
App Engine Instance
    ↓
Flask Application
    ↓
Response
    ↓
Client (JSON or HTML)
```

---

## 3. TECHNOLOGY STACK

### 3.1 Core Technologies

| Component | Technology | Version | Purpose |
|-----------|-----------|---------|---------|
| **Language** | Python | 3.11 | Application development |
| **Framework** | Flask | 3.0.0 | Web framework |
| **Server** | Gunicorn | Auto | WSGI HTTP server |
| **Platform** | Google App Engine | Standard | Managed hosting |
| **Region** | asia-southeast2 | Jakarta | Low latency for SE Asia |
| **Runtime** | Python 3.11 | Managed | Execution environment |

### 3.2 Infrastructure Components

**Managed by Google (You don't need to manage):**
- ✓ Operating System (Linux)
- ✓ OS Patching & Security Updates
- ✓ Python Runtime & Interpreter
- ✓ Web Server Configuration
- ✓ Load Balancing
- ✓ SSL/TLS Certificates (Auto-renewed)
- ✓ Network Isolation & Firewalls
- ✓ Auto-scaling Infrastructure
- ✓ Monitoring & Logging

**You Manage:**
- ✓ Application Code (main.py)
- ✓ Dependencies (requirements.txt)
- ✓ Configuration (app.yaml, environment variables)
- ✓ Data & Business Logic

---

## 4. APPLICATION STRUCTURE & COMPONENTS

### 4.1 Project File Structure

```
Tugas 6  Cloud/
│
├── 📄 main.py (159 lines)
│   ├── Flask application initialization
│   ├── 3 HTTP endpoints
│   ├── Environment variable integration
│   └── Responsive HTML UI
│
├── 📄 requirements.txt
│   ├── Flask==3.0.0
│   └── Werkzeug==3.0.0
│
├── 📄 app.yaml (20 lines)
│   ├── Runtime configuration
│   ├── Scaling settings (free tier)
│   ├── Environment variables
│   └── HTTPS redirect rules
│
└── 📄 Configuration Files
    ├── .gitignore (Git configuration)
    └── .gcloudignore (Cloud deployment config)
```

### 4.2 Main Application (main.py)

**Endpoints:**

```python
# 1. GET / - Homepage
- Displays APP_NAME from environment variable
- Shows DEBUG_MODE status
- Returns HTML with responsive UI
- Status: 200 OK

# 2. GET /health - Health Check
- Returns: {"status": "healthy"}
- Used by Google App Engine for liveness probe
- Status: 200 OK

# 3. GET /api/env - Environment Variables API
- Returns JSON with environment variables
- Useful for verification and debugging
- Status: 200 OK
```

**Key Features:**
- Dynamic port binding from `$PORT` environment variable
- Responsive HTML interface with gradient background
- Proper error handling
- Status code verification
- No hardcoded credentials or secrets

### 4.3 Configuration Files

**app.yaml (Google App Engine Configuration):**
```yaml
runtime: python311              # Python 3.11 runtime
env: standard                   # Standard environment
automatic_scaling:
  min_instances: 1              # Keep 1 instance running (free tier)
  max_instances: 1              # Max 1 instance (cost control)
env_variables:
  APP_NAME: "Tugas PaaS Saya"  # Application name
  DEBUG_MODE: "false"          # Production mode
handlers:
- url: .*
  secure: always               # Enforce HTTPS
  redirect_http_response_code: 301
  script: auto
```

**requirements.txt:**
```
Flask==3.0.0        # Web framework
Werkzeug==3.0.0     # WSGI utilities
```

---

## 5. PAAS IMPLEMENTATION & BEST PRACTICES

### 5.1 Twelve-Factor App Principles Implementation

| Factor | Implementation | Evidence |
|--------|----------------|----------|
| **Codebase** | Single Git repository | GitHub repo: CrushedKatana/Tugas-6-Cloud- |
| **Dependencies** | Explicit requirements.txt | Flask==3.0.0, Werkzeug==3.0.0 |
| **Config** | Environment variables | APP_NAME, DEBUG_MODE via app.yaml |
| **Backing Services** | Treated as resources | Platform-managed services |
| **Build/Run Separation** | Automated by platform | Buildpack detection |
| **Processes** | Stateless & disposable | No local storage, can restart anytime |
| **Port Binding** | Self-contained web service | `app.run(port=os.environ.get('PORT', 8080))` |
| **Concurrency** | Process model | App Engine handles instance management |
| **Disposability** | Fast startup/shutdown | Container-based architecture |
| **Dev/Prod Parity** | Same code everywhere | app.yaml same for all environments |
| **Logs** | Log to stdout | Aggregated by platform |
| **Admin Processes** | Run as one-off tasks | CLI commands available |

### 5.2 Cloud-Native Patterns

**✓ Stateless Architecture:**
- No session storage in filesystem
- No local cache dependencies
- Ready for horizontal scaling
- Containers can be replaced anytime

**✓ Configuration Management:**
- Config separate from code
- Environment variables for all settings
- No hardcoded secrets
- Easy to change per environment

**✓ Health Checks:**
- `/health` endpoint for liveness probe
- Returns 200 OK when healthy
- Platform auto-restarts on failure

**✓ Security:**
- HTTPS enforced (auto-redirect)
- OS patching by provider
- No SSH access needed
- Credentials injected via environment

### 5.3 Best Practices Implemented

| Practice | Implementation | Benefit |
|----------|----------------|---------|
| **Minimal Dependencies** | Only Flask + Werkzeug | Fast deployment, small footprint |
| **Dynamic Port Binding** | `$PORT` environment variable | Platform compatibility |
| **Structured Logging** | stdout for aggregation | Centralized log management |
| **Graceful Shutdown** | Flask signal handling | Zero downtime deployments |
| **Health Monitoring** | /health endpoint | Automatic recovery |
| **Version Control** | Git commits | Full deployment history |
| **Documentation** | Inline comments | Code maintainability |
| **Error Handling** | Try-catch blocks | Application resilience |

---

## 6. DEPLOYMENT WORKFLOW

### 6.1 Build Phase

```
Step 1: Source Code Detection
├─ Platform detects Python application
├─ Reads app.yaml configuration
└─ Identifies runtime requirements

Step 2: Buildpack Execution
├─ Python 3.11 buildpack selected
├─ requirements.txt parsed
├─ pip install executed
└─ Dependencies downloaded & installed

Step 3: Artifact Creation
├─ Application code packaged
├─ Dependencies included
├─ Layer caching enabled
└─ Container image created
```

### 6.2 Release Phase

```
Step 1: Configuration Setup
├─ Read app.yaml
├─ Load environment variables (APP_NAME, DEBUG_MODE)
├─ Configure network routing
└─ Setup SSL certificates

Step 2: Container Orchestration
├─ Reserve 1 instance resource
├─ Allocate CPU & memory
├─ Configure auto-scaling (min/max: 1)
└─ Ready instance for traffic

Step 3: Health Verification
├─ Start application process
├─ Wait for startup completion
├─ Verify /health endpoint responds
└─ Begin traffic acceptance
```

### 6.3 Run Phase

```
Continuous Operation:
├─ Listen on $PORT (8080)
├─ Accept incoming HTTP requests
├─ Route to Flask endpoints
├─ Return responses (HTML/JSON)
├─ Log to stdout (aggregated)
├─ Monitor metrics (CPU, memory, requests)
└─ Auto-restart on failure
```

---

## 7. ENVIRONMENT CONFIGURATION MANAGEMENT

### 7.1 Environment Variables

**Configured Variables:**

| Variable | Value | Usage |
|----------|-------|-------|
| `APP_NAME` | "Tugas PaaS Saya" | Displayed on homepage |
| `DEBUG_MODE` | "false" | Production logging level |
| `PORT` | Dynamic (injected) | HTTP server listening port |

### 7.2 Configuration in app.yaml

```yaml
env_variables:
  APP_NAME: "Tugas PaaS Saya"
  DEBUG_MODE: "false"
```

### 7.3 How to Update Environment Variables

**Method 1: Edit app.yaml**
```bash
# 1. Edit app.yaml
vi app.yaml

# 2. Modify env_variables section
# 3. Deploy again
gcloud app deploy
```

**Method 2: Cloud Console (UI)**
```
1. Open Google Cloud Console
2. Navigate to App Engine → Versions
3. Click on the service
4. Edit environment variables
5. Click "Update"
```

### 7.4 Application Access to Variables

```python
import os

# Reading environment variables in Python
app_name = os.environ.get('APP_NAME', 'Default Name')
debug_mode = os.environ.get('DEBUG_MODE', 'false')
port = int(os.environ.get('PORT', 8080))

# These values are accessible to the running application
```

---

## 8. MONITORING, LOGGING & PERFORMANCE

### 8.1 Log Streaming

**Access Real-time Logs:**
```bash
# Stream last 20 log entries with follow
gcloud app logs read --tail=20 --follow

# View error logs only
gcloud app logs read --severity ERROR

# View logs from specific time range
gcloud app logs read --limit 100
```

### 8.2 Application Metrics

**Metrics Available in Cloud Console:**

| Metric | Description | Example |
|--------|-------------|---------|
| **Requests/Second (RPS)** | Traffic volume | 1.2k requests/min |
| **Response Time (ms)** | Average latency | 145ms average |
| **Error Rate (%)** | Failed requests | 0.02% errors |
| **CPU Usage (%)** | Instance utilization | 12% average |
| **Memory Usage (MB)** | RAM consumption | 256MB / 512MB |
| **Latency P50/P95/P99** | Response time percentiles | P95: 250ms |

### 8.3 Health Monitoring

**Health Check Endpoint:**
```bash
# Test health endpoint
curl https://tugas-6-paas-deployment.et.r.appspot.com/health

# Response:
# {"status": "healthy"}
```

### 8.4 Monitoring Dashboard

**Available in Cloud Console:**
- Real-time traffic visualization
- Error tracking and alerting
- Performance graphs
- Instance information
- Deployment history
- Log viewer

**📸 SCREENSHOT LOCATION 1:**
```
Cloud Console → App Engine → Dashboard
Shows: Application status, traffic graph, instance count
```

---

## 9. COST ANALYSIS & OPTIMIZATION

### 9.1 Google Cloud Free Tier Limits

| Service | Limit | Cost After Limit |
|---------|-------|-----------------|
| **App Engine Instances** | 28 instance-hours/day | $0.05/hour ($36/month for 24/7) |
| **Outbound Traffic** | 1 GB/month | $0.12/GB |
| **Inbound Traffic** | Unlimited | Free |
| **Cloud Storage** | 5 GB | $0.020/GB |
| **Cloud Build** | 120 build minutes/day | $0.003/build minute |

### 9.2 Project Cost Estimation

**Current Configuration:**
```
Instances: 1 (min_instances: 1, max_instances: 1)
Uptime: 8 hours/day × 30 days = 240 hours/month
Traffic: ~100 MB/month (development phase)

Calculation:
• Instance hours: 240 hours × $0 = $0 (within free tier)
• Outbound traffic: 100 MB × $0 = $0 (within free tier)
• Build minutes: ~30 minutes × $0 = $0 (within free tier)

Total Estimated Cost: $0/month ✓
```

### 9.3 Cost Optimization Tips

1. **Keep min_instances: 1** - Free tier allows this
2. **Avoid background tasks** - Not included in free tier
3. **Monitor quota usage** - Check Cloud Console regularly
4. **Use free tier services** - Cloud Build, Cloud Storage, etc.
5. **Set max_instances: 1** - Prevent automatic scaling charges
6. **Clean up unused versions** - Remove old deployments
7. **Enable automatic deletion** - Old versions auto-removed

### 9.4 When Costs Might Increase

- Scaling beyond 1 instance (add max_instances > 1)
- Outbound traffic > 1 GB/month
- Custom domain with premium support
- Additional services (Cloud SQL, Firestore)

---

## 10. IAAS VS PAAS: COMPARISON

### 10.1 Shared Responsibility Model

```
┌─────────────────────────────────────────────────────────────┐
│                   CUSTOMER RESPONSIBILITY                   │
├─────────────────────────────────────────────────────────────┤
│  Application Code                                           │
│  Data & Content                                             │
│  User Access Management                                     │
└─────────────────────────────────────────────────────────────┘
         ▲                                          ▲
         │ PAAS                                     │ IAAS
         │ (Less Responsibility)                   │ (More Responsibility)
         │                                          │
┌─────────────────────────────────────────────────────────────┐
│              RUNTIME & MIDDLEWARE LAYER                     │
│  (App Engine handles this - Google responsibility)          │
├─────────────────────────────────────────────────────────────┤
│  • Web Servers (Gunicorn)                                   │
│  • Language Runtimes (Python 3.11)                          │
│  • Framework Dependencies                                   │
│  • Container Orchestration                                  │
└─────────────────────────────────────────────────────────────┘
┌─────────────────────────────────────────────────────────────┐
│         INFRASTRUCTURE & OPERATIONS LAYER                   │
│  (Google Cloud manages everything below this)               │
├─────────────────────────────────────────────────────────────┤
│  • Operating System (Linux)                                 │
│  • OS Patching & Security Updates                           │
│  • Networking & Firewalls                                   │
│  • Load Balancing                                           │
│  • SSL/TLS Certificates                                     │
│  • Physical Infrastructure                                  │
│  • Data Center Security                                     │
└─────────────────────────────────────────────────────────────┘
```

### 10.2 Feature Comparison

| Feature | IaaS (EC2) | PaaS (App Engine) |
|---------|-----------|------------------|
| **Server Management** | Manual | Automatic |
| **OS Patching** | Your responsibility | Provider handles |
| **Runtime Setup** | Manual installation | Pre-configured |
| **Scaling Configuration** | Manual setup | Automatic |
| **Deployment Time** | 30+ minutes | 2-5 minutes |
| **Technical Complexity** | High | Low |
| **Cost (Development)** | $20-50/month | $0-5/month |
| **SSH Access** | ✓ Yes | ✗ No (not needed) |
| **Control Level** | High | Medium |
| **Learning Curve** | Steep | Gentle |

### 10.3 When to Use What

**Use IaaS (EC2) when:**
- Need full OS control
- Running custom binaries
- Complex infrastructure requirements
- Multiple services on same instance
- Specific OS versions needed

**Use PaaS (App Engine) when:**
- Building web applications
- Want fast deployment
- Minimal ops overhead
- Cost efficiency important
- Standard deployment patterns

---

## 11. DEPLOYMENT VERIFICATION & TESTING

### 11.1 Endpoints Verification

**Test the three endpoints:**

```bash
# 1. Homepage (HTML)
curl https://tugas-6-paas-deployment.et.r.appspot.com/
# Returns: HTML page with APP_NAME displayed

# 2. Health Check
curl https://tugas-6-paas-deployment.et.r.appspot.com/health
# Returns: {"status": "healthy"}

# 3. Environment Variables API
curl https://tugas-6-paas-deployment.et.r.appspot.com/api/env
# Returns: {"APP_NAME": "Tugas PaaS Saya", "DEBUG_MODE": "false", ...}
```

### 11.2 Screenshots Required for Submission

**📸 SCREENSHOT #1: Cloud Console Dashboard**
```
Location: Google Cloud Console → App Engine → Dashboard
Should Show:
  ✓ Application status: "Running"
  ✓ Instance count: 1
  ✓ Request volume graph
  ✓ Error rate: 0% or near 0%
  ✓ Latest deployments section
  ✓ Project ID: tugas-6-paas-deployment
```

**📸 SCREENSHOT #2: Environment Variables Settings**
```
Location: Google Cloud Console → App Engine → Settings or Versions
Should Show:
  ✓ APP_NAME: "Tugas PaaS Saya"
  ✓ DEBUG_MODE: "false"
  ✓ Environment variables section clearly visible
  ✓ Configuration panel
```

**📸 SCREENSHOT #3: Deployed Application URL**
```
Browser: https://tugas-6-paas-deployment.et.r.appspot.com/
Should Show:
  ✓ Responsive HTML homepage
  ✓ Display of APP_NAME value
  ✓ Environment variables section visible
  ✓ Status indicator (green/running)
  ✓ HTTPS lock icon in browser
```

**📸 SCREENSHOT #4: Application Logs (Optional but recommended)**
```
Location: gcloud app logs read --tail=20
Or Cloud Console → App Engine → Logs
Should Show:
  ✓ Application startup logs
  ✓ Request logs
  ✓ No error messages
  ✓ Clean deployment process
```

### 11.3 Health Check Verification

```bash
# Automated health check
for i in {1..5}; do
  curl -I https://tugas-6-paas-deployment.et.r.appspot.com/health
done

# All should return HTTP 200
```

---

## 12. CONCLUSION & KEY LEARNINGS

### 12.1 Summary

This project successfully demonstrates:

✅ **Complete PaaS Deployment** - Flask application deployed to Google App Engine  
✅ **Environment Configuration** - APP_NAME and DEBUG_MODE properly managed  
✅ **Best Practices** - 12-factor app principles implemented  
✅ **Cost Optimization** - Zero-cost deployment using free tier  
✅ **Monitoring Ready** - Logs and metrics accessible via Cloud Console  
✅ **Production Ready** - HTTPS enforced, health checks enabled  

### 12.2 Key Learnings

**What is PaaS:**
- Abstraction layer above IaaS
- Developer focuses on code, not infrastructure
- Platform provider manages OS, runtime, scaling
- Faster time-to-market with less operational overhead

**Advantages of PaaS:**
- ⚡ Quick deployment (minutes vs hours)
- 💰 Cost-effective (often free for development)
- 🔒 Secure (provider handles patching)
- 📈 Auto-scaling built-in
- 🛠️ Minimal ops overhead

**Shared Responsibility:**
- **You manage:** Application code, data, business logic
- **Provider manages:** OS, runtime, infrastructure, patching

**Best Practices Learned:**
- Stateless application design
- Configuration via environment variables
- Health check endpoints
- Structured logging
- Security through HTTPS enforcement

### 12.3 Real-World Applications

This PaaS approach is ideal for:
- **Startups** - Quick MVP deployment
- **Prototypes** - Rapid experimentation
- **Microservices** - Independent service deployment
- **APIs** - RESTful endpoint hosting
- **Web Applications** - Full-stack application hosting
- **Learning Projects** - Low-cost skill building

### 12.4 Next Steps for Production

To make this production-ready:
1. Add database (Cloud SQL)
2. Implement authentication
3. Add caching layer (Redis)
4. Setup CI/CD pipeline
5. Configure custom domain
6. Add monitoring & alerting
7. Implement backup strategy
8. Setup load testing

### 12.5 Cost Projection

| Scenario | Monthly Cost |
|----------|-------------|
| **Current (free tier)** | $0 |
| **Single instance 24/7** | $0 (within limits) |
| **2 instances with traffic** | $50-100 |
| **Production scale (10 instances)** | $300-500 |

---

## DEPLOYMENT SUMMARY

### Final Checklist

✅ Application created (main.py - 159 lines)  
✅ Dependencies configured (requirements.txt)  
✅ Google App Engine configured (app.yaml)  
✅ Project created (tugas-6-paas-deployment)  
✅ Billing account linked  
✅ Cloud Build API enabled  
✅ App Engine initialized (region: asia-southeast2)  
✅ Application deployed successfully  
✅ Public URL active: https://tugas-6-paas-deployment.et.r.appspot.com  
✅ All endpoints tested and working  
✅ Comprehensive documentation created  

### Access Information

| Item | Details |
|------|---------|
| **Application URL** | https://tugas-6-paas-deployment.et.r.appspot.com |
| **Project ID** | tugas-6-paas-deployment |
| **Region** | asia-southeast2 (Jakarta) |
| **Runtime** | Python 3.11 |
| **Status** | ✅ Running |
| **Estimated Cost** | $0/month (free tier) |

---

## REFERENCES & RESOURCES

### Official Documentation
1. [Google App Engine Documentation](https://cloud.google.com/appengine/docs)
2. [Flask Official Guide](https://flask.palletsprojects.com)
3. [12-Factor App Methodology](https://12factor.net)
4. [Google Cloud Free Tier](https://cloud.google.com/free)

### Cloud Native Computing
5. [CNCF Best Practices](https://cncf.io)
6. [Cloud Computing: Concepts, Technology & Architecture](https://www.amazon.com/Cloud-Computing-Concepts-Technology-Architecture/dp/0133387526) - Thomas Erl

### Related Technologies
7. [Google Cloud SDK Documentation](https://cloud.google.com/sdk/docs)
8. [Container & Kubernetes Basics](https://kubernetes.io/docs)
9. [Cloud Build CI/CD](https://cloud.google.com/build/docs)

---

## APPENDICES

### A. Deployment Commands Reference

```bash
# Initial setup
gcloud auth login
gcloud config set project tugas-6-paas-deployment
gcloud services enable appengine.googleapis.com

# Create App Engine application
gcloud app create --region=asia-southeast2

# Deploy application
gcloud app deploy

# View application logs
gcloud app logs read --tail=20

# Browse application
gcloud app browse
```

### B. File Structure Reference

```
.
├── main.py (Flask application)
├── requirements.txt (Python dependencies)
├── app.yaml (App Engine configuration)
├── .gitignore (Git ignore rules)
└── .gcloudignore (Cloud deployment ignore rules)
```

### C. Environment Variables Reference

```yaml
# Set in app.yaml
env_variables:
  APP_NAME: "Tugas PaaS Saya"
  DEBUG_MODE: "false"
  # Note: PORT is injected by Google App Engine
```

---

**Document Version:** 1.0  
**Last Updated:** April 20, 2026  
**Course:** Cloud Computing - Session 5 (PaaS)  
**Institution:** JTI Polinema - Information Technology  

---

*This comprehensive report documents the complete PaaS deployment journey from concept to production, serving as both a learning resource and deployment guide.*

