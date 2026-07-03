from flask import Flask, render_template, request
import os
from cv_sorting import sort_cvs_by_skills

app = Flask(__name__)

UPLOAD_FOLDER = "uploads"
app.config["UPLOAD_FOLDER"] = UPLOAD_FOLDER

os.makedirs(UPLOAD_FOLDER, exist_ok=True)


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/upload", methods=["POST"])
def upload():
    files = request.files.getlist("cvs")
    required_skills = request.form["required_skills"]

    # Delete old uploaded CVs
    for old_file in os.listdir(app.config["UPLOAD_FOLDER"]):
        old_path = os.path.join(app.config["UPLOAD_FOLDER"], old_file)
        os.remove(old_path)

    # Save multiple uploaded CVs
    for file in files:
        if file.filename:
            file.save(os.path.join(app.config["UPLOAD_FOLDER"], file.filename))

    results = sort_cvs_by_skills(
        app.config["UPLOAD_FOLDER"],
        required_skills
    )

    return render_template("result.html", results=results)


if __name__ == "__main__":
    app.run(debug=True)