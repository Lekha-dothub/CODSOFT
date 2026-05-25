from flask import Flask, render_template, request, send_from_directory
from transformers import BlipProcessor, BlipForConditionalGeneration
from PIL import Image
import os

app = Flask(__name__)

# Upload folder
UPLOAD_FOLDER = "uploads"
app.config["UPLOAD_FOLDER"] = UPLOAD_FOLDER

# Create uploads folder if it doesn't exist
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

# Load AI model
processor = BlipProcessor.from_pretrained(
    "Salesforce/blip-image-captioning-base"
)

model = BlipForConditionalGeneration.from_pretrained(
    "Salesforce/blip-image-captioning-base"
)

# Home page
@app.route("/", methods=["GET", "POST"])
def home():

    caption = None
    image_file = None

    if request.method == "POST":

        file = request.files["image"]

        if file:

            # Save uploaded image
            image_file = file.filename

            filepath = os.path.join(
                app.config["UPLOAD_FOLDER"],
                image_file
            )

            file.save(filepath)

            # Open image
            image = Image.open(filepath).convert("RGB")

            # Process image
            inputs = processor(
                image,
                return_tensors="pt"
            )

            # Generate caption
            output = model.generate(**inputs)

            # Decode caption
            caption = processor.decode(
                output[0],
                skip_special_tokens=True
            )

    return render_template(
        "index.html",
        caption=caption,
        image_file=image_file
    )

# Route to display uploaded images
@app.route('/uploads/<filename>')
def uploaded_file(filename):

    return send_from_directory(
        app.config['UPLOAD_FOLDER'],
        filename
    )

# Run Flask app
if __name__ == "__main__":
    app.run(debug=True)