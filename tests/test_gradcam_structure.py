from pathlib import Path
from tensorflow import keras

BASE_DIR = Path(__file__).resolve().parent.parent

MODEL_PATH = (
    BASE_DIR
    / "models"
    / "PlantCare_AI_V3_Hybrid_Best.keras"
)

model = keras.models.load_model(
    MODEL_PATH,
    compile=False
)

print("=" * 60)
print("PLANTCARE AI V3 - GRAD-CAM STRUCTURE")
print("=" * 60)

print("\nMAIN MODEL LAYERS\n")

for layer in model.layers:
    print(
        layer.name,
        "|",
        type(layer).__name__
    )

print("\nNESTED MODEL DETAILS\n")

for layer in model.layers:

    if isinstance(layer, keras.Model):

        print("Parent model:", layer.name)
        print("Input shape:", layer.input_shape)
        print("Output shape:", layer.output_shape)

        conv_layers = [
            item for item in layer.layers
            if isinstance(item, keras.layers.Conv2D)
        ]

        if conv_layers:
            print(
                "Last convolutional layer:",
                conv_layers[-1].name
            )

        print("-" * 50)

print("\nFULL MODEL SUMMARY\n")

model.summary()

print("\nStructure verification completed!")