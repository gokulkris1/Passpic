#!/bin/bash

# Passpic - Mac Build Script
# Run this on your Mac after extracting the project

set -e  # Exit on error

echo "🚀 Passpic Build Script for Mac"
echo "================================"

# Check if Flutter is installed
if ! command -v flutter &> /dev/null; then
    echo ""
    echo "❌ Flutter not found!"
    echo ""
    echo "Installing Flutter... (this takes ~5 minutes)"
    echo ""
    
    # Download Flutter
    cd ~
    git clone https://github.com/flutter/flutter.git -b stable
    
    # Add to PATH temporarily
    export PATH="$PATH:$HOME/flutter/bin"
    
    echo ""
    echo "✅ Flutter installed! Add to your PATH permanently:"
    echo "   echo 'export PATH=\"\$PATH:\$HOME/flutter/bin\"' >> ~/.zshrc"
    echo "   source ~/.zshrc"
    echo ""
else
    echo "✅ Flutter found: $(flutter --version | head -1)"
fi

echo ""
echo "Running Flutter Doctor..."
flutter doctor

echo ""
echo "📦 Installing dependencies..."
cd "$(dirname "$0")/app"
flutter pub get

echo ""
echo "🔨 Building APK..."
flutter build apk --release

echo ""
echo "✅ BUILD COMPLETE!"
echo ""
echo "📱 APK location:"
echo "   $(pwd)/build/app/outputs/flutter-apk/app-release.apk"
echo ""
echo "📤 Transfer to Android device:"
echo "   1. Connect Android device via USB"
echo "   2. Enable USB debugging on device"
echo "   3. Run: adb install build/app/outputs/flutter-apk/app-release.apk"
echo "   OR: Email the APK to yourself and install from device"
echo ""
echo "⚠️  IMPORTANT: Before testing, deploy backend and update API URL!"
echo "   Edit: lib/services/api_service.dart"
echo "   Line 4: Replace baseUrl with your Railway URL"
echo ""
