import os
from typing import Optional
try:
    from google.cloud import aiplatform
except Exception:
    aiplatform = None


def generate_with_gemini(prompt: str, project_id: Optional[str] = None, region: Optional[str] = None, max_output_tokens: int = 512, temperature: float = 0.2) -> str:
    """Generate text using Vertex AI (Gemini / text model).

    If `USE_MOCKS` is set, return a deterministic mocked story/caption/hashtags.
    """
    use_mocks = os.getenv("USE_MOCKS")
    if use_mocks and use_mocks != "0":
        # Return a structured mock response similar to what Gemini might return.
        return (
            "Business story:\n"
            "Two founders watched the sunset by the coast after pitching their idea. They realized the power of teamwork and community — and turned a small moment into a customer-first product.\n\n"
            "Caption: Golden-hour team, building something meaningful.\n"
            "Hashtags: #smallbiz #startup #sunset\n"
            "Replies: [\"Thanks — we appreciate the support!\", \"Glad you like it! Learn more on our site.\"]"
        )

    project_id = project_id or os.getenv("PROJECT_ID")
    region = region or os.getenv("REGION", "us-central1")
    model_id = os.getenv("GEMINI_MODEL_ID", "text-bison@001")

    if not project_id:
        return "[Error] PROJECT_ID is not configured"

    if aiplatform is None:
        return "[Error] google.cloud.aiplatform is not available"

    aiplatform.init(project=project_id, location=region)
    try:
        model = aiplatform.TextGenerationModel.from_pretrained(model_id)
        response = model.predict(prompt, max_output_tokens=max_output_tokens, temperature=temperature)
        if hasattr(response, "text"):
            return response.text
        return str(response)
    except Exception as exc:
        return f"[Error calling Vertex AI: {exc}]"
