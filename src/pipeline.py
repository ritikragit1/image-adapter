
# src/pipeline.py
import os
import cv2
from .analysis import load_image_bgr, saliency_mask, run_ocr
from .layout import bbox_from_mask, decide_mode
from .background import expand_canvas_and_naive_fill
from .renderer import composite_subject, draw_texts

def process_path_to_path(infile, out_w, out_h, outpath):
    img = load_image_bgr(infile)
    if img is None:
        raise FileNotFoundError(f'Could not open {infile}')
    mask = saliency_mask(img)  # 0/255 mask
    boxes = run_ocr(img)
    H, W = img.shape[:2]
    safe = bbox_from_mask(mask)
    mode = decide_mode(W, H, out_w, out_h, safe)
    if mode == 'crop':
        # simple center-crop that contains safe bbox if possible
        cx = W // 2
        cy = H // 2
        # compute target crop box in source coordinates
        src_ar = W / H
        tgt_ar = out_w / out_h
        if tgt_ar > src_ar:
            # need taller crop (reduce width)
            crop_w = W
            crop_h = int(W / tgt_ar)
        else:
            crop_h = H
            crop_w = int(H * tgt_ar)
        x0 = max(0, cx - crop_w // 2)
        y0 = max(0, cy - crop_h // 2)
        crop = img[y0:y0+crop_h, x0:x0+crop_w]
        # resize crop to target
        out = cv2.resize(crop, (out_w, out_h), interpolation=cv2.INTER_AREA)
        # NOTE: this path currently loses text/logo repositioning; it's fine for MVP
        cv2.imwrite(outpath, out)
        return outpath
    else:
        # extend
        bg_canvas, paste_xy = expand_canvas_and_naive_fill(img, out_w, out_h)
        composed = composite_subject(img, mask, bg_canvas, paste_xy)
        final = draw_texts(composed, boxes)
        cv2.imwrite(outpath, final)
        return outpath
