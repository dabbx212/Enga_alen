from typing import List
import os
try:
    from google.cloud import vision
except Exception:
    vision = None


def analyze_image_labels_bytes(image_bytes: bytes) -> List[str]:
    """Return a list of label descriptions for the provided image bytes.

    If the environment variable `USE_MOCKS` is set to a truthy value, return
    deterministic mock labels so the app can be demoed without GCP credentials.
    """
    use_mocks = os.getenv("USE_MOCKS")
    if use_mocks and use_mocks != "0":
        return ["sunset", "coastline", "team", "startup"]

    if vision is None:
        raise RuntimeError("google.cloud.vision is not available and USE_MOCKS is not set")

    client = vision.ImageAnnotatorClient()
    image = vision.Image(content=image_bytes)
    response = client.label_detection(image=image)
    if getattr(response, "error", None) and getattr(response.error, "message", None):
        # propagate a readable error
        raise RuntimeError(f"Vision API error: {response.error.message}")
    labels = [label.description for label in response.label_annotations]
    return labels
