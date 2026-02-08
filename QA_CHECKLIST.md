# Passpic QA Testing Checklist

## Pre-Launch Testing

### Backend API Tests

#### Health Check
- [ ] `/health` endpoint returns `{"status": "ok"}`
- [ ] Response time < 1 second

#### Image Processing - Happy Path
- [ ] Upload valid selfie for Ireland preset
  - [ ] Returns job_id
  - [ ] Processing completes in < 10 seconds
  - [ ] compliance object has all fields set to true
- [ ] Upload valid selfie for India preset
  - [ ] Same checks as above
- [ ] Upload valid selfie for USA preset
  - [ ] Same checks as above

#### Image Processing - Error Cases
- [ ] Upload photo with NO face
  - [ ] Returns 400 error
  - [ ] Error message: "No face detected"
- [ ] Upload photo with MULTIPLE faces
  - [ ] Returns 400 error
  - [ ] Error message: "Multiple faces detected"
- [ ] Upload photo with extreme angle (>15° tilt)
  - [ ] Either auto-corrects OR returns error
- [ ] Upload very dark photo
  - [ ] Auto-enhances OR returns helpful error
- [ ] Upload very large file (>5MB)
  - [ ] Processes successfully OR returns size error
- [ ] Upload non-image file (PDF, text)
  - [ ] Returns 400 error

#### Download Tests
- [ ] Download JPG file
  - [ ] File exists and downloads
  - [ ] File is valid JPEG
  - [ ] File size reasonable (200KB-1MB range)
- [ ] Download PDF file
  - [ ] File exists and downloads
  - [ ] File is valid PDF
  - [ ] Opens correctly in PDF viewer
- [ ] Download with invalid job_id
  - [ ] Returns 404 error
- [ ] Download after 1+ hour
  - [ ] Returns 404 (file deleted)
  - [ ] Confirms auto-cleanup works

---

### App Tests

#### Home Screen
- [ ] App launches without crash
- [ ] Logo/icon displays correctly
- [ ] "Take Photo" button works
  - [ ] Opens camera
  - [ ] Can capture photo
  - [ ] Advances to preset selection
- [ ] "Upload Selfie" button works
  - [ ] Opens gallery
  - [ ] Can select photo
  - [ ] Advances to preset selection
- [ ] Camera permission requested properly
- [ ] Gallery permission requested properly

#### Preset Selection Screen
- [ ] Shows uploaded/captured image preview
- [ ] All 3 presets display correctly
  - [ ] Ireland flag 🇮🇪 + correct dimensions
  - [ ] India flag 🇮🇳 + correct dimensions
  - [ ] USA flag 🇺🇸 + correct dimensions
- [ ] Can select each preset (highlight works)
- [ ] "Process Photo" button disabled when no selection
- [ ] "Process Photo" button enabled when preset selected
- [ ] Clicking "Process" shows loading state
- [ ] Loading message shows progress
- [ ] Back button works and returns to home

#### Processing & Preview Screen
- [ ] Processing shows progress indicator
- [ ] Typical processing time 5-7 seconds
- [ ] Success advances to preview
- [ ] Preview shows processed image with watermark
- [ ] Watermark clearly visible (semi-transparent "PREVIEW")
- [ ] Compliance checklist displays
  - [ ] All 4 items checked
  - [ ] Green checkmarks visible
  - [ ] "Designed to meet official requirements" disclaimer
- [ ] Three pricing options display
  - [ ] Digital Only - €4.99
  - [ ] Digital + Print - €6.99 (highlighted as recommended)
  - [ ] Family Pack - €9.99
- [ ] Can tap each pricing option
- [ ] Error handling works
  - [ ] Network error shows helpful message
  - [ ] Face detection error shows specific message
  - [ ] Can navigate back to retry

#### Payment Flow
**Note: Full testing requires Play Store approval. Test sandbox mode.**
- [ ] Tapping price initiates purchase flow
- [ ] Google Play billing sheet appears
- [ ] Can select payment method
- [ ] Purchase processes (sandbox mode)
- [ ] Success advances to download screen
- [ ] Cancel returns to preview
- [ ] Error shows helpful message

