
# src/layout.py
import numpy as np

def bbox_from_mask(mask):
    ys, xs = np.where(mask > 0)
    if len(xs) == 0:
        return None
    x1, x2 = xs.min(), xs.max()
    y1, y2 = ys.min(), ys.max()
    return (int(x1), int(y1), int(x2 - x1), int(y2 - y1))

def decide_mode(img_w, img_h, tgt_w, tgt_h, safe_bbox):
    # If no safe bbox, prefer extend
    if safe_bbox is None:
        return 'extend'
    sx, sy, sw, sh = safe_bbox
    if sw <= tgt_w and sh <= tgt_h:
        return 'crop'
    return 'extend'
