# Backend scaffold — Image → Gemini MVP

This folder contains a minimal FastAPI backend that accepts an image upload, calls Google Cloud Vision to extract labels, builds a prompt, and calls Vertex AI (Gemini / text model) to generate a story and social suggestions.

Setup (local development)

1. Create a Python virtualenv and activate it:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
```

2. Install dependencies:

```powershell
python -m pip install -r requirements.txt
```

3. Set Google credentials and project info (PowerShell):

```powershell
$env:GOOGLE_APPLICATION_CREDENTIALS="C:\keys\gcp-sa.json"
$env:PROJECT_ID="your-project-id"
$env:REGION="us-central1"
```

4. Run the server:

```powershell
uvicorn app:app --reload --port 8000
```

5. Test the endpoint (curl or Postman):

```powershell
curl -X POST "http://127.0.0.1:8000/analyze-image/" -F "file=@sample.jpg"
```

Notes:
- Do not commit your service account JSON file. Add its path to `.gitignore`.
- `GEMINI_MODEL_ID` defaults to `text-bison@001` but you can set it to the model or endpoint name you want to use.
