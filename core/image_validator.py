
import cv2
import numpy as np
from PIL import Image, ImageOps


class ImageValidator:

    def __init__(self):
        self.min_width = 150
        self.min_height = 150
        self.blur_threshold = 60.0
        self.min_brightness = 35.0
        self.max_brightness = 220.0

    def validate(self, image_path):

        result = {
            "valid": True,
            "errors": [],
            "width": 0,
            "height": 0,
            "blur_score": 0.0,
            "brightness": 0.0
        }

        try:
            with Image.open(image_path) as img:
                image = ImageOps.exif_transpose(img)
                image = image.convert("RGB")

            width, height = image.size

            result["width"] = width
            result["height"] = height

            # Check image resolution
            if (
                width < self.min_width
                or height < self.min_height
            ):
                result["errors"].append(
                    "Image resolution is too low."
                )

            # Normalize size for quality analysis
            image.thumbnail((512, 512))

            image_array = np.array(image)

            gray = cv2.cvtColor(
                image_array,
                cv2.COLOR_RGB2GRAY
            )

            # Detect blurry images
            blur_score = float(
                cv2.Laplacian(
                    gray,
                    cv2.CV_64F
                ).var()
            )

            result["blur_score"] = round(
                blur_score, 2
            )

            if blur_score < self.blur_threshold:
                result["errors"].append(
                    "Image is blurry. Upload a clearer leaf image."
                )

            # Check image brightness
            brightness = float(np.mean(gray))

            result["brightness"] = round(
                brightness, 2
            )

            if brightness < self.min_brightness:
                result["errors"].append(
                    "Image is too dark."
                )

            elif brightness > self.max_brightness:
                result["errors"].append(
                    "Image is too bright."
                )

            result["valid"] = (
                len(result["errors"]) == 0
            )

        except Exception:
            result["valid"] = False
            result["errors"].append(
                "Invalid, unreadable or corrupted image."
            )

        return result


if __name__ == "__main__":

    validator = ImageValidator()

    print("Image Validator initialized successfully!")
    print("Image quality validation system ready.")
