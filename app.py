from flask import (
    Flask,
    render_template,
    request,
    send_file,
    url_for
)
import pandas as pd
import os
import uuid
from prompt_builder import build_prompt
from llm_client import generate_text
from output_parser import parse_response
from config import TEMPERATURE, TOP_P
app = Flask(__name__)
app.config["MAX_CONTENT_LENGTH"] = 5 * 1024 * 1024
UPLOAD_FOLDER = "uploads"
OUTPUT_FOLDER = "outputs"
os.makedirs(UPLOAD_FOLDER, exist_ok=True)
os.makedirs(OUTPUT_FOLDER, exist_ok=True)
# HOME
@app.route("/")
def index():
    return render_template("index.html")
# SINGLE GENERATION
@app.route("/generate", methods=["POST"])
def generate_copy():
    product_name = request.form.get("product_name", "").strip()
    platform = request.form.get("platform", "").strip()
    tone = request.form.get("tone", "").strip()
    if not product_name or not platform or not tone:
        return "Missing required fields", 400
    try:
        prompt = build_prompt(product_name, platform, tone)
        response = generate_text(prompt, TEMPERATURE, TOP_P)
        parsed = parse_response(response)
        result = {
            "headline": parsed.headline,
            "body": parsed.body,
            "cta": parsed.cta
        }
        return render_template("index.html", result=result)
    except Exception as e:
        return f"Error generating content: {str(e)}", 500
# CSV UPLOAD + BATCH
@app.route("/upload", methods=["POST"])
def upload_csv():
    if "file" not in request.files:
        return "No file uploaded", 400
    file = request.files["file"]
    if file.filename == "":
        return "No selected file", 400
    if not file.filename.lower().endswith(".csv"):
        return "Please upload a CSV file", 400
    try:
        file_id = str(uuid.uuid4())
        input_path = os.path.join(UPLOAD_FOLDER, f"{file_id}.csv")
        file.save(input_path)
        df = pd.read_csv(input_path)
        required_columns = {"product_name", "platform", "tone"}
        if not required_columns.issubset(df.columns):
            return "CSV must contain product_name, platform, tone", 400
        results = []
        for _, row in df.iterrows():
            product_name = str(row.get("product_name", "")).strip()
            platform = str(row.get("platform", "")).strip()
            tone = str(row.get("tone", "")).strip()
            if not product_name or not platform or not tone:
                continue
            try:
                prompt = build_prompt(product_name, platform, tone)
                response = generate_text(prompt, TEMPERATURE, TOP_P)
                parsed = parse_response(response)
                results.append({
                    "product_name": product_name,
                    "platform": platform,
                    "tone": tone,
                    "headline": parsed.headline,
                    "body": parsed.body,
                    "cta": parsed.cta
                })
            except Exception as e:
                print(f"Failed row {product_name}: {e}")
        if len(results) == 0:
            return "No valid rows processed", 400
        output_filename = f"{file_id}_output.csv"
        output_path = os.path.join(OUTPUT_FOLDER, output_filename)
        pd.DataFrame(results).to_csv(output_path, index=False)
        download_link = url_for("download", file_id=file_id)
        return render_template(
            "result.html",
            data=results,
            download_link=download_link
        )
    except Exception as e:
        return f"Processing error: {str(e)}", 500
# DOWNLOAD FIXED
@app.route("/download/<file_id>")
def download(file_id):
    filename = f"{file_id}_output.csv"
    path = os.path.join(OUTPUT_FOLDER, filename)
    if not os.path.isfile(path):
        return f"File not found: {path}", 404
    return send_file(
        path,
        as_attachment=True,
        download_name="ai_copywriter_output.csv"
    )
# RUN
if __name__ == "__main__":
    app.run(debug=True)