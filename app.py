import os
import markdown
import bleach

from flask import Flask, render_template, request, jsonify
from werkzeug.utils import secure_filename

from services.transcription_service import transcribe_audio
from services.meeting_analysis_service import analyze_meeting
from services.rag_service import (
    split_transcript,
    create_embeddings,
    create_faiss_index,
    answer_question
)

app = Flask(__name__)

meeting_chunks = []
meeting_index = None
meeting_analysis = ""
meeting_filename = ""


# REPORT FORMATTING FUNCTION
def format_analysis(analysis):

    html_report = markdown.markdown(
        analysis,
        extensions=["tables"]
    )

    allowed_tags = [
        "p", "strong", "em",
        "h1", "h2", "h3", "h4",
        "ul", "ol", "li",
        "table", "thead", "tbody",
        "tr", "th", "td",
        "blockquote", "hr", "br"
    ]

    clean_report = bleach.clean(
        html_report,
        tags=allowed_tags,
        strip=True
    )

    return clean_report


# YOUR EXISTING FLASK ROUTES START HERE
@app.route("/")
def home():
    return render_template("index.html")

@app.route("/upload", methods=["POST"])
def upload_meeting():
    global meeting_chunks, meeting_index
    global meeting_analysis, meeting_filename
    if "meeting_file" not in request.files:
        return "No file uploaded!"

    file = request.files["meeting_file"]

    if file.filename == "":
        return "Please select a file!"

    filename = secure_filename(file.filename)

    file_path = os.path.join("uploads", filename)

    file.save(file_path)

    file_extension = filename.rsplit(".", 1)[1].lower()

    if file_extension == "txt":

        with open(file_path, "r", encoding="utf-8") as f:
            transcript = f.read()

    elif file_extension in ["mp3", "wav", "m4a"]:

        transcript = transcribe_audio(file_path)

    else:
        return "Unsupported file format!"

    analysis = analyze_meeting(transcript)
    formatted_analysis = format_analysis(analysis)
    meeting_analysis = analysis
    meeting_filename = filename

    meeting_chunks = split_transcript(transcript)

    embeddings = create_embeddings(meeting_chunks)

    meeting_index = create_faiss_index(embeddings)
    return render_template(
        "results.html",
        analysis=formatted_analysis,
        filename=filename
    )
@app.route("/ask", methods=["POST"])
def ask_question():

    global meeting_chunks, meeting_index

    question = request.form.get("question")

    if not meeting_chunks or meeting_index is None:
        return "Please upload a meeting first!"

    answer = answer_question(
        question,
        meeting_chunks,
        meeting_index
    )

    return render_template(
        "results.html",
        analysis=meeting_analysis,
        filename=meeting_filename,
        answer=answer
    )
if __name__ == "__main__":
    app.run(debug=True)