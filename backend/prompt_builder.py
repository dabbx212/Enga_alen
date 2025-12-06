def build_prompt_from_labels(labels):
    labels_text = ", ".join(labels) if labels else "an image"
    prompt = (
        "You are a creative marketing assistant for small businesses.\n"
        f"Image labels: {labels_text}\n"
        "Please generate:\n"
        "1) A short business story (2 paragraphs) inspired by this image.\n"
        "2) A social post caption (1 or 2 sentences).\n"
        "3) Three hashtag suggestions.\n"
        "4) Two short reply templates for common comments.\n"
        "Use a friendly, professional tone and include seasonal hooks if relevant."
    )
    return prompt
