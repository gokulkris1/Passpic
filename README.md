# Passpic - Instant Passport Photos

> Ship-ready MVP Android app for generating passport-compliant photos from selfies.

**Status:** 🟢 Ready to deploy
**Target:** Ship TODAY to Google Play Store
**Timeline:** Backend (30min) + App Build (15min) + Play Store setup (2-3hr)

---

## 📱 What It Does

Passpic transforms any selfie into professional passport photos in 5-7 seconds:

1. **Take/upload photo** → 2. **Select country** → 3. **Get compliant photos**

### Output
- ✅ High-res digital JPG (for online applications)
- ✅ Print-ready A4 PDF (8 copies with cut guides)
- ✅ White background, centered face, correct dimensions

### Supported Countries (Launch)
- 🇮🇪 Ireland (35×45mm)
- 🇮🇳 India (35×45mm)  
- 🇺🇸 USA (2×2 inch)

---

## 🏗 Architecture

### Backend
- **Stack:** FastAPI + Python
- **Processing:** `rembg` (background removal) + `opencv` (face detection)
- **Deployment:** Railway (free tier works)
- **Privacy:** Auto-deletes photos after 1 hour

### Mobile App
- **Framework:** Flutter
- **Platform:** Android (MVP)
- **Payments:** Google Play Billing (one-time purchases)
- **Monetization:** €4.99 (digital) / €6.99 (bundle) / €9.99 (family pack)

---

## 🚀 Quick Deploy (Follow This Order)

### 1️⃣ Deploy Backend First
```bash
cd backend
# Follow instructions in backend/README.md
# Deploy to Railway → Get URL
```

### 2️⃣ Update App Config
```bash
# Edit app/lib/services/api_service.dart
# Replace baseUrl with your Railway URL
```

### 3️⃣ Build App
```bash
cd app
flutter pub get
flutter build apk --release
# Or: flutter build appbundle --release (for Play Store)
```

### 4️⃣ Submit to Play Store
See `BUILD_DEPLOY_GUIDE.md` for complete Play Store setup.

**⚡ For the fastest path, see `QUICK_START.md`**

---

## 📁 Project Structure

```
passpic/
├── backend/                 # FastAPI image processing server
│   ├── main.py             # Core API + processing logic
│   ├── requirements.txt    # Python dependencies
│   └── README.md           # Deploy instructions
│
├── app/                    # Flutter Android app
│   ├── lib/
│   │   ├── main.dart       # App entry point
│   │   ├── models/         # Data models
│   │   ├── screens/        # UI screens
│   │   ├── services/       # API, payment, storage
│   │   └── widgets/        # Reusable components
│   ├── android/            # Android config
│   └── pubspec.yaml        # Flutter dependencies
│
├── play-store-assets/      # Play Store submission materials
│   ├── description.md      # App listing copy
│   ├── privacy-policy.md   # Privacy policy (host publicly)
│   └── screenshots.md      # Screenshot guide + captions
│
├── BUILD_DEPLOY_GUIDE.md   # Complete deployment walkthrough
├── QUICK_START.md          # 30-minute shipping path
├── QA_CHECKLIST.md         # Testing checklist
└── README.md               # This file
```

---

## 🎯 MVP Scope (What's Included)

### ✅ Core Features
- Camera + gallery photo input
- 3 country presets with correct dimensions
- Background removal (white)
- Face detection & auto-centering
- Auto-enhancement (brightness/contrast)
- Digital JPG export (300 DPI equivalent)
- A4 PDF sheet (8 copies, crop marks)
- In-app purchase unlock
- Download to device
- Share functionality

### ❌ Not in MVP (Add Later)
- User accounts / login
- Photo history
- Cloud storage
- More countries (add UK, Canada, Australia next)
- Advanced editing tools
- Batch processing UI
- Subscriptions

---

## 💰 Monetization

**No subscription** - One-time purchases only:

| Product | Price | Includes |
|---------|-------|----------|
| Digital Only | €4.99 | High-res JPG |
| **Digital + Print** | **€6.99** | JPG + A4 PDF (recommended) |
| Family Pack | €9.99 | 4 people, all formats |

---

## 🧪 Testing

See `QA_CHECKLIST.md` for comprehensive testing guide.

### Critical Tests Before Shipping
1. ✅ Backend `/health` responds
2. ✅ Image upload & processing works
3. ✅ Face detection catches errors (no face, multiple faces)
4. ✅ Preview shows watermarked image
5. ✅ **PDF prints at correct physical size** (use ruler!)
6. ✅ Download saves to device
7. ✅ App doesn't crash on happy path

