from flask import Flask, render_template, request
from PIL import Image
from rembg import remove
import io, base64

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def index():
    result_image_base64 = None

    if request.method == "POST":
        if "image" not in request.files:
            return "No file uploaded", 400

        file = request.files["image"]
        input_image = Image.open(file.stream).convert("RGBA")

        # Remove background
        output_image = remove(input_image)

        # Convert image to base64 for HTML
        buf = io.BytesIO()
        output_image.save(buf, format="PNG")
        buf.seek(0)
        result_image_base64 = base64.b64encode(buf.read()).decode("utf-8")

    return render_template("index.html", result_image=result_image_base64)

# if __name__ == "__main__":
#     app.run(debug=True)
if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)

