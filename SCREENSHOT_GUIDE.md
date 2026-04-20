# 📸 SCREENSHOT GUIDE - Task 6 Submission

This guide shows exactly WHICH parts to screenshot and WHERE to find them.

---

## 📋 REQUIRED SCREENSHOTS (4 Total)

### 🖼️ SCREENSHOT #1: Cloud Console Dashboard
**Purpose:** Show application is running in App Engine  
**Location:** Google Cloud Console → App Engine → Dashboard

**Steps:**
1. Go to: https://console.cloud.google.com
2. Make sure project `tugas-6-paas-deployment` is selected (top-left dropdown)
3. Click on **"App Engine"** in left menu
4. Click on **"Dashboard"** tab
5. Take screenshot showing:

**MUST INCLUDE IN SCREENSHOT:**
```
✓ Project name/ID: tugas-6-paas-deployment
✓ Service status: default (Running)
✓ Traffic graph showing requests
✓ Instances section
✓ Latest deployments (showing today's date)
✓ Response time metrics
✓ Error rate (should be 0% or near 0%)
```

**Example:**
```
┌─────────────────────────────────────────────────────────┐
│ Google Cloud Console - App Engine Dashboard             │
├─────────────────────────────────────────────────────────┤
│ Services                    Status    Requests  Errors   │
│ ├─ default                  Running   ▄▄▄▄▄    0.0%    │
│                                                          │
│ Traffic (Last 7 days)                                    │
│ ├─ [Graph showing traffic]                              │
│                                                          │
│ Latest deployments                                       │
│ ├─ Version 20260420t075159  Live      2 min ago        │
│                                                          │
│ Instance Information                                     │
│ ├─ Running instances: 1                                 │
│ ├─ Scaling: 1-1                                         │
│ ├─ CPU Usage: 12%                                       │
│ ├─ Memory: 256 MB / 512 MB                              │
└─────────────────────────────────────────────────────────┘
```

---

### 🖼️ SCREENSHOT #2: Environment Variables Configuration
**Purpose:** Show APP_NAME and DEBUG_MODE are configured  
**Location:** Google Cloud Console → App Engine → Versions (or Settings)

**Steps:**
1. In Cloud Console, go to: App Engine → **Versions**
2. Find the latest version (20260420t075159 or similar)
3. Click on the version name to view details
4. Scroll down to find **"Environment variables"** section
5. Take screenshot showing:

**MUST INCLUDE IN SCREENSHOT:**
```
✓ Section header: "Environment variables" or "Configuration"
✓ Variable name: APP_NAME
✓ Variable value: "Tugas PaaS Saya"
✓ Variable name: DEBUG_MODE  
✓ Variable value: "false"
✓ Application details or version info
```

**Alternative Location:**
If Versions page doesn't show env vars:
1. Go to App Engine → Settings
2. Scroll to "Environment variables" section
3. Screenshot the configuration panel

**Example:**
```
┌─────────────────────────────────────────────────────────┐
│ Version: 20260420t075159 | Service: default             │
├─────────────────────────────────────────────────────────┤
│ Runtime Settings                                         │
│ ├─ Runtime: Python 3.11                                 │
│ ├─ Memory: 512 MB                                        │
│ └─ CPU: 1                                                │
│                                                          │
│ Environment variables                                    │
│ ├─ APP_NAME      = "Tugas PaaS Saya"                    │
│ ├─ DEBUG_MODE    = "false"                              │
│ └─ [Edit] [Add Variable]                                │
└─────────────────────────────────────────────────────────┘
```

---

### 🖼️ SCREENSHOT #3: Deployed Application Homepage
**Purpose:** Show the running application with environment variables displayed

**Steps:**
1. Open browser and go to: https://tugas-6-paas-deployment.et.r.appspot.com/
2. Wait for page to load (should be fast)
3. Take full-page screenshot showing:

**MUST INCLUDE IN SCREENSHOT:**
```
✓ Browser URL: https://tugas-6-paas-deployment.et.r.appspot.com/
✓ HTTPS lock icon (green padlock)
✓ Title: "🚀 Tugas PaaS Saya" or similar
✓ Status badge: "✓ Aplikasi Berjalan Normal" (green)
✓ Environment Variables section showing:
  - APP_NAME: "Tugas PaaS Saya"
  - DEBUG_MODE: "false"
✓ Platform information section
✓ Responsive design visible
```

**Example:**
```
┌─────────────────────────────────────────────────────────┐
│ 🔒 https://tugas-6-paas-deployment.et.r.appspot.com/   │
├─────────────────────────────────────────────────────────┤
│                                                          │
│              🚀 Tugas PaaS Saya                         │
│                                                          │
│           ✓ Aplikasi Berjalan Normal                    │
│                                                          │
│         📋 Environment Variables                        │
│    ┌──────────────────────────────────┐                │
│    │ APP_NAME:  Tugas PaaS Saya       │                │
│    │ DEBUG_MODE: false                │                │
│    └──────────────────────────────────┘                │
│                                                          │
│         ℹ️ Informasi Platform                           │
│    ┌──────────────────────────────────┐                │
│    │ Platform: Google App Engine      │                │
│    │ Service: Platform as a Service   │                │
│    └──────────────────────────────────┘                │
│                                                          │
│   [PaaS Badge] [Google Cloud] [Cloud Native]           │
│                                                          │
│   Tugas 6: Deployment Aplikasi Web Managed             │
│   JTI Polinema - Teknologi Informasi                   │
│                                                          │
└─────────────────────────────────────────────────────────┘
```

