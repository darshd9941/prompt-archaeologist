import gradio as gr
from analyzer import analyze_image
from prompt_generator import format_full_output

MIME_MAP = {
    ".png": "image/png",
    ".jpg": "image/jpeg",
    ".jpeg": "image/jpeg",
    ".webp": "image/webp",
    ".gif": "image/gif",
}


def run_analysis(image):
    if image is None:
        return "Please upload an image.", "", "", "", "", "", ""

    image_path = image if isinstance(image, str) else image.name
    ext = image_path.rsplit(".", 1)[-1].lower()
    mime = MIME_MAP.get(f".{ext}", "image/jpeg")

    with open(image_path, "rb") as f:
        image_bytes = f.read()

    analysis = analyze_image(image_bytes, mime)
    result = format_full_output(analysis)

    analysis_text = ""
    raw = result.get("raw_analysis", {})
    for key in ["artistic_style", "lighting", "composition", "color_palette",
                 "subject_treatment", "texture", "medium", "mood", "technical_markers"]:
        val = raw.get(key, "N/A")
        label = key.replace("_", " ").title()
        analysis_text += f"**{label}:** {val}\n\n"

    lora_text = result["lora_recommendations"]
    if not lora_text.strip():
        lora_text = "No specific LoRA recommendations for this style."

    cfg_text = f"**CFG Scale:** {result['cfg_scale']}\n**Sampler:** {result['sampler']}\n**Steps:** {result['steps']}"

    return (
        analysis_text,
        result["sd_prompt"],
        result["negative_prompt"],
        lora_text,
        cfg_text,
        result["style_dna"],
    )


with gr.Blocks(
    title="Prompt Archaeologist",
    theme=gr.themes.Soft(),
    css="""
    .header-text { text-align: center; margin-bottom: 1rem; }
    .output-box textarea { font-family: monospace !important; }
    """
) as demo:
    gr.Markdown(
        """
        <div class="header-text">
        <h1>Prompt Archaeologist</h1>
        <p>Upload any AI-generated image to reverse-engineer the Stable Diffusion / Flux prompt behind it.</p>
        </div>
        """
    )

    with gr.Row():
        with gr.Column(scale=1):
            image_input = gr.Image(type="filepath", label="Upload Image", height=400)
            analyze_btn = gr.Button("Analyze Image", variant="primary", size="lg")

        with gr.Column(scale=2):
            with gr.Tabs():
                with gr.TabItem("Style DNA"):
                    style_dna_output = gr.Markdown(label="Style DNA Summary")

                with gr.TabItem("Analysis"):
                    analysis_output = gr.Markdown(label="Detailed Analysis")

                with gr.TabItem("SD/Flux Prompt"):
                    prompt_output = gr.Textbox(
                        label="Positive Prompt",
                        lines=4,
                        interactive=False,
                        elem_classes=["output-box"],
                    )
                    negative_output = gr.Textbox(
                        label="Negative Prompt",
                        lines=3,
                        interactive=False,
                        elem_classes=["output-box"],
                    )

                with gr.TabItem("Settings"):
                    settings_output = gr.Markdown(label="Recommended Settings")
                    lora_output = gr.Markdown(label="LoRA Recommendations")

    analyze_btn.click(
        fn=run_analysis,
        inputs=[image_input],
        outputs=[
            analysis_output,
            prompt_output,
            negative_output,
            lora_output,
            settings_output,
            style_dna_output,
        ],
    )

if __name__ == "__main__":
    demo.launch()
