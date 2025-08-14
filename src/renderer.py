
# src/renderer.py
import numpy as np
import cv2
from PIL import Image, ImageDraw, ImageFont

def composite_subject(img_bgr, mask255, bg_bgr, paste_xy):
    x, y = paste_xy
    H, W = img_bgr.shape[:2]
    mask = (mask255.astype('float32') / 255.0)[:, :, None]
    roi = bg_bgr[y:y+H, x:x+W].astype('float32')
    composed = (roi * (1.0 - mask) + img_bgr.astype('float32') * mask).astype('uint8')
    bg_bgr[y:y+H, x:x+W] = composed
    return bg_bgr

def draw_texts(bg_bgr, boxes):
    # simple draw: write detected texts at their top-left positions
    img_rgb = cv2.cvtColor(bg_bgr, cv2.COLOR_BGR2RGB)
    pil = Image.fromarray(img_rgb)
    draw = ImageDraw.Draw(pil)
    try:
        font = ImageFont.truetype("DejaVuSans.ttf", 18)
    except Exception:
        font = ImageFont.load_default()
    for b in boxes:
        try:
            # compute top-left from bbox
            coords = b.get('box')
            if coords:
                x = int(coords[0][0])
                y = int(coords[0][1])
            else:
                x, y = 10, 10
            draw.text((x, y), b.get('text', ''), font=font, fill=(255,255,255))
        except Exception:
            pass
    out = cv2.cvtColor(np.array(pil), cv2.COLOR_RGB2BGR)
    return out
