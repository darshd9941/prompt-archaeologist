# Prompt Archaeologist

**Upload any AI image → get back a ready-to-use SD/Flux prompt + full style analysis.**

Reverse-engineer the prompt behind any AI-generated image using Claude's vision capabilities.

## Problem

You see a stunning AI-generated image but have no idea what prompt created it. Manually crafting prompts to match a specific style is tedious and inconsistent.

## Solution

Prompt Archaeologist analyzes any AI image with Claude's vision API and extracts:

- **Artistic style, lighting, composition, color palette, mood** breakdown
- **Ready-to-use SD/Flux positive prompt** (comma-separated, weighted)
- **Negative prompt** tuned to avoid artifacts
- **LoRA recommendations** for matching the style
- **CFG scale, sampler, and step count** suggestions
- **Style DNA** — a concise identity summary of the image

## Screenshots

<!-- ![Prompt Archaeologist UI](screenshots/ui.png) -->

## Installation

```bash
git clone https://github.com/darshd9941/prompt-archaeologist.git
cd prompt-archaeologist
pip install -r requirements.txt
```

Set your Anthropic API key:

```bash
cp .env.example .env
# Edit .env and add your ANTHROPIC_API_KEY
```

## Usage

```bash
python app.py
```

Open the Gradio UI (default: `http://localhost:7860`), upload an image, and click **Analyze Image**.

## How It Works

1. You upload an image (any AI-generated art, photos, illustrations)
2. The image is sent to Claude's vision API with a detailed analysis prompt
3. Claude analyzes artistic style, lighting, composition, color, texture, and more
4. Results are formatted into SD/Flux-compatible prompts with negative prompts and settings

## Tech Stack

- **Claude API** (vision) — image analysis engine
- **Gradio** — web UI
- **Pillow** — image handling

## License

MIT — see [LICENSE](LICENSE)
