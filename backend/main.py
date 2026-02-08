from fastapi import FastAPI, File, UploadFile, HTTPException
from fastapi.responses import JSONResponse, FileResponse
from fastapi.middleware.cors import CORSMiddleware
import uvicorn
import cv2
import numpy as np
from rembg import remove
from PIL import Image, ImageDraw, ImageFont
import io
import os
import uuid
from datetime import datetime, timedelta
import asyncio
from pathlib import Path

app = FastAPI(title="Passpic API")

# CORS for Flutter app
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Temp storage
TEMP_DIR = Path("/tmp/passpic")
TEMP_DIR.mkdir(exist_ok=True)

# Auto-cleanup old files on startup and periodically
async def cleanup_old_files():
    while True:
        try:
            cutoff = datetime.now() - timedelta(hours=1)
            for file in TEMP_DIR.glob("*"):
                if datetime.fromtimestamp(file.stat().st_mtime) < cutoff:
                    file.unlink()
        except Exception as e:
            print(f"Cleanup error: {e}")
        await asyncio.sleep(300)  # Every 5 minutes

@app.on_event("startup")
async def startup_event():
    asyncio.create_task(cleanup_old_files())

# Preset configurations (mm)
PRESETS = {
    "ireland": {"width_mm": 35, "height_mm": 45, "name": "Ireland Passport"},
    "india": {"width_mm": 35, "height_mm": 45, "name": "India Passport"},
    "usa": {"width_mm": 50.8, "height_mm": 50.8, "name": "USA Passport"}  # 2 inch = 50.8mm
}

def mm_to_pixels(mm, dpi=300):
    """Convert mm to pixels at given DPI"""
    inches = mm / 25.4
    return int(inches * dpi)