### Print Size Validation (CRITICAL)
```bash
# Process photo for each preset
# Print PDF at 100% scale
# Measure with ruler:
- Ireland/India: 35mm × 45mm (±1mm)
- USA: 50.8mm × 50.8mm / 2" × 2" (±1mm)
```

---

## 🔐 Privacy & Compliance

### Data Handling
- Photos processed server-side
- **Auto-deleted within 1 hour**
- No user accounts = no stored personal data
- Payments via Google Play (we don't see card info)

### Legal Disclaimers
✅ "Designed to meet official requirements"  
❌ Never claim "official" or "guaranteed acceptance"

### Privacy Policy
See `play-store-assets/privacy-policy.md`
- Must host publicly (GitHub Pages, Google Sites, etc.)
- Add URL to Play Console before submission

---

## 📊 Post-Launch Monitoring

### Key Metrics to Track
- Downloads
- Purchase conversion rate (downloads → paid unlocks)
- Processing success rate
- Average processing time
- User reviews/ratings
- Crash-free rate

### Backend Monitoring
Railway provides automatic logging. Monitor:
- Request volume
- Processing times
- Error rates
- Disk usage (temp file cleanup)

---

## 🐛 Troubleshooting

### Backend Issues
**Problem:** Processing fails / "No face detected"  
**Fix:** Photo quality too low, multiple faces, or extreme angles. Add better error messages.

**Problem:** Processing >10 seconds  
**Fix:** Server cold start or large images. Consider Railway paid tier.

**Problem:** PDF wrong size when printed  
**Fix:** Verify DPI calculations in `generate_pdf()` function.

### App Issues
**Problem:** Build fails  
**Fix:** `flutter clean && flutter pub get && flutter build apk --release`

**Problem:** Permissions not working  
**Fix:** Check `AndroidManifest.xml` has all required permissions.

**Problem:** In-app purchase not working  
**Fix:** Products must be created in Play Console with exact matching IDs.

### Play Store Issues
**Problem:** Rejected for privacy policy  
**Fix:** Ensure privacy policy URL is public and HTTPS.

**Problem:** Rejected for misleading claims  
**Fix:** Use "designed to meet requirements," not "official" or "guaranteed."

---

## 📈 Roadmap (Post-Launch)

### Phase 2 (Week 2-4)
- [ ] Add UK passport preset
- [ ] Add Canada passport preset
- [ ] Add Australia passport preset
- [ ] Improve edge case handling
- [ ] Add basic analytics

### Phase 3 (Month 2)
- [ ] iOS version
- [ ] Background color options (light blue, gray)
- [ ] Basic retouching (blemish removal)
- [ ] Bulk discount for family pack

### Phase 4 (Month 3+)
- [ ] More countries
- [ ] Optional user accounts (save history)
- [ ] Referral program
- [ ] B2B partnerships (photo studios)

---

## 🤝 Support

### For Users
- Email: support@passpic.app (set this up)
- In-app: Encourage Play Store reviews for feedback

### For Developers
- **Backend issues:** Check Railway logs
- **App issues:** Check Android Logcat
- **Build issues:** Flutter docs or Claude.ai
- **Play Store:** Google Play Developer support

---

## 📜 License

**Proprietary** - This is a commercial product.

For demo/learning purposes, see code structure but do not redistribute without permission.

---

## ✅ Pre-Launch Checklist

Before pressing "Submit for Review" in Play Console:

- [ ] Backend deployed and stable on Railway
- [ ] API URL updated in app code
- [ ] Release APK/AAB built and tested
- [ ] Privacy policy hosted publicly
- [ ] In-app products created in Play Console
- [ ] Store listing complete (description, screenshots)
- [ ] Print test passed for all presets
- [ ] Tested on minimum 2 different devices
- [ ] No P0/P1 bugs remaining

---

## 🎉 Ship It!

**You have everything you need to launch today:**

1. ✅ Working backend code
2. ✅ Production-ready Flutter app
3. ✅ Complete Play Store materials
4. ✅ Testing checklist
5. ✅ Deployment guides

**Now go ship this thing!** 🚀

Questions? Check `QUICK_START.md` for fastest path or `BUILD_DEPLOY_GUIDE.md` for detailed walkthrough.

**Good luck! You got this.** 💪
