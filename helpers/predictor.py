import numpy as np
from PIL import Image

def predict_leaf(image, model=None):
    img = image.convert("RGB").resize((224, 224))
    arr = np.array(img, dtype=np.float32) / 255.0
    if model is not None:
        preds = model.predict(np.expand_dims(arr, axis=0), verbose=0)
        idx = int(np.argmax(preds[0]))
        conf = float(np.max(preds[0])) * 100
        return f"Class {idx}", conf
    return "Healthy Leaf (Demo)", 92.5
