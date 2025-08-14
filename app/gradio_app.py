
# app/gradio_app.py
import gradio as gr
from src.pipeline import process_path_to_path
from PIL import Image
import tempfile
import os

def infer(pil_img, w, h):
    tmp_in = tempfile.NamedTemporaryFile(suffix='.jpg', delete=False)
    tmp_out = tempfile.NamedTemporaryFile(suffix='.jpg', delete=False)
    pil_img.save(tmp_in.name)
    tmp_in.close(); tmp_out.close()
    try:
        outpath = process_path_to_path(tmp_in.name, int(w), int(h), tmp_out.name)
        return Image.open(outpath)
    finally:
        os.unlink(tmp_in.name)

demo = gr.Interface(
    fn=infer,
    inputs=[gr.Image(type='pil'), gr.Number(value=1080, label='Width'), gr.Number(value=1080, label='Height')],
    outputs=gr.Image(type='pil'),
    title='Image-Adapt MVP (CPU fallback)'
)

if __name__ == '__main__':
    demo.launch()