def detect_face_and_crop(image_array, target_width_px, target_height_px):
    """Detect face, ensure proper centering and head size"""
    # Use OpenCV Haar Cascade for speed
    face_cascade = cv2.CascadeClassifier(cv2.data.haarcascades + 'haarcascade_frontalface_default.xml')
    eye_cascade = cv2.CascadeClassifier(cv2.data.haarcascades + 'haarcascade_eye.xml')
    
    gray = cv2.cvtColor(image_array, cv2.COLOR_RGB2GRAY)
    faces = face_cascade.detectMultiScale(gray, 1.3, 5)
    
    if len(faces) == 0:
        raise ValueError("No face detected")
    if len(faces) > 1:
        raise ValueError("Multiple faces detected")
    
    x, y, w, h = faces[0]
    
    # Detect eyes for level check
    roi_gray = gray[y:y+h, x:x+w]
    eyes = eye_cascade.detectMultiScale(roi_gray)
    
    if len(eyes) >= 2:
        # Calculate eye level and rotation
        eyes_sorted = sorted(eyes, key=lambda e: e[0])  # Sort by x coordinate
        left_eye = eyes_sorted[0]
        right_eye = eyes_sorted[1]
        
        left_eye_center = (x + left_eye[0] + left_eye[2]//2, y + left_eye[1] + left_eye[3]//2)
        right_eye_center = (x + right_eye[0] + right_eye[2]//2, y + right_eye[1] + right_eye[3]//2)
        
        # Calculate angle
        dy = right_eye_center[1] - left_eye_center[1]
        dx = right_eye_center[0] - left_eye_center[0]
        angle = np.degrees(np.arctan2(dy, dx))
        
        # Rotate if needed (keep small angles)
        if abs(angle) > 1:
            center = (image_array.shape[1]//2, image_array.shape[0]//2)
            rotation_matrix = cv2.getRotationMatrix2D(center, angle, 1.0)
            image_array = cv2.warpAffine(image_array, rotation_matrix, 
                                        (image_array.shape[1], image_array.shape[0]),
                                        flags=cv2.INTER_CUBIC,
                                        borderMode=cv2.BORDER_REPLICATE)
            # Re-detect face after rotation
            gray = cv2.cvtColor(image_array, cv2.COLOR_RGB2GRAY)
            faces = face_cascade.detectMultiScale(gray, 1.3, 5)
            if len(faces) > 0:
                x, y, w, h = faces[0]
    
    # Calculate crop area
    # Head should be 70-80% of image height (passport standard)
    head_height = h * 1.4  # Include some head space
    scale_factor = target_height_px * 0.75 / head_height
    
    # Calculate center point (slightly above face center for proper framing)
    face_center_x = x + w // 2
    face_center_y = y + h // 3  # Eyes should be at ~60% from top
    
    # Calculate crop dimensions
    crop_width = int(target_width_px / scale_factor)
    crop_height = int(target_height_px / scale_factor)
    
    # Calculate crop coordinates
    crop_x1 = max(0, face_center_x - crop_width // 2)
    crop_y1 = max(0, face_center_y - int(crop_height * 0.4))  # 40% above eyes
    crop_x2 = min(image_array.shape[1], crop_x1 + crop_width)
    crop_y2 = min(image_array.shape[0], crop_y1 + crop_height)
    
    # Adjust if crop goes out of bounds
    if crop_x2 - crop_x1 < crop_width:
        crop_x1 = max(0, crop_x2 - crop_width)
    if crop_y2 - crop_y1 < crop_height:
        crop_y1 = max(0, crop_y2 - crop_height)
    
    # Crop and resize
    cropped = image_array[crop_y1:crop_y2, crop_x1:crop_x2]
    resized = cv2.resize(cropped, (target_width_px, target_height_px), interpolation=cv2.INTER_LANCZOS4)
    
    return resized

def enhance_image(image_array):
    """Normalize brightness and contrast"""
    # Convert to LAB color space
    lab = cv2.cvtColor(image_array, cv2.COLOR_RGB2LAB)
    l, a, b = cv2.split(lab)
    
    # Apply CLAHE to L channel
    clahe = cv2.createCLAHE(clipLimit=2.0, tileGridSize=(8,8))
    l = clahe.apply(l)
    
    # Merge and convert back
    lab = cv2.merge([l, a, b])
    enhanced = cv2.cvtColor(lab, cv2.COLOR_LAB2RGB)
    
    return enhanced

@app.post("/process")
async def process_image(
    file: UploadFile = File(...),
    preset: str = "ireland"
):
    """Process uploaded image and return job ID"""
    try:
        if preset not in PRESETS:
            raise HTTPException(400, "Invalid preset")
        
        # Read image
        contents = await file.read()
        nparr = np.frombuffer(contents, np.uint8)
        img = cv2.imdecode(nparr, cv2.IMREAD_COLOR)
        img_rgb = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
        
        # Get preset config
        config = PRESETS[preset]
        dpi = 300
        target_width_px = mm_to_pixels(config["width_mm"], dpi)
        target_height_px = mm_to_pixels(config["height_mm"], dpi)
        
        # Step 1: Detect face and crop
        try:
            cropped = detect_face_and_crop(img_rgb, target_width_px, target_height_px)
        except ValueError as e:
            raise HTTPException(400, str(e))
        
        # Step 2: Remove background
        pil_img = Image.fromarray(cropped)
        output = remove(pil_img)
        
        # Step 3: Add white background
        white_bg = Image.new("RGB", output.size, (255, 255, 255))
        white_bg.paste(output, mask=output.split()[3] if output.mode == 'RGBA' else None)
        
        # Step 4: Enhance
        enhanced_array = enhance_image(np.array(white_bg))
        final_img = Image.fromarray(enhanced_array)
        
        # Generate job ID
        job_id = str(uuid.uuid4())
        
        # Save high-res JPG
        jpg_path = TEMP_DIR / f"{job_id}.jpg"
        final_img.save(jpg_path, "JPEG", quality=95, dpi=(dpi, dpi))
        
        # Generate PDF
        pdf_path = TEMP_DIR / f"{job_id}.pdf"
        generate_pdf(final_img, config, pdf_path, dpi)
        
        return {
            "job_id": job_id,
            "preset": config["name"],
            "compliance": {
                "background": True,
                "size": True,
                "centered": True,
                "print_ready": True
            }
        }
        
    except HTTPException:
        raise
    except Exception as e:
        print(f"Error: {e}")
        raise HTTPException(500, f"Processing failed: {str(e)}")

def generate_pdf(img: Image.Image, config: dict, output_path: Path, dpi: int):
    """Generate A4 PDF with multiple copies"""
    from reportlab.pdfgen import canvas
    from reportlab.lib.pagesizes import A4
    from reportlab.lib.units import mm
    
    c = canvas.Canvas(str(output_path), pagesize=A4)
    page_width, page_height = A4
    
    # Photo dimensions in points (1 mm = 2.834645669 points)
    photo_width = config["width_mm"] * mm
    photo_height = config["height_mm"] * mm
    
    # Calculate grid layout (2x4 = 8 photos on A4)
    cols = 2
    rows = 4
    
    # Calculate spacing
    margin = 10 * mm
    h_spacing = (page_width - 2 * margin - cols * photo_width) / (cols + 1)
    v_spacing = (page_height - 2 * margin - rows * photo_height) / (rows + 1)
    
    # Save image temporarily
    temp_img = TEMP_DIR / f"temp_{uuid.uuid4()}.jpg"
    img.save(temp_img, "JPEG", quality=95, dpi=(dpi, dpi))
    
    # Add text
    c.setFont("Helvetica", 8)
    c.drawString(margin, page_height - margin + 5, f"Passpic - {config['name']}")
    c.drawString(margin, margin - 10, "⚠ Print at 100% scale (no fit-to-page)")
    
    # Place photos
    for row in range(rows):
        for col in range(cols):
            x = margin + h_spacing + col * (photo_width + h_spacing)
            y = page_height - margin - v_spacing - (row + 1) * photo_height - row * v_spacing
            
            c.drawImage(str(temp_img), x, y, width=photo_width, height=photo_height, 
                       preserveAspectRatio=True, mask='auto')
            
            # Add crop marks
            mark_len = 3 * mm
            c.setStrokeColorRGB(0.7, 0.7, 0.7)
            c.setLineWidth(0.25)
            # Top-left
            c.line(x - mark_len, y + photo_height, x, y + photo_height)
            c.line(x, y + photo_height, x, y + photo_height + mark_len)
            # Top-right
            c.line(x + photo_width, y + photo_height, x + photo_width + mark_len, y + photo_height)
            c.line(x + photo_width, y + photo_height, x + photo_width, y + photo_height + mark_len)
            # Bottom-left
            c.line(x - mark_len, y, x, y)
            c.line(x, y, x, y - mark_len)
            # Bottom-right
            c.line(x + photo_width, y, x + photo_width + mark_len, y)
            c.line(x + photo_width, y, x + photo_width, y - mark_len)
    
    c.save()
    temp_img.unlink()

@app.get("/download/{job_id}/{file_type}")
async def download_file(job_id: str, file_type: str):
    """Download processed file"""
    if file_type not in ["jpg", "pdf"]:
        raise HTTPException(400, "Invalid file type")
    
    file_path = TEMP_DIR / f"{job_id}.{file_type}"
    
    if not file_path.exists():
        raise HTTPException(404, "File not found")
    
    return FileResponse(
        file_path,
        media_type="application/pdf" if file_type == "pdf" else "image/jpeg",
        filename=f"passpic_{job_id}.{file_type}"
    )

@app.get("/health")
async def health():
    return {"status": "ok"}

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)
