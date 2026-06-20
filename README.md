# ✍️ Automated Copywriter

A modular, production-ready pipeline for AI-generated content at scale.

`Python` `Flask` `LLM` `CSV` `Automation` `Prompt-Engineering` `Retry-System`

---

## 🟢 What Even Is This?

Most AI writing tools are just simple wrappers around an LLM with no structure, no validation, and no real workflow.

**Automated Copywriter fixes that.**

It is a **modular AI content generation pipeline** that transforms structured input (CSV or prompts) into high-quality written output using a full processing system:

👉 **Input → Prompt Engineering → LLM → Validation → Retry → Export**

In short: you give structured data, and the system turns it into usable AI-generated content at scale.

---

## ⚙️ Features

| Feature | Description |
|---|---|
| 🧠 Prompt Builder | Converts structured data into optimized AI prompts |
| 📄 CSV Ingestion | Supports bulk content generation |
| 🤖 LLM Integration | Generates human-like text using AI APIs |
| 🔁 Retry Engine | Automatically retries failed requests |
| ✅ Validation Layer | Filters and validates AI output |
| 🪵 Logging System | Tracks errors and system flow |
| 📤 CSV Export Pipeline | Saves structured output automatically |
| 🌐 Flask Interface | Optional web UI for interaction |

---

## 🏗️ System Architecture

```mermaid
flowchart TD
    A[Input CSV / User Data] --> B[CSV Loader]
    B --> C[Prompt Builder]
    C --> D[LLM API Call]
    D --> E{Success?}
    E -- No --> F[Retry Client]
    F --> D
    E -- Yes --> G[Output Parser]
    G --> H[Validator]
    H --> I[CSV Writer]
    I --> J[Final Output Files]
```

---

## 🧠 Internal Module Flow

```mermaid
flowchart LR
    A[app.py] --> B[main.py]
    B --> C[prompt_builder.py]
    B --> D[llm_client.py]
    B --> E[csv_loader.py]
    B --> F[csv_writer.py]
    B --> G[validator.py]
    B --> H[retry_client.py]
    B --> I[output_parser.py]
    B --> J[logger.py]
    B --> K[config.py]
```

---

## 📁 Project Structure

```
Automated_Copywriter/
│
├── app.py
├── main.py
├── config.py
├── logger.py
├── validator.py
├── retry_client.py
├── llm_client.py
├── prompt_builder.py
├── csv_loader.py
├── csv_writer.py
├── output_parser.py
│
├── input.csv
├── output.csv
├── app.log
│
├── templates/
├── static/
├── uploads/
├── outputs/
│
├── requirements.txt
└── .gitignore
```

---

## 🚀 How It Works

### Step 1 — Input Data
You provide structured input (CSV or form data).

**Example:**
```csv
topic,keywords,tone
AI in marketing,"AI, automation, ads","professional"
```

### Step 2 — Prompt Builder
The system converts input into structured prompts for the AI model.

**Example:**
> Write a professional article about AI in marketing using keywords: AI, automation, ads.

### Step 3 — LLM Generation
The AI generates raw content based on the prompt.

### Step 4 — Validation & Retry
- Invalid output is rejected
- Failed requests are retried automatically

### Step 5 — Output Export
Final structured content is saved into CSV and output folders.

---

## 🔁 Retry System Flow

```
Input → API Call → Success?
              ↓ No
        Retry Client → Retry until limit reached
```

---

## 🧪 Example Input

```csv
topic,keywords,tone
Future of AI,"AI, robotics, innovation","informative"
```

## 📤 Example Output

> AI is rapidly transforming industries by enabling automation, intelligence, and efficiency across modern systems...

---

## 🛠️ Tech Stack

- Python
- Flask
- LLM API (OpenAI / Groq / etc.)
- CSV Processing
- Logging System
- Retry Architecture
- Prompt Engineering

---

## 📌 Key Idea

LLMs are powerful — but raw LLM output is unreliable.

So this system adds:
- ✔ Structure
- ✔ Validation
- ✔ Retry logic
- ✔ Clean pipeline design

---

## 📈 Future Improvements

- Multi-model support (OpenAI, Groq, Claude)
- Web dashboard UI
- Database storage
- PDF/Word export
- Async batch processing
- Cloud deployment

---

## 👩‍💻 Author

**Wania Khalid**

---

This project is designed as a structured, end-to-end content generation system suitable for real-world automation use cases.
