from transformers import pipeline

image_model = pipeline(
    "image-classification"
)

def classify_image(image):

    return image_model(image)
