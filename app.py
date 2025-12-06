# from fastapi import FastAPI, File, UploadFile
# from tempfile import NamedTemporaryFile
# from vision_example import analyze_image_labels
# from vertex_example import generate_story

# app = FastAPI()

# @app.post("/analyze-image/")
# async def analyze_image(file: UploadFile = File(...)):
#     # Save upload to a temp file
#     with NamedTemporaryFile(delete=False, suffix=file.filename) as tmp:
#         tmp.write(await file.read())
#         tmp_path = tmp.name

#     labels = analyze_image_labels(tmp_path)
#     prompt = f"Create a short business story and social media post idea for these labels: {', '.join(labels)}"
#     story = generate_story(prompt)
#     return {"labels": labels, "story": story}


from google.cloud import aiplatform

PROJECT_ID = "your-project-id"
REGION = "us-central1"  # or your region

def generate_story(prompt: str, max_output_tokens: int = 300):
    aiplatform.init(project=PROJECT_ID, location=REGION)
    # Use a built-in text generation model, e.g., "text-bison@001" or your deployed model id.
    model = aiplatform.TextGenerationModel.from_pretrained("text-bison@001")
    response = model.predict(prompt, max_output_tokens=max_output_tokens)
    return response.text

if __name__ == "__main__":
    labels = ["sunset", "coast", "startup team"]
    prompt = f"Generate a short business story and social post idea for these image labels: {', '.join(labels)}.\nInclude a main caption, three hashtag suggestions, and two short reply templates."
    print(generate_story(prompt))