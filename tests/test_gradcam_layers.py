from pathlib import Path
import tensorflow as tf
from tensorflow import keras

BASE_DIR = Path(__file__).resolve().parent.parent

MODEL_PATH = (
    BASE_DIR
    / "models"
    / "PlantCare_AI_V3_Hybrid_Best.keras"
)

print("=" * 60)
print("PLANTCARE AI V3 - GRAD-CAM LAYER INSPECTION")
print("=" * 60)

model = keras.models.load_model(
    MODEL_PATH,
    compile=False
)

def inspect_layers(network, depth=0):

    for layer in network.layers:

        indent = "    " * depth

        print(
            f"{indent}{layer.name} | "
            f"{type(layer).__name__}"
        )

        if isinstance(layer, keras.Model):
            inspect_layers(layer, depth + 1)

inspect_layers(model)

print("=" * 60)
print("Layer inspection completed!")