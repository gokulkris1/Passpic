# ⚡ PASSPIC - ONE-PAGE QUICK REFERENCE

## 🎯 What You Have

**Complete ship-ready Android app** for instant passport photos.

### The Package:
✅ FastAPI backend (image processing)  
✅ Flutter Android app (camera → photo → download)  
✅ Google Play Billing (3 products)  
✅ Complete documentation (100+ pages)  
✅ Play Store submission materials  
✅ Privacy policy & QA checklist  

---

## ⚡ 30-Minute Deploy Path

### 1. Backend (10 mins)
```bash
# Go to railway.app → Sign up (free)
# New Project → Upload backend/ folder
# Start command: uvicorn main:app --host 0.0.0.0 --port $PORT
# Copy your URL: https://passpic-XXXXX.up.railway.app
```

### 2. Update App (2 mins)
```bash
# Edit: app/lib/services/api_service.dart
# Line 4: Replace baseUrl with your Railway URL
```

### 3. Build (5 mins)
```bash
cd app
flutter pub get
flutter build apk --release
# APK → build/app/outputs/flutter-apk/app-release.apk
```

### 4. Test (5 mins)
```bash
flutter install  # on connected Android device
# Test: Take photo → Ireland preset → Wait 5s → Preview shows ✓
```

### 5. Play Store (Setup once, then wait 3-7 days)
```
1. play.google.com/console → Create account ($25)
2. Create app → Upload APK
3. Add products: passpic_digital_jpg (€4.99), passpic_bundle (€6.99), passpic_family_pack (€9.99)
4. Privacy policy → Host play-store-assets/privacy-policy.md on GitHub Pages
5. Store listing → Copy from play-store-assets/description.md
6. Submit for review
```

---

## 📁 File Map

```
passpic/
├── README.md                    ← Start here
├── QUICK_START.md              ← 30-min deploy
├── BUILD_DEPLOY_GUIDE.md       ← Complete walkthrough
├── QA_CHECKLIST.md             ← Testing guide
├── SHIPPING_MANIFEST.md        ← What's included
│
├── backend/
│   ├── main.py                 ← Image processing logic
│   ├── requirements.txt        ← Python deps
│   └── README.md               ← Deploy to Railway
│
├── app/
│   ├── lib/
│   │   ├── main.dart           ← App entry
│   │   ├── services/
│   │   │   ├── api_service.dart     ← UPDATE WITH RAILWAY URL
│   │   │   ├── payment_service.dart ← Product IDs must match Play Console
│   │   │   └── storage_service.dart
│   │   ├── screens/
│   │   │   ├── home_screen.dart
│   │   │   ├── preset_screen.dart
│   │   │   ├── preview_screen.dart
│   │   │   └── download_screen.dart
│   │   ├── models/preset.dart
│   │   └── widgets/compliance_checklist.dart
│   ├── pubspec.yaml
│   └── android/
│
└── play-store-assets/
    ├── description.md          ← Copy to Play Store
    ├── privacy-policy.md       ← Host publicly, get URL
    └── screenshots.md          ← Caption guide
```

---

## 🔧 Critical Config Points

### Backend
```python
# backend/main.py
PRESETS = {
    "ireland": {"width_mm": 35, "height_mm": 45},
    "india": {"width_mm": 35, "height_mm": 45},
    "usa": {"width_mm": 50.8, "height_mm": 50.8}  # 2 inch
}
```

### App
```dart
// app/lib/services/api_service.dart
static const String baseUrl = 'YOUR_RAILWAY_URL_HERE';

// app/lib/services/payment_service.dart
static const String productDigital = 'passpic_digital_jpg';
static const String productBundle = 'passpic_bundle';
static const String productFamily = 'passpic_family_pack';
```

### Play Console Products
```
ID: passpic_digital_jpg → Price: €4.99
ID: passpic_bundle → Price: €6.99
ID: passpic_family_pack → Price: €9.99
```

---

## ⚠️ Critical Pre-Launch Tests

### Must Pass:
1. ✓ Backend `/health` returns OK
2. ✓ Upload photo → Ireland → Preview shows in < 10s
3. ✓ Preview has watermark
4. ✓ **Print PDF → Measure with ruler → 35mm × 45mm exact**
5. ✓ Download saves to device
6. ✓ No crashes on happy path

### The Print Test (CRITICAL):
```
1. Process photo (any preset)
2. Download PDF
3. Print at 100% scale (NO fit-to-page)
4. Measure with ruler:
   Ireland/India: Must be 35mm × 45mm (±1mm)
   USA: Must be 50.8mm × 50.8mm (±1mm)
```

---

## 🚨 Common Issues

### "Backend not responding"
→ Check Railway dashboard, restart service, verify URL in api_service.dart

### "Build fails"
→ `flutter clean && flutter pub get && flutter build apk --release`

### "PDF wrong size"
→ Check `mm_to_pixels()` function in backend/main.py
→ Verify printer set to 100% scale (not fit-to-page)

### "Payment not working"
→ Products must be created in Play Console first
→ IDs must match exactly (case-sensitive)

---

## 📊 Success Metrics

### Day 1:
- Installs, crashes, backend errors

### Week 1:
- Conversion rate (downloads → purchases)
- User reviews/ratings

### Month 1:
- Revenue, retention, popular presets

---

## 🎉 You're Ready!

**Everything is included:**
- Working code ✓
- Deploy instructions ✓
- Testing guide ✓
- Play Store materials ✓

**Timeline to live app:**
- Deploy: 1 hour
- Play review: 3-7 days
- **Total: ~1 week**

---

## 🆘 Need Help?

**Read first:**
1. `QUICK_START.md` - Fastest path
2. `BUILD_DEPLOY_GUIDE.md` - Complete walkthrough
3. `QA_CHECKLIST.md` - Testing help

**Still stuck?**
- Railway: railway.app/help
- Flutter: docs.flutter.dev
- Play Store: support.google.com/googleplay/android-developer

---

**Now go ship it! 🚀**
