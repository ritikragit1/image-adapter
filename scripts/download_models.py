
# scripts/download_models.py
# This helper *does not* download models automatically by default.
# Edit the URLs below or follow model repos' official instructions.
import os

MODEL_DIR = os.path.join(os.path.dirname(__file__), '..', 'models')
os.makedirs(MODEL_DIR, exist_ok=True)

print('Model download helper. Please edit this script with official model URLs (SAM, LaMa, etc.)')
print('e.g., download SAM weights into models/sam_vit_h.pth and LaMa weights into models/lama.pth')
