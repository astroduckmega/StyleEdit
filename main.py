from flask import Flask,render_template,request,flash
from werkzeug.utils import secure_filename
import os
import cv2
app = Flask(__name__)
app.secret_key = os.urandom(24).hex()  # or load from environment variable
UPLOAD_FOLDER = 'uploads'
app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER
ALLOWED_EXTENSIONS = {'webp', 'png', 'jpg', 'jpeg', 'gif'}
def allowed_file(filename):
    return '.' in filename and \
           filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS
def processImage(filename, operation):
    print(f"Processing {filename} with operation {operation}")
    img=cv2.imread(f"uploads/{filename}")
    match operation:
        case "Convert to Grayscale":
            imgProcessed=cv2.cvtColor(img,cv2.COLOR_BGR2GRAY)
            newFilename=f"static/{filename}"
            cv2.imwrite(newFilename, imgProcessed)
            return newFilename
        case "Convert to PNG":
            newFilename=f"static/{filename.split('.')[0]}.png"
            cv2.imwrite(newFilename, img)
            return newFilename
        case "Convert to JPG":
            newFilename=f"static/{filename.split('.')[0]}.jpg"
            cv2.imwrite(newFilename, img)
            return newFilename
        case "Convert to Webp":
            newFilename=f"static/{filename.split('.')[0]}.webp"
            cv2.imwrite(newFilename, img)
            return newFilename
    pass
@app.route("/")
def home():
    return render_template("index.html")

@app.route("/about")
def about():
    return render_template("about.html")

@app.route("/howtouse")
def howtouse():
    return render_template("howtouse.html")

@app.route("/contactus")
def contactus():
    return render_template("Contactus.html")

@app.route("/edit", methods=["GET", "POST"])
def edit():
    if request.method == "POST":
        operation = request.form.get("operation")
        if 'file' not in request.files:
            flash('No file part')
            return "error"
        file = request.files['file']
        # If the user does not select a file, the browser submits an
        # empty file without a filename.
        if file.filename == '':
            flash('No selected file')
            return "error no selected file"
        if file and allowed_file(file.filename):
            filename = secure_filename(file.filename)
            file.save(os.path.join(app.config['UPLOAD_FOLDER'], filename))
            new=processImage(filename,operation)
            flash(f"Image processed successfully and is available at <a href='/{new}' target='_blank'>here</a>")
            return render_template("index.html")
    return render_template("index.html")
if __name__ == "__main__":
    app.run(debug=True)