from pathlib import Path
import keras
import json

ROOT = Path(__file__).resolve().parent.parent

MODEL_PATH = ROOT / "models" / "PlantCare_AI_V3_Hybrid_Best.keras"

model = keras.models.load_model(
    MODEL_PATH,
    compile=False
)

print("\nPlantCare AI V3 - Preprocessing Verification")
print("=" * 50)

for filename in [
    "hybrid_preprocessing_config.json",
    "hybrid_model_config.json",
    "hybrid_index_to_class.json"
]:
    print("\n", filename)

    with open(ROOT / "config" / filename, encoding="utf-8") as f:
        print(json.dumps(json.load(f), indent=2))

print("\nMODEL LAYERS")
print("=" * 50)

for layer in model.layers:
    print(layer.name, "-", type(layer).__name__)

print("\nNORMALIZATION LAYERS")
print("=" * 50)

def inspect_layers(network):
    for layer in network.layers:
        if type(layer).__name__ in [
            "Rescaling",
            "Normalization",
            "Lambda"
        ]:
            print(layer.name)
            print(layer.get_config())

        if isinstance(layer, keras.Model):
            inspect_layers(layer)

inspect_layers(model)

print("\nVerification completed!")