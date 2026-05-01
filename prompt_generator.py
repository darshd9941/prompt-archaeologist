def build_sd_prompt(analysis: dict) -> str:
    parts = []
    style = analysis.get("artistic_style", "")
    lighting = analysis.get("lighting", "")
    composition = analysis.get("composition", "")
    palette = analysis.get("color_palette", "")
    subject = analysis.get("subject_treatment", "")
    texture = analysis.get("texture", "")
    medium = analysis.get("medium", "")
    mood = analysis.get("mood", "")

    if style:
        parts.append(style)
    if medium:
        parts.append(medium)
    if subject:
        parts.append(subject)
    if lighting:
        parts.append(f"{lighting} lighting")
    if palette:
        parts.append(palette)
    if texture:
        parts.append(f"{texture} texture")
    if composition:
        parts.append(f"{composition} composition")
    if mood:
        parts.append(f"{mood} mood")

    raw_prompt = analysis.get("sd_prompt", "")
    if raw_prompt:
        return raw_prompt

    return ", ".join(parts)


def build_negative_prompt(analysis: dict) -> str:
    existing = analysis.get("negative_prompt", "")
    if existing:
        return existing

    defaults = (
        "ugly, blurry, low quality, deformed, disfigured, watermark, text, "
        "signature, bad anatomy, bad hands, extra digits, fewer digits, "
        "cropped, worst quality, low resolution, jpeg artifacts, duplicate, "
        "morbid, mutilated, poorly drawn face, mutation, extra limbs"
    )
    return defaults


def format_full_output(analysis: dict) -> dict:
    sd_prompt = build_sd_prompt(analysis)
    negative = build_negative_prompt(analysis)

    loras = analysis.get("lora_recommendations", [])
    lora_text = ""
    if loras:
        lora_lines = [f"- {l.get('name', l) if isinstance(l, dict) else l}: {l.get('description', '') if isinstance(l, dict) else ''}" for l in loras]
        lora_text = "\n".join(lora_lines)

    cfg = analysis.get("cfg_scale", 7)
    sampler = analysis.get("sampler", "DPM++ 2M Karras")
    steps = analysis.get("steps", 30)
    style_dna = analysis.get("style_dna", "")

    return {
        "sd_prompt": sd_prompt,
        "negative_prompt": negative,
        "lora_recommendations": lora_text,
        "cfg_scale": cfg,
        "sampler": sampler,
        "steps": steps,
        "style_dna": style_dna,
        "raw_analysis": analysis,
    }