#### Download Screen
- [ ] Shows downloading progress
- [ ] Downloads JPG successfully
- [ ] Downloads PDF if bundle purchased
- [ ] Files save to Download/Passpic/ folder
- [ ] Success screen displays
  - [ ] Green checkmark
  - [ ] File info shows correct items
- [ ] "Share Files" button works
  - [ ] Opens system share sheet
  - [ ] Can share via apps (WhatsApp, email, etc.)
- [ ] "Back to Home" works
  - [ ] Clears navigation stack
  - [ ] Returns to clean home screen

---

### Physical Print Tests (CRITICAL)

#### Ireland/India Preset (35mm × 45mm)
- [ ] Process photo with Ireland preset
- [ ] Download PDF
- [ ] Print on A4 paper at 100% scale
- [ ] Measure with ruler:
  - [ ] Width: 35mm ±1mm
  - [ ] Height: 45mm ±1mm
- [ ] Verify 8 copies on page
- [ ] Crop marks visible and aligned
- [ ] "Print at 100% scale" warning visible

#### USA Preset (2 inch × 2 inch = 50.8mm × 50.8mm)
- [ ] Process photo with USA preset
- [ ] Download PDF
- [ ] Print on A4 paper at 100% scale
- [ ] Measure with ruler:
  - [ ] Width: 50.8mm ±1mm (or 2 inches ±0.04")
  - [ ] Height: 50.8mm ±1mm (or 2 inches ±0.04")
- [ ] Verify correct number of copies
- [ ] Crop marks visible and aligned

#### Print Quality Tests
- [ ] Photos are sharp and clear
- [ ] No pixelation visible
- [ ] Colors look natural (skin tones accurate)
- [ ] Background is pure white
- [ ] No artifacts or noise
- [ ] Face properly centered in frame
- [ ] Eyes at correct height (approx. 60% from bottom)

---

### Image Quality Tests

#### Background Removal
- [ ] Simple white background → clean removal
- [ ] Patterned background → clean removal
- [ ] Cluttered background → clean removal
- [ ] Person wearing white → hair edges preserved
- [ ] Blurry background → clean removal
- [ ] Multiple colors → clean removal

#### Face Centering
- [ ] Face in center of frame → stays centered
- [ ] Face left of center → re-centered
- [ ] Face right of center → re-centered
- [ ] Face too high → adjusted
- [ ] Face too low → adjusted

#### Auto-Enhancement
- [ ] Dark photo → brightened appropriately
- [ ] Bright photo → adjusted appropriately
- [ ] Normal lighting → minimal changes
- [ ] Skin tones look natural (not oversaturated)
- [ ] No weird color casts

#### Edge Cases
- [ ] Person wearing glasses → no glare issues
- [ ] Person with long hair → edges clean
- [ ] Person with beard → preserved properly
- [ ] Person with earrings → preserved
- [ ] Person with hijab → properly included
- [ ] Dark skin tone → properly exposed
- [ ] Light skin tone → not overexposed

---

### Device Compatibility Tests

#### Test on Multiple Devices
- [ ] Android 14 (latest)
- [ ] Android 13
- [ ] Android 12
- [ ] Android 11 (min SDK 24, so test back to this if possible)

#### Screen Sizes
- [ ] Small phone (< 5.5")
- [ ] Medium phone (5.5" - 6.5")
- [ ] Large phone (> 6.5")
- [ ] Tablet (optional but recommended)

#### Manufacturers
- [ ] Samsung device
- [ ] Google Pixel
- [ ] One other brand (Xiaomi, OnePlus, etc.)

---

### Performance Tests

#### Speed
- [ ] App launch time < 3 seconds
- [ ] Camera opens < 1 second
- [ ] Preset selection instant
- [ ] API call completes in 5-10 seconds typical
- [ ] Preview loads instantly
- [ ] Download completes in 1-3 seconds

#### Memory
- [ ] No memory leaks during normal use
- [ ] App uses < 200MB RAM typically
- [ ] No crash with large images
- [ ] No crash after multiple photos processed

#### Network
- [ ] Works on WiFi
- [ ] Works on 4G/LTE
- [ ] Works on 5G
- [ ] Handles poor connection gracefully
- [ ] Shows appropriate error on no connection

---

### Security & Privacy Tests

#### Data Handling
- [ ] Photos not visible in app cache after session
- [ ] Backend deletes files after 1 hour (verify with timestamp check)
- [ ] No PII logged in backend
- [ ] HTTPS used for all API calls
- [ ] Payment info handled by Google Play only

#### Permissions
- [ ] Camera permission requested at right time
- [ ] Gallery permission requested at right time
- [ ] Storage permission requested at right time
- [ ] Can deny permissions and app handles gracefully
- [ ] Can revoke permissions and app requests again when needed

---

### Compliance Tests

#### Legal/Disclaimers
- [ ] "Designed to meet official requirements" displayed
- [ ] "Not guaranteed for government acceptance" displayed
- [ ] No claim of being "official"
- [ ] No claim of being "government approved"
- [ ] Privacy policy link accessible (once hosted)

#### Accessibility
- [ ] All buttons have proper tap targets (min 48x48dp)
- [ ] Text is readable (min 12sp for body text)
- [ ] Color contrast meets WCAG AA standards
- [ ] No reliance on color alone for information

---

## Critical Bugs (Ship-Blockers)

These MUST be fixed before shipping:

### P0 - Critical
- [ ] App crashes on launch
- [ ] Cannot take/upload photo
- [ ] Processing fails for valid photos
- [ ] Download doesn't work
- [ ] PDF prints at wrong size
- [ ] Payment flow completely broken
- [ ] Backend server down

### P1 - High Priority
- [ ] Face detection fails often
- [ ] Background removal quality poor
- [ ] Processing takes >15 seconds
- [ ] App crashes during key flows
- [ ] Photos look unnatural
- [ ] Can't share/save downloaded files

### P2 - Medium Priority
- [ ] Minor UI glitches
- [ ] Some error messages unclear
- [ ] Performance could be better
- [ ] Some edge case photos don't work

### P3 - Low Priority (Can fix post-launch)
- [ ] Visual polish needed
- [ ] Additional features wanted
- [ ] Nice-to-have improvements

---

## Sign-Off Checklist

Before submitting to Play Store:

- [ ] All P0 bugs fixed
- [ ] All P1 bugs fixed or documented
- [ ] Physical print test passed for all 3 presets
- [ ] Tested on minimum 3 different devices
- [ ] Privacy policy hosted and accessible
- [ ] In-app products created in Play Console
- [ ] Screenshots taken and captioned
- [ ] App description finalized
- [ ] Backend deployed and stable
- [ ] API URL updated in app
- [ ] Release build tested (not debug build)
- [ ] Proguard/R8 tested (if enabled)
- [ ] APK/AAB signed correctly
- [ ] Version number correct (1.0.0)

**Final approval:**
- [ ] Product owner approval
- [ ] QA lead approval
- [ ] Ready to submit ✅

---

## Post-Submission Monitoring

After submitting to Play Store:

### First 24 Hours
- [ ] Monitor Railway logs for errors
- [ ] Check backend health endpoint
- [ ] Verify disk usage (temp file cleanup working)
- [ ] Review any early user feedback

### First Week
- [ ] Respond to reviews
- [ ] Track crash reports
- [ ] Monitor conversion rate
- [ ] Check processing success rate

### First Month
- [ ] Analyze usage patterns
- [ ] Identify popular presets
- [ ] Track payment option preferences
- [ ] Plan improvements based on data

---

**Testing completed by:** ___________________
**Date:** ___________________
**Build version tested:** ___________________
**Sign-off:** ___________________
