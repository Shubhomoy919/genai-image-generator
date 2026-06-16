import os
import requests
from PIL import Image
from io import BytesIO
from config import HF_API_KEY


def generate_image(prompt):

    API_URL = (
        "https://api-inference.huggingface.co/models/"
        "stabilityai/stable-diffusion-2"
    )

    headers = {
        "Authorization": f"Bearer {HF_API_KEY}"
    }

    response = requests.post(
        API_URL,
        headers=headers,
        json={
            "inputs": prompt
        }
    )

    if response.status_code != 200:
        raise Exception(
            f"Hugging Face API Error: {response.status_code}\n"
            f"{response.text}"
        )

    image = Image.open(BytesIO(response.content))

    os.makedirs("generated_images", exist_ok=True)

    image_path = "generated_images/generated_image.png"

    image.save(image_path)

    return image_path