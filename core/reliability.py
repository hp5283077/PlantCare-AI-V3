
def assess_reliability(top_predictions):

    if len(top_predictions) < 2:
        raise ValueError("At least two predictions required")

    first_score = top_predictions[0]["confidence"]
    second_score = top_predictions[1]["confidence"]

    margin = first_score - second_score

    if first_score >= 80 and margin >= 30:

        level = "High"
        accepted = True
        message = "High-confidence prediction."

    elif first_score >= 60 and margin >= 15:

        level = "Moderate"
        accepted = True
        message = "Prediction requires further verification."

    else:

        level = "Uncertain"
        accepted = False
        message = (
            "The model is uncertain. Upload a clearer "
            "image containing a single plant leaf."
        )

    return {
        "reliability_level": level,
        "prediction_margin": round(margin, 2),
        "prediction_accepted": accepted,
        "message": message
    }


if __name__ == "__main__":

    test_predictions = [
        {"class": "Potato_Late_blight", "confidence": 82.17},
        {"class": "Potato_Early_blight", "confidence": 12.28},
        {"class": "Tomato_Late_blight", "confidence": 5.50}
    ]

    result = assess_reliability(test_predictions)

    for key, value in result.items():
        print(f"{key}: {value}")

    print("\nReliability test completed!")
