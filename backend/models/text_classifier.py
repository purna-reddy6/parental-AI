from transformers import pipeline

classifier = pipeline(
    "text-classification",
    model="unitary/toxic-bert"
)

def classify_text(text):
    result = classifier(text)
    return result[0]