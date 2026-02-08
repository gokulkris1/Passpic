# 🚀 PASSPIC - MAC SETUP GUIDE

## YOU ARE HERE → Testing on Your Mac

### What You Just Downloaded
✅ Complete Flutter app code  
✅ Backend code (ready to deploy)  
✅ Build script for Mac  
✅ All documentation  

---

## Quick Test Path (1 hour total)

### STEP 1: Extract the Project (1 min)
```bash
cd ~/Downloads
tar -xzf passpic.tar.gz
cd passpic
```

### STEP 2: Deploy Backend First (15 mins)
**Why first?** The app needs a backend URL to work.

1. Go to https://railway.app
2. Sign up (free account, no credit card needed)
3. Click "New Project" → "Empty Project"
4. Click "Deploy" → "GitHub" (or upload folder)
5. If uploading:
   - Select the `backend/` folder from this project
   - Railway auto-detects Python
6. Add start command:
   ```
   uvicorn main:app --host 0.0.0.0 --port $PORT
   ```
7. Wait 2-3 minutes for deployment
8. **COPY YOUR URL**: `https://passpic-production-XXXXX.up.railway.app`

### STEP 3: Update App Config (2 mins)
```bash
# Edit this file:
nano app/lib/services/api_service.dart

# Find line 4:
static const String baseUrl = 'https://passpic-production.up.railway.app';

# Replace with YOUR Railway URL (paste from step 2)

# Save: Ctrl+O, Enter, Ctrl+X
```

### STEP 4: Build APK (20 mins first time, 2 mins after)
```bash
# Run the build script
./build-mac.sh

# This will:
# 1. Install Flutter if needed (~5 mins)
# 2. Install dependencies (~2 mins)
# 3. Build APK (~10 mins first time)
```

**APK will be at:**
```
app/build/app/outputs/flutter-apk/app-release.apk
```

### STEP 5: Install on Android Device (5 mins)

**Option A: USB Transfer**
```bash
# 1. Connect Android phone via USB
# 2. Enable Developer Options on phone:
#    Settings → About Phone → Tap "Build Number" 7 times
# 3. Enable USB Debugging:
#    Settings → Developer Options → USB Debugging → ON
# 4. Install:
adb install app/build/app/outputs/flutter-apk/app-release.apk
```

**Option B: Email/Cloud**
```bash
# 1. Email the APK to yourself
# 2. Open email on Android phone
# 3. Download APK
# 4. Tap to install (may need to allow "Install from Unknown Sources")
```

**Option C: Google Drive/Dropbox**
```bash
# 1. Upload APK to cloud storage
# 2. Access from phone
# 3. Download and install
```

### STEP 6: Test! (5 mins)
1. Open Passpic app on phone
2. Tap "Take Photo" (grant camera permission)
3. Take a selfie
4. Select "Ireland" preset
5. Wait ~5-7 seconds for processing
6. Preview should show with watermark ✓
7. (Payment will show error - that's OK for now, needs Play Store approval)

---

## If You Don't Have an Android Device

You can test with an **Android Emulator**:

```bash
# After Flutter is installed:
flutter emulators

# Create emulator:
flutter emulators --create

# Or use Android Studio:
# 1. Download Android Studio
# 2. Tools → AVD Manager → Create Virtual Device
# 3. Start emulator
# 4. Run: flutter run
```

---

## What to Expect During Testing

### ✅ Should Work:
- App launches
- Camera opens
- Photo upload from gallery
- Preset selection
- Processing (5-7 seconds)
- Preview with watermark
- Compliance checklist shows

### ❌ Won't Work Yet:
- **Payment** (needs Play Store approval)
- **Download** (unlocked after payment)
- Full end-to-end until products are configured in Play Console

### 🧪 Test Cases:
1. ✓ Take photo → Select Ireland → Processing works
2. ✓ Upload from gallery → Select USA → Processing works
3. ✓ Take bad photo (no face) → Shows error message
4. ✓ Take photo with 2 people → Shows error message

---

## Next Steps After Testing

Once the test APK works:

1. **Fine-tune** anything you want to change
2. **Set up Play Console** ($25 one-time fee)
3. **Create in-app products** (the 3 pricing tiers)
4. **Upload final APK/AAB** to Play Store
5. **Submit for review** (3-7 days wait)
6. **Launch!** 🚀

---

## Troubleshooting

### "Flutter not found"
```bash
# Install Flutter manually:
cd ~
git clone https://github.com/flutter/flutter.git -b stable
export PATH="$PATH:$HOME/flutter/bin"

# Add to your shell permanently:
echo 'export PATH="$PATH:$HOME/flutter/bin"' >> ~/.zshrc
source ~/.zshrc
```

### "Backend not responding"
- Check Railway dashboard - service should be "Active"
- Test URL in browser: `https://your-url.up.railway.app/health`
- Should return: `{"status":"ok"}`
- If not, check Railway logs

### "Build fails"
```bash
cd app
flutter clean
flutter pub get
flutter build apk --release
```

### "Can't install APK on phone"
- Enable "Install Unknown Apps" for your file manager/browser
- Settings → Apps → [Your File Manager] → Install Unknown Apps → Allow

---

## Files You'll Edit Most

```
app/lib/services/api_service.dart  ← Backend URL (MUST change)
app/lib/models/preset.dart          ← Add more countries later
backend/main.py                     ← Adjust image processing
```

---

## Ready to Continue on Your Mac?

**In the Mac Claude app:**

1. Share this `passpic` folder
2. Say: "I have the Passpic project. Let's deploy the backend and build the APK."
3. I'll guide you through each step with copy-paste commands

---

## Quick Reference

**Backend:** Deploy to Railway → Copy URL  
**App:** Update `api_service.dart` with URL  
**Build:** Run `./build-mac.sh`  
**Install:** Transfer APK to Android device  
**Test:** Take photo → Process → Verify preview works  

**Need help?** Open Claude on Mac and let's continue there! 🚀
