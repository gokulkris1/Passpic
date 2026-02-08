# Passpic - Build & Deploy Guide

## TODAY'S SHIPPING CHECKLIST

### Phase 1: Backend Deployment (30 minutes)

#### Deploy to Railway
1. Go to https://railway.app and create account (free)
2. Click "New Project" → "Empty Project"
3. Click "Deploy from GitHub repo" or use Railway CLI
4. Upload the `/backend` folder
5. Railway auto-detects Python
6. Set start command: `uvicorn main:app --host 0.0.0.0 --port $PORT`
7. Wait 2-3 minutes for build
8. Copy your deployment URL (e.g., `https://passpic-production-abc123.up.railway.app`)

#### Update Flutter App
9. Open `/app/lib/services/api_service.dart`
10. Replace `baseUrl` with your Railway URL
11. Save the file

---

### Phase 2: Flutter App Setup (45 minutes)

#### Install Flutter (if needed)
```bash
# Download Flutter SDK
git clone https://github.com/flutter/flutter.git -b stable
export PATH="$PATH:`pwd`/flutter/bin"

# Verify installation
flutter doctor
```

#### Build the App
```bash
cd passpic/app

# Get dependencies
flutter pub get

# Run on connected device/emulator for testing
flutter run

# Build release APK
flutter build apk --release

# Or build App Bundle (recommended for Play Store)
flutter build appbundle --release
```

Your APK will be at: `build/app/outputs/flutter-apk/app-release.apk`
Your AAB will be at: `build/app/outputs/bundle/release/app-release.aab`

---

### Phase 3: Google Play Console Setup (2-3 hours)

#### Create Google Play Developer Account
1. Go to https://play.google.com/console
2. Pay one-time $25 registration fee
3. Complete account setup (takes ~30 mins for approval)

#### Create App Listing
4. Click "Create app"
5. Fill in:
   - App name: **Passpic**
   - Default language: **English (Ireland)** or your preference
   - App/Game: **App**
   - Free/Paid: **Free**
6. Click "Create app"

#### Setup In-App Products
7. Go to "Monetize" → "In-app products" → "Create product"
8. Create 3 products:

**Product 1:**
- Product ID: `passpic_digital_jpg`
- Name: Digital Photo
- Description: High-resolution digital JPG for passport applications
- Price: €4.99 (or local equivalent)
- Status: Active

**Product 2:**
- Product ID: `passpic_bundle`
- Name: Digital + Print Bundle
- Description: Digital JPG plus print-ready A4 PDF sheet
- Price: €6.99
- Status: Active

**Product 3:**
- Product ID: `passpic_family_pack`
- Name: Family Pack
- Description: Photos for up to 4 people - all formats included
- Price: €9.99
- Status: Active

9. Save all products and activate them

#### Upload Privacy Policy
10. Copy content from `play-store-assets/privacy-policy.md`
11. Host it somewhere public:
    - Option A: Create a simple GitHub Pages site
    - Option B: Use Google Sites (free)
    - Option C: Add to your website if you have one
12. Get the public URL
13. In Play Console → "Policy" → "App content"
14. Paste privacy policy URL

#### Complete App Content Declarations
15. Go through all required sections:
    - **Privacy policy:** [Your URL]
    - **App access:** No special access needed
    - **Ads:** No ads
    - **Content ratings:** Complete questionnaire (select "Passport photo utility")
    - **Target audience:** Ages 13+ (or 18+ to be safe)
    - **News app:** No
    - **COVID-19 contact tracing:** No
    - **Data safety:** 
      - Collected: Photos (temporary, deleted within 1 hour)
      - Shared: Payment info with Google Play only
      - Security: Encryption in transit, auto-deletion

#### Upload App
16. Go to "Release" → "Production" → "Create new release"
17. Upload `app-release.aab` (the App Bundle)
18. Release name: `1.0.0 - Initial Release`
19. Release notes:
```
Initial release of Passpic!
- Support for Ireland, India, and USA passport photos
- Professional background removal
- Digital JPG + print-ready A4 PDF
- Fast processing (5-7 seconds)
- Privacy-focused (auto-deletion)
```

#### Store Listing
20. Go to "Store presence" → "Main store listing"
21. Fill in:
    - **Short description:** Copy from `play-store-assets/description.md`
    - **Full description:** Copy full description
    - **App icon:** 512x512 PNG (create or use placeholder)
    - **Feature graphic:** 1024x500 PNG
    - **Screenshots:** Minimum 2, recommended 4-8
      - Phone: 1080x1920 or similar
      - Tablet: 2048x1536 or similar (optional)

#### Screenshots Guide
Take screenshots from the app:
1. Home screen
2. Preset selection screen
3. Processing screen
4. Preview with checklist
5. Success/download screen

Use Android Studio's emulator or physical device:
```bash
# Run app
flutter run

# Take screenshot from Android Studio or device
# Save as PNG, 1080x1920 recommended
```

