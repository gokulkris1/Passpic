# Passpic Backend

FastAPI backend for passport photo processing.

## Local Development

```bash
pip install -r requirements.txt
python main.py
```

Server runs on http://localhost:8000

## Deploy to Railway

1. Go to https://railway.app
2. Click "Start a New Project"
3. Select "Deploy from GitHub repo" (or "Empty Project")
4. If empty project:
   - Add service → Python
   - Upload this folder
5. Railway will auto-detect Python and install dependencies
6. Set custom start command: `uvicorn main:app --host 0.0.0.0 --port $PORT`
7. Wait 2-3 minutes for deployment
8. Copy the public URL (e.g., https://passpic-production.up.railway.app)

## Environment Variables

None required for MVP.

## Endpoints

- `POST /process` - Upload image, returns job_id
- `GET /download/{job_id}/jpg` - Download processed JPG
- `GET /download/{job_id}/pdf` - Download PDF sheet
- `GET /health` - Health check

## Auto-cleanup

Files in /tmp/passpic are automatically deleted after 1 hour.
