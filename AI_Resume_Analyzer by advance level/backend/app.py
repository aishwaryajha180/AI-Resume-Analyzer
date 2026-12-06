from flask import Flask, render_template, request, jsonify
import os
from werkzeug.utils import secure_filename

from resume_parser import (
    extract_resume_text,
    extract_candidate_details,
    match_resume_with_job
)


# ==========================================
# PROJECT PATHS
# ==========================================

BASE_DIR = os.path.dirname(
    os.path.dirname(os.path.abspath(__file__))
)

TEMPLATE_FOLDER = os.path.join(
    BASE_DIR,
    "frontend",
    "templates"
)

STATIC_FOLDER = os.path.join(
    BASE_DIR,
    "frontend",
    "static"
)

UPLOAD_FOLDER = os.path.join(
    BASE_DIR,
    "uploads",
    "resumes"
)

os.makedirs(UPLOAD_FOLDER, exist_ok=True)


# ==========================================
# FLASK APPLICATION
# ==========================================

app = Flask(
    __name__,
    template_folder=TEMPLATE_FOLDER,
    static_folder=STATIC_FOLDER
)

app.config["UPLOAD_FOLDER"] = UPLOAD_FOLDER


# ==========================================
# HOME PAGE
# ==========================================

@app.route("/")
def home():

    return render_template("index.html")


# ==========================================
# UPLOAD RESUME
# ==========================================

@app.route("/upload", methods=["POST"])
def upload_resume():

    try:

        if "resume" not in request.files:

            return jsonify({
                "error": "No resume selected"
            }), 400


        resume = request.files["resume"]


        if resume.filename == "":

            return jsonify({
                "error": "No resume selected"
            }), 400


        extension = os.path.splitext(
            resume.filename
        )[1].lower()


        if extension not in [".pdf", ".docx"]:

            return jsonify({
                "error": "Only PDF and DOCX files are allowed"
            }), 400


        # Make filename safe

        filename = secure_filename(
            resume.filename
        )


        file_path = os.path.join(
            app.config["UPLOAD_FOLDER"],
            filename
        )


        # Save resume

        resume.save(file_path)


        # Extract resume text

        resume_text = extract_resume_text(
            file_path
        )


        # Extract candidate details

        candidate = extract_candidate_details(
            resume_text
        )


        return jsonify({

            "message":
                "Resume analyzed successfully",

            "filename":
                filename,

            "candidate":
                candidate,

            "text":
                resume_text

        })


    except Exception as error:

        print("UPLOAD ERROR:", error)

        return jsonify({

            "error":
                str(error)

        }), 500


# ==========================================
# MATCH RESUME WITH JOB
# ==========================================

@app.route("/match", methods=["POST"])
def match_resume():

    try:

        data = request.get_json()


        if not data:

            return jsonify({
                "error": "No data received"
            }), 400


        resume_text = data.get(
            "resume_text",
            ""
        )


        job_description = data.get(
            "job_description",
            ""
        )


        if not resume_text:

            return jsonify({
                "error": "Resume text is missing"
            }), 400


        if not job_description:

            return jsonify({
                "error": "Job description is missing"
            }), 400


        # Compare resume with job

        result = match_resume_with_job(
            resume_text,
            job_description
        )


        return jsonify(result)


    except Exception as error:

        print("MATCH ERROR:", error)

        return jsonify({

            "error":
                str(error)

        }), 500


# ==========================================
# START SERVER
# ==========================================

if __name__ == "__main__":

    app.run(
        debug=True
    )