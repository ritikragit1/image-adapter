
# src/background.py
import numpy as np
import cv2

def expand_canvas_and_naive_fill(img_bgr, out_w, out_h):
    H, W = img_bgr.shape[:2]
    canvas = np.zeros((out_h, out_w, 3), dtype=img_bgr.dtype)
    x = (out_w - W) // 2
    y = (out_h - H) // 2
    canvas[y:y+H, x:x+W] = img_bgr
    # naive fill: blur and copy into empty regions
    mask_empty = (canvas.sum(axis=2) == 0)
    blurred = cv2.GaussianBlur(canvas, (51,51), 0)
    canvas[mask_empty] = blurred[mask_empty]
    return canvas, (x, y)