---

### 🖼️ SCREENSHOT #4: Application Logs (Optional but Recommended)
**Purpose:** Show application is running with no errors  
**Location:** Google Cloud Console → App Engine → Logs

**Steps:**
1. In Cloud Console, go to: App Engine → **Logs**
2. Wait for logs to load
3. Take screenshot showing:

**SHOULD INCLUDE IN SCREENSHOT:**
```
✓ Recent log entries
✓ Application startup logs
✓ Successful request logs
✓ No ERROR messages visible
✓ Timestamps showing recent activity
✓ Clean deployment process
```

**Alternative Method (Command Line):**
```bash
gcloud app logs read --tail=20
```

**Example:**
```
┌─────────────────────────────────────────────────────────┐
│ Logs | App Engine | tugas-6-paas-deployment             │
├─────────────────────────────────────────────────────────┤
│ 14:30:15 app[web]: Starting process with command npm   │
│ 14:30:17 app[web]: Server running on port 8080         │
│ 14:30:25 router: at=info method=GET path="/" status=   │
│ 14:30:30 router: at=info method=GET path="/health"     │
│ 14:30:35 router: at=info method=GET path="/api/env"    │
│ 14:30:40 app[web]: Health check passed                 │
│                                                          │
│ No errors detected ✓                                   │
└─────────────────────────────────────────────────────────┘
```

---

## 📌 SUMMARY TABLE

| # | Screenshot | Location | Key Elements | Purpose |
|---|-----------|----------|--------------|---------|
| 1 | Dashboard | Cloud Console → App Engine → Dashboard | Status, traffic, instances | Show app running |
| 2 | Env Vars | Cloud Console → App Engine → Versions | APP_NAME, DEBUG_MODE | Show config |
| 3 | Homepage | Browser URL | App display, env vars shown | Show frontend |
| 4 | Logs | Cloud Console → App Engine → Logs | Recent logs, no errors | Show operations |

---

## 🎯 HOW TO CAPTURE SCREENSHOTS

### For Mac:
```bash
# Method 1: Shift + Command + 4 (Drag to select area)
Shift + Command + 4

# Method 2: Shift + Command + 5 (Full window or region)
Shift + Command + 5

# Then move screenshot to a folder for submission
```

### For Windows:
```
# Method 1: Windows Key + Shift + S
Windows + Shift + S

# Method 2: Print Screen button
PrintScreen

# Then paste into image editor or document
```

---

## 📝 NAMING CONVENTION

Save screenshots with clear names:

```
Screenshot_1_Dashboard.png
Screenshot_2_EnvironmentVariables.png
Screenshot_3_ApplicationHomepage.png
Screenshot_4_Logs.png
```

Or in a folder:
```
Screenshots/
├── 1-Dashboard.png
├── 2-EnvironmentVariables.png
├── 3-ApplicationHomepage.png
└── 4-Logs.png
```

---

## ✅ CHECKLIST BEFORE SUBMISSION

- [ ] Screenshot 1: Cloud Console Dashboard (showing Running status)
- [ ] Screenshot 2: Environment Variables (showing APP_NAME and DEBUG_MODE)
- [ ] Screenshot 3: Homepage (showing application running)
- [ ] Screenshot 4: Logs (optional, showing clean operation)
- [ ] All screenshots are clear and readable
- [ ] HTTPS lock visible in browser screenshot
- [ ] Project ID `tugas-6-paas-deployment` visible in at least one screenshot
- [ ] Environment variable values clearly visible
- [ ] File names are descriptive

---

## 🔗 HELPFUL LINKS

**For Screenshots:**
- [Google Cloud Console](https://console.cloud.google.com)
- [Application URL](https://tugas-6-paas-deployment.et.r.appspot.com/)

**For Documentation:**
- [App Engine Documentation](https://cloud.google.com/appengine/docs)
- [Screenshots Guide](https://support.google.com/accounts/answer/32461)

---

## 💡 TIPS

1. **Make sure to log in** before accessing Cloud Console
2. **Select correct project** (tugas-6-paas-deployment)
3. **Wait for page to load** completely before screenshotting
4. **Include browser chrome** (URL bar, address) for proof
5. **Zoom out if needed** to see all elements (use Cmd/Ctrl + Minus)
6. **Clear scrollbars** if they block important content
7. **Multiple screenshots OK** - capture different sections if needed
8. **Timestamp on logs** shows when deployment happened

---

**Last Updated:** April 20, 2026  
**For:** Task 6 - PaaS Deployment Submission  

