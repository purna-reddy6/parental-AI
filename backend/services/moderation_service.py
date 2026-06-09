from backend.models.text_classifier import classify_text

def analyze_text(text):

    prediction = classify_text(text)

    if prediction["label"] == "toxic":
        status = "BLOCK"
    else:
        status = "SAFE"

    return {
        "status": status,
        "prediction": prediction
    }