 import os
import numpy as np
from PIL import Image

CLASS_NAMES = [
    "Healthy Leaf",
    "Bacterial Blight",
    "Leaf Spot",
    "Rust",
]

_model = None
_model_checked = False


def _get_model():
    global _model, _model_checked
    if _model_checked:
        return _model
    _model_checked = True
    try:
        import tensorflow as tf
        model_path = os.path.join(os.path.dirname(os.path.dirname(__file__)), "model1.h5")
        if os.path.exists(model_path):
            _model = tf.keras.models.load_model(model_path, compile=False)
    except Exception:
        _model = None
    return _model


def predict(uploaded_image):
    img = Image.open(uploaded_image).convert("RGB").resize((224, 224))
    arr = np.expand_dims(np.array(img, dtype=np.float32) / 255.0, axis=0)

    model = _get_model()
    if model is not None:
        preds = model.predict(arr, verbose=0)[0]
        idx = int(np.argmax(preds))
        conf = float(preds[idx]) * 100.0
        label = CLASS_NAMES[idx] if idx < len(CLASS_NAMES) else f"Class {idx}"
        return f"{conf:.2f}% confidence", label

    mean_rgb = arr.mean(axis=(0, 1, 2))
    if mean_rgb[1] > mean_rgb[0] * 1.12 and mean_rgb[1] > mean_rgb[2] * 1.12:
        return "86.40% confidence (demo fallback)", "Healthy Leaf"
    return "81.20% confidence (demo fallback)", "Leaf Spot"
