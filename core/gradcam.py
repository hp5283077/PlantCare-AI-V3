from pathlib import Path

import tensorflow as tf
from tensorflow import keras
import numpy as np
import cv2
from PIL import Image, ImageOps

BASE_DIR = Path(__file__).resolve().parent.parent

MODEL_PATH = (
    BASE_DIR / "models"
    / "PlantCare_AI_V3_Hybrid_Best.keras"
)


class GradCAM:

    def __init__(self, model=None):

        print("Initializing Grad-CAM engine...")

        self.model = (
            model if model is not None
            else keras.models.load_model(
                MODEL_PATH,
                compile=False
            )
        )

        self.backbone = self.model.get_layer(
            "efficientnetb0"
        )

        self.target_layer = self.backbone.get_layer(
            "top_conv"
        )

        self.pooling = self.model.get_layer(
            "global_average_pooling"
        )

        # Preserve the original model's input processing
        self.feature_model = keras.Model(
            inputs=self.model.inputs,
            outputs=self.pooling.input
        )

        # Preserve the original classification head
        self.classifier = keras.Model(
            inputs=self.pooling.input,
            outputs=self.model.outputs
        )

        print("Grad-CAM engine initialized!")

    def generate(self, image_path):

        with Image.open(image_path) as img:
            image = ImageOps.exif_transpose(
                img
            ).convert("RGB")

        original = np.array(image)

        image_tensor = tf.image.resize(
            original,
            (224, 224),
            method="bilinear",
            antialias=True
        )

        image_tensor = tf.expand_dims(
            image_tensor, axis=0
        )

        with tf.GradientTape() as tape:

            features = self.feature_model(
                image_tensor,
                training=False
            )

            tape.watch(features)

            predictions = self.classifier(
                features,
                training=False
            )

            predicted_index = int(
                tf.argmax(predictions[0]).numpy()
            )

            class_score = predictions[
                :, predicted_index
            ]

        gradients = tape.gradient(
            class_score,
            features
        )

        if gradients is None:
            raise RuntimeError(
                "Grad-CAM gradients unavailable."
            )

        weights = tf.reduce_mean(
            gradients,
            axis=(0, 1, 2)
        )

        heatmap = tf.reduce_sum(
            features[0] * weights,
            axis=-1
        )

        heatmap = tf.maximum(heatmap, 0)

        maximum = tf.reduce_max(heatmap)

        if float(maximum.numpy()) <= 0:
            raise RuntimeError(
                "No positive Grad-CAM activation."
            )

        heatmap = heatmap / maximum

        heatmap = heatmap.numpy()

        height, width = original.shape[:2]

        heatmap = cv2.resize(
            heatmap,
            (width, height)
        )

        colored_heatmap = cv2.applyColorMap(
            np.uint8(255 * heatmap),
            cv2.COLORMAP_JET
        )

        colored_heatmap = cv2.cvtColor(
            colored_heatmap,
            cv2.COLOR_BGR2RGB
        )

        overlay = cv2.addWeighted(
            original,
            0.60,
            colored_heatmap,
            0.40,
            0
        )

        confidence = float(
            predictions[0, predicted_index]
        ) * 100

        return {
            "heatmap": colored_heatmap,
            "overlay": overlay,
            "predicted_index": predicted_index,
            "confidence": round(confidence, 2)
        }


if __name__ == "__main__":

    engine = GradCAM()

    image_path = (
        BASE_DIR / "assets" / "test_leaf.jpg"
    )

    result = engine.generate(image_path)

    output_dir = BASE_DIR / "reports"

    output_dir.mkdir(
        parents=True,
        exist_ok=True
    )

    heatmap_path = output_dir / "gradcam_heatmap.jpg"

    overlay_path = output_dir / "gradcam_overlay.jpg"

    Image.fromarray(
        result["heatmap"]
    ).save(heatmap_path)

    Image.fromarray(
        result["overlay"]
    ).save(overlay_path)

    print("=" * 50)
    print("PLANTCARE AI V3 - GRAD-CAM RESULT")
    print("=" * 50)

    print(
        "Predicted index:",
        result["predicted_index"]
    )

    print(
        "Confidence:",
        result["confidence"],
        "%"
    )

    print("Heatmap saved:", heatmap_path)
    print("Overlay saved:", overlay_path)

    print("Grad-CAM test completed!")