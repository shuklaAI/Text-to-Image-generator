import os
import requests
from flask import send_from_directory

def save_image(image_url, folder="static/generated_images"):
    if not os.path.exists(folder):
        os.makedirs(folder)
    try:
        response = requests.get(image_url)
        image_name = f"{folder}/generated_image.png"
        with open(image_name, 'wb') as f:
            f.write(response.content)
        return image_name
    except Exception as e:
        return str(e)
