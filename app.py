from flask import Flask, render_template, request
from models import generate_image
from utils import save_image

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def index():
    if request.method == "POST":
        prompt = request.form["prompt"]
        image_url = generate_image(prompt)
        image_path = save_image(image_url)
        return render_template("index.html", image_path=image_path)
    return render_template("index.html")

if __name__ == "__main__":
    app.run(debug=True)
