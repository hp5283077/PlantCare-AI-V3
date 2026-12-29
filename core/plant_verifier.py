from pathlib import Path
import json
import keras
import numpy as np
import tensorflow as tf
from PIL import Image, ImageOps

class PlantVerifier:
    def __init__(self):
        root = Path(__file__).resolve().parent.parent / 'models'
        self.model = keras.models.load_model(root / 'plant_verifier_v3_candidate.keras', compile=False)
        self.labels = json.loads((root / 'plant_verifier_v3_metadata.json').read_text(encoding='utf-8'))['class_names']
        if len(self.labels) != 5:
            raise ValueError('Unexpected verifier class count')

    def predict(self, image_path):
        with Image.open(image_path) as im:
            arr = np.asarray(ImageOps.exif_transpose(im).convert('RGB'), dtype=np.float32)
        batch = tf.expand_dims(tf.image.resize(arr, (224, 224), antialias=True), 0)
        scores = np.asarray(self.model.predict(batch, verbose=0))[0]
        if scores.shape != (5,) or not np.isfinite(scores).all():
            raise ValueError('Invalid verifier output')
        idx = int(np.argmax(scores))
        return self.labels[idx], float(scores[idx]) * 100
