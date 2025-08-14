# Image-Adapt — Open-source MVP

This is a starter repository for an open-source, aspect-ratio-agnostic **Image Adaptation** pipeline (MVP).
It contains a CPU-friendly fallback pipeline so you can test layout and flow locally, plus placeholders to
plug in **SAM (Segment Anything)**, **LaMa (inpainting)** and **PaddleOCR** later.

## What's included
- `src/` — pipeline modules (analysis, layout, background, renderer, pipeline entrypoint)
- `app/gradio_app.py` — simple Gradio demo
- `scripts/download_models.py` — helper to download model weights (edit with official URLs)
- `examples/demo1.jpg` — a tiny test image
- CI workflow for basic lint/tests

## Quickstart (Linux / macOS)
```bash
# 1. unzip or clone the repo
unzip image-adapt-starter.zip -d image-adapt-starter
cd image-adapt-starter

# 2. create a virtual env and activate
python3 -m venv venv
source venv/bin/activate

# 3. install core Python deps
pip install -r requirements.txt

# NOTE: For full performance with SAM/LaMa you need PyTorch with CUDA.
# If you have a GPU, install the correct torch build from https://pytorch.org

# 4. run the CPU fallback demo
python -m src.main --infile examples/demo1.jpg --out_w 1200 --out_h 628 --out out_demo.jpg

# 5. open out_demo.jpg to inspect result
```

## Next recommended steps
1. Validate the CPU fallback output (this lets you iterate on layout/UI).
2. Plug in SAM for accurate masks (see SAM repo, then update `src/analysis.py`).
3. Plug in LaMa (or Diffusers Stable Diffusion inpainting) to replace the naive fill.
4. Add OCR (PaddleOCR) to detect and preserve text/logo positions.
5. Deploy a Gradio demo to Hugging Face Spaces or run in Colab for free GPU.

If you'd like, I can:
- integrate SAM + LaMa code into the pipeline right away, or
- create a Colab notebook that runs the full pipeline on free GPU, or
- set up the Gradio app and a deployable Hugging Face Space config.

Tell me which of those you'd like next and I'll proceed.
