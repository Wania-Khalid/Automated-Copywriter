from flask import Flask, render_template, request, send_file, url_for
import pandas as pd
import os
import uuid

from prompt_builder import build_prompt
from llm_client import  generate_text
from output_parser import parse_response

app = Flask(__name__)

# Folders
UPLOAD_FOLDER = "uploads"
OUTPUT_FOLDER = "outputs"

os.makedirs(UPLOAD_FOLDER, exist_ok=True)
os.makedirs(OUTPUT_FOLDER, exist_ok=True)


# -------------------------
# HOME PAGE
# -------------------------
@app.route("/")
def index():
    return render_template("index.html")


# -------------------------
# SINGLE COPY GENERATION
# -------------------------
@app.route("/generate", methods=["POST"])
def generate_copy():

    product_name = request.form.get("product_name")
    platform = request.form.get("platform")
    tone = request.form.get("tone")

    if not product_name or not platform or not tone:
        return "Missing fields", 400

    # Build prompt
    prompt = build_prompt(product_name, platform, tone)

    # Call LLM
    response = generate_text(prompt)

    # Parse output
    parsed = parse_response(response)

    result = {
        "headline": parsed.headline,
        "body": parsed.body,
        "cta": parsed.cta
    }

    return render_template("index.html", result=result)


# -------------------------
# CSV UPLOAD + PROCESSING
# -------------------------
@app.route("/upload", methods=["POST"])
def upload_csv():

    if "file" not in request.files:
        return "No file uploaded", 400

    file = request.files["file"]

    if file.filename == "":
        return "No selected file", 400

    # Save uploaded file
    file_id = str(uuid.uuid4())
    input_path = os.path.join(UPLOAD_FOLDER, f"{file_id}.csv")
    file.save(input_path)

    # Read CSV
    df = pd.read_csv(input_path)

    results = []

    for _, row in df.iterrows():

        product_name = row["product_name"]
        platform = row["platform"]
        tone = row["tone"]

        prompt = build_prompt(product_name, platform, tone)

        response = generate_text(prompt)

        parsed = parse_response(response)

        results.append({
            "product_name": product_name,
            "platform": platform,
            "tone": tone,
            "headline": parsed.headline,
            "body": parsed.body,
            "cta": parsed.cta
        })

    # Save output CSV
    output_filename = f"{file_id}_output.csv"
    output_path = os.path.join(OUTPUT_FOLDER, output_filename)

    output_df = pd.DataFrame(results)
    output_df.to_csv(output_path, index=False)

    # Download link (SAFE)
    download_link = url_for("download", file_id=file_id)

    return render_template("result.html", data=results, download_link=download_link)


# -------------------------
# DOWNLOAD FILE
# -------------------------
@app.route("/download/<file_id>")
def download(file_id):

    filename = f"{file_id}_output.csv"
    path = os.path.join(OUTPUT_FOLDER, filename)

    if not os.path.exists(path):
        return "File not found", 404

    return send_file(path, as_attachment=True)


# -------------------------
# RUN APP
# -------------------------
if __name__ == "__main__":
    app.run(debug=True)