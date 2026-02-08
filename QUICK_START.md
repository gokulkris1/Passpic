# PASSPIC - QUICK START (Ship Today)

## 🚀 30-Minute Deployment Path

### Step 1: Deploy Backend (10 mins)

```bash
# 1. Go to https://railway.app (sign up free)
# 2. New Project → Deploy from GitHub or Empty Project
# 3. Upload the /backend folder
# 4. Railway auto-detects Python
# 5. Set start command: uvicorn main:app --host 0.0.0.0 --port $PORT
# 6. Wait 2-3 minutes
# 7. Copy your URL: https://passpic-production-XXXXX.up.railway.app
```

### Step 2: Update App with Backend URL (2 mins)

```bash
# Edit: app/lib/services/api_service.dart
# Replace baseUrl with your Railway URL
static const String baseUrl = 'https://YOUR-RAILWAY-URL-HERE.up.railway.app';
```

### Step 3: Build APK (5 mins)

```bash
cd app

# Get dependencies
flutter pub get

# Build release APK
flutter build apk --release

# APK location: build/app/outputs/flutter-apk/app-release.apk
```

### Step 4: Test Locally (10 mins)

```bash
# Install on connected Android device
flutter install

# Test:
# ✓ Take photo
# ✓ Select preset
# ✓ Wait for processing
# ✓ Verify preview shows
# ✓ Check compliance checklist
```

### Step 5: Submit to Play Store (3 mins setup, then wait for approval)

1. **Create Play Console account**: https://play.google.com/console ($25 one-time)
2. **Create app** → Upload APK/AAB
3. **Add in-app products** (copy product IDs from payment_service.dart)
4. **Privacy policy**: Host the one in play-store-assets/
5. **Store listing**: Copy from play-store-assets/description.md
6. **Submit for review**

---

## 🎯 Minimum Viable Launch

### What You MUST Have:
✅ Backend deployed and responding
✅ App builds and installs
✅ Can take photo → process → preview → download
✅ Privacy policy URL (use GitHub Pages if needed)
✅ 2+ screenshots for Play Store

### What Can Wait:
⏸ Perfect UI polish
⏸ Full payment testing (requires Play approval)
⏸ Marketing materials
⏸ Landing page
⏸ All edge case handling

---

## 📋 Critical Files Reference

### Backend
```
backend/
├── main.py              ← Core processing logic
├── requirements.txt     ← Python dependencies
└── README.md           ← Deploy instructions
```

### App
```
app/lib/
├── main.dart                    ← App entry
├── services/
│   ├── api_service.dart         ← UPDATE THIS with Railway URL
│   ├── payment_service.dart     ← Product IDs must match Play Console
│   └── storage_service.dart
└── screens/
    ├── home_screen.dart         ← Camera/upload entry
    ├── preset_screen.dart       ← Country selection
    ├── preview_screen.dart      ← Preview + payment
    └── download_screen.dart     ← Success + download
```

### Play Store
```
play-store-assets/
├── description.md       ← Copy to Play Store listing
├── privacy-policy.md    ← Host publicly, get URL
└── screenshots.md       ← Caption guide
```

---

## ⚡ Common Quick Fixes

### "Backend not responding"
```bash
# Check Railway logs
# Restart dyno in Railway dashboard
# Verify URL is correct in api_service.dart
```

### "Build fails"
```bash
flutter clean
flutter pub get
flutter build apk --release
```

### "Permission denied" on Android
```bash
# Check AndroidManifest.xml has camera + storage permissions
# Request runtime permissions in app
```

### "PDF wrong size"
```python
# In backend/main.py, verify mm_to_pixels function
# Test: 35mm at 300 DPI = 413 pixels
# Test: 50.8mm at 300 DPI = 600 pixels
```

---

## 🧪 5-Minute Smoke Test

Before submitting to Play Store:

```bash
1. Launch app ✓
2. Take photo ✓
3. Select Ireland preset ✓
4. Wait ~5 seconds for processing ✓
5. Preview shows with watermark ✓
6. Compliance checklist shows 4 green checks ✓
7. (Skip payment for now - test after Play approval)
```

---

## 📞 Emergency Contacts

**Railway Dashboard**: https://railway.app/dashboard
**Play Console**: https://play.google.com/console
**Flutter Docs**: https://docs.flutter.dev

**If stuck:**
1. Check error logs (Railway for backend, Logcat for Android)
2. Search Flutter/Railway docs
3. Google the exact error message
4. Try Claude.ai for debugging help

---

## 🎉 Success Criteria

You're ready to ship when:

- [ ] Backend is live and `/health` returns OK
- [ ] App builds without errors
- [ ] One successful end-to-end test on real device
- [ ] Privacy policy is publicly accessible
- [ ] APK uploaded to Play Console
- [ ] Store listing complete
- [ ] Submitted for review

**Typical approval time:** 3-7 days
**Then:** App goes live automatically! 🚀

---

## 📦 What's Included

### Full MVP Features ✅
- Background removal
- Face detection & centering
- Auto-enhancement
- 3 country presets (Ireland, India, USA)
- Digital JPG download
- A4 PDF print sheet (8 copies)
- In-app purchase flow
- Privacy-compliant data handling

### Not Included (Add Later) 📝
- User accounts
- Photo history
- Advanced editing
- More countries
- Batch processing
- Subscription model

---

## 🔥 TODAY'S GOAL

**Ship a working MVP to Play Store review queue.**

Not perfection. Not every feature. Just:
1. Works reliably
2. Solves the problem (passport photos)
3. Ready for real users to test

**You got this!** 💪
