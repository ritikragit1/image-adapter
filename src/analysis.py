
# src/analysis.py
import cv2
import numpy as np

try:
    from paddleocr import PaddleOCR
    _ocr = PaddleOCR(use_angle_cls=True, lang='en')
except Exception:
    _ocr = None

def load_image_bgr(path):
    img = cv2.imread(path, cv2.IMREAD_COLOR)
    return img

def saliency_mask(img):
    """CPU-friendly fallback saliency/mask.
    Tries OpenCV saliency if available, otherwise uses simple threshold + morphology.
    Returns mask as uint8 0/255."""
    try:
        sal = cv2.saliency.StaticSaliencySpectralResidual_create()
        ok, salmap = sal.computeSaliency(cv2.cvtColor(img, cv2.COLOR_BGR2GRAY))
        if ok:
            salmap = (salmap * 255).astype('uint8')
            _, mask = cv2.threshold(salmap, 0, 255, cv2.THRESH_OTSU)
            kernel = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (15,15))
            mask = cv2.morphologyEx(mask, cv2.MORPH_CLOSE, kernel)
            return mask
    except Exception:
        pass

    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    blur = cv2.GaussianBlur(gray, (7,7), 0)
    _, mask = cv2.threshold(blur, 0, 255, cv2.THRESH_BINARY + cv2.THRESH_OTSU)
    kernel = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (25,25))
    mask = cv2.morphologyEx(mask, cv2.MORPH_CLOSE, kernel)
    return mask

def run_ocr(img_bgr):
    """Return list of boxes [{'box': [[x1,y1],[x2,y2],[x3,y3],[x4,y4]], 'text': '...'}]"""
    if _ocr is None:
        return []
    img_rgb = cv2.cvtColor(img_bgr, cv2.COLOR_BGR2RGB)
    res = _ocr.ocr(img_rgb, cls=True)
    out = []
    for line in res:
        box = line[0]
        txt = line[1][0]
        out.append({'box': box, 'text': txt})
    return out
