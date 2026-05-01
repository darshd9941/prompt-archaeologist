import os
import base64
import anthropic
from dotenv import load_dotenv

load_dotenv()

ANALYSIS_SCHEMA = {
    "artistic_style": "The dominant art style (e.g. photorealistic, anime, oil painting, digital art, concept art, watercolor)",
    "lighting": "Lighting description (e.g. golden hour, dramatic rim light, soft diffused, neon, chiaroscuro)",
    "composition": "Composition rules used (e.g. rule of thirds, centered, leading lines, negative space)",
    "color_palette": "Dominant colors and palette type (e.g. warm earth tones, cool desaturated, vibrant complementary)",
    "subject_treatment": "How the main subject is rendered (e.g. hyperdetailed face, minimalist silhouette, dynamic pose)",
    "texture": "Surface qualities (e.g. grain, smooth skin, rough stone, glossy, matte)",
    "medium": "Apparent medium (e.g. DSLR photo, 3D render, CG illustration, film still, polaroid)",
    "mood": "Emotional tone (e.g. melancholic, ethereal, intense, serene, dystopian)",
    "technical_markers": "Any artifacts or markers of AI generation (e.g. specific model signatures)"
}

ANALYSIS_PROMPT = """You are an expert AI image analyst specializing in reverse-engineering Stable Diffusion and Flux prompts from images.

Analyze this image in detail and return a JSON object with the following fields:
- artistic_style
- lighting
- composition
- color_palette
- subject_treatment
- texture
- medium
- mood
- technical_markers

Also provide:
- "sd_prompt": A ready-to-use Stable Diffusion / Flux positive prompt (comma-separated tags, weighted where appropriate)
- "negative_prompt": A negative prompt to avoid common artifacts
- "lora_recommendations": List of 2-3 LoRA suggestions with names and what they'd add
- "cfg_scale": Recommended CFG scale (1-20)
- "sampler": Recommended sampler name
- "steps": Recommended step count
- "style_dna": A 2-3 sentence summary of the image's signature style identity

Return ONLY valid JSON. No markdown fences, no extra text."""

MAX_DIMENSION = 1568


def encode_image(image_bytes: bytes, mime_type: str) -> str:
    return base64.standard_b64encode(image_bytes).decode("utf-8")


def analyze_image(image_bytes: bytes, mime_type: str) -> dict:
    api_key = os.environ.get("ANTHROPIC_API_KEY")
    if not api_key:
        raise ValueError("ANTHROPIC_API_KEY not set. Add it to .env or your environment.")

    client = anthropic.Anthropic(api_key=api_key)
    b64 = encode_image(image_bytes, mime_type)

    media_type = mime_type
    if mime_type == "image/jpg":
        media_type = "image/jpeg"

    response = client.messages.create(
        model="claude-sonnet-4-20250514",
        max_tokens=4096,
        messages=[
            {
                "role": "user",
                "content": [
                    {
                        "type": "image",
                        "source": {
                            "type": "base64",
                            "media_type": media_type,
                            "data": b64,
                        },
                    },
                    {
                        "type": "text",
                        "text": ANALYSIS_PROMPT,
                    },
                ],
            }
        ],
    )

    raw = response.content[0].text.strip()

    import json
    if raw.startswith("```"):
        raw = raw.split("\n", 1)[1]
        if raw.endswith("```"):
            raw = raw[:-3]
        raw = raw.strip()

    return json.loads(raw)