Or use screenshot tools like:
- Android Studio built-in screenshot tool
- Vysor (screen mirroring)
- scrcpy (free screen mirroring)

Add text overlays with captions from `screenshots.md` using:
- Canva (free)
- Figma (free)
- Adobe Express (free trial)

#### Pricing & Distribution
22. Go to "Release" → "Production" → "Countries/regions"
23. Select countries to distribute (all or specific)
24. Pricing: Set to **Free** (in-app purchases handled separately)

#### Submit for Review
25. Review all sections for completeness
26. Click "Send for review"
27. **Expected review time:** 3-7 days typically, but can be faster

---

### Phase 4: Testing Before Submission (1 hour)

#### Test Checklist
- [ ] Backend health check works (`/health` endpoint)
- [ ] Image upload and processing works for all 3 presets
- [ ] Face detection catches multiple faces
- [ ] Face detection catches no face
- [ ] Preview shows watermarked image
- [ ] Download saves files to correct location
- [ ] PDF prints at correct physical size (use ruler to measure)
- [ ] In-app purchase flow initializes (will be sandbox mode)
- [ ] Error messages display correctly

#### Critical Test: PDF Print Size
1. Process a photo
2. Download PDF
3. Print at 100% scale on A4 paper
4. Use ruler to measure photo dimensions:
   - Ireland/India: Should be exactly 35mm × 45mm
   - USA: Should be exactly 50.8mm × 50.8mm (2 inches)
5. If incorrect, debug in backend PDF generation

---

## Common Issues & Solutions

### Backend Issues

**Error: "No face detected"**
- Photo quality too low
- Face too small in frame
- Multiple people in photo
- Extreme angles
→ Add better error messages, test with variety of photos

**Processing takes >10 seconds**
- Server cold start (first request)
- Large image file
→ Railway free tier may be slow; consider paid tier

**PDF wrong size when printed**
- DPI calculation error
- Printer settings (must be 100% scale)
→ Verify `mm_to_pixels` calculation in backend

### Flutter Issues

**Build fails**
```bash
flutter clean
flutter pub get
flutter build apk --release
```

**Permissions not working**
- Check AndroidManifest.xml has all permissions
- For Android 13+, request runtime permissions in code

**In-app purchase not working**
- Products must be created and activated in Play Console
- Use correct product IDs (match exactly)
- Test with licensed test account in Play Console

### Play Store Issues

**Rejected for privacy policy**
- Ensure privacy policy URL is publicly accessible
- Must be HTTPS
- Must address data collection, storage, deletion

**Rejected for misleading claims**
- Don't claim "official" or "government approved"
- Use "designed to meet official requirements"
- Add disclaimer about not guaranteeing acceptance

**Rejected for incomplete content rating**
- Complete all questionnaire sections
- Passport photo apps are typically "Everyone" or "Teen"

---

## Post-Launch Monitoring

### Week 1 Tasks
1. Monitor Railway logs for errors
2. Check Play Console for crash reports
3. Respond to user reviews within 24 hours
4. Track conversion rate (downloads → purchases)

### Metrics to Track
- Downloads
- Purchase conversion rate
- Processing success rate
- Average processing time
- User reviews/ratings
- Crash-free rate

### Backend Monitoring
```bash
# Railway provides automatic logging
# View logs in Railway dashboard

# Monitor disk usage (temp files)
# Should auto-cleanup every 5 mins
```

---

## Scaling Considerations

### When to upgrade (if successful):

**Backend:**
- Railway Pro plan ($5/month) if processing >1000 photos/day
- Move to dedicated server if >10k photos/day
- Consider Cloudflare in front for DDoS protection

**Payment processing:**
- Add license key system if family pack is popular
- Consider adding more country presets (UK, Canada, Australia, etc.)

**Features to add later:**
- More country presets
- Retouch options (remove blemishes, adjust brightness)
- Background color options (some countries need light blue/gray)
- Batch processing for family pack

---

## Emergency Contacts & Resources

**Flutter Documentation:** https://docs.flutter.dev
**Railway Support:** https://railway.app/help
**Play Console Help:** https://support.google.com/googleplay/android-developer

**If backend goes down:**
1. Check Railway dashboard for errors
2. Restart service
3. Check disk space
4. Review recent code changes

**If app crashes:**
1. Check Play Console crash reports
2. Look for common device/OS patterns
3. Test on that specific configuration
4. Push hotfix update ASAP

---

## Success! 🎉

If you've completed all steps, your app should be:
- ✅ Live backend on Railway
- ✅ Built and tested APK/AAB
- ✅ Submitted to Play Store for review

**Next steps while waiting for approval:**
1. Create marketing materials
2. Prepare social media posts
3. Plan launch announcement
4. Set up customer support email
5. Create simple landing page (optional but recommended)

Good luck with your launch! 🚀
