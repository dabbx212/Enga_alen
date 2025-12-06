import os
from fastapi import FastAPI, File, UploadFile, HTTPException
from fastapi.middleware.cors import CORSMiddleware

from vision_helper import analyze_image_labels_bytes
from prompt_builder import build_prompt_from_labels
from gemini_helper import generate_with_gemini

app = FastAPI(title="Image → Story MVP")

# Allow local frontend to call the API during development
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://127.0.0.1:5500", "http://localhost:3000", "http://127.0.0.1:3000", "file://"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

PROJECT_ID = os.getenv("PROJECT_ID", "YOUR_PROJECT_ID")
REGION = os.getenv("REGION", "us-central1")


@app.post("/analyze-image/")
async def analyze_image(file: UploadFile = File(...)):
    contents = await file.read()
    if not contents:
        raise HTTPException(status_code=400, detail="Empty file")

    try:
        labels = analyze_image_labels_bytes(contents)
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Vision error: {e}")

    prompt = build_prompt_from_labels(labels)
    story = generate_with_gemini(prompt, project_id=PROJECT_ID, region=REGION)

    return {"labels": labels, "story": story}
