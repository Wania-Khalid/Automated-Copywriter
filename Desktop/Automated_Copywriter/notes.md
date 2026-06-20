# AI Marketing Copy Generator

## 📌 Project Overview
This project is a Python-based AI system that generates marketing copy using an LLM (Groq API). It takes structured inputs like product name, platform, and tone, and produces platform-specific marketing content.

---

## ⚙️ Features

### 1. Single Input Mode
- User manually enters:
  - Product name
  - Platform (Instagram, LinkedIn, Email)
  - Tone
- Generates one marketing copy using LLM.

---

### 2. CSV Batch Mode
- Reads multiple products from a CSV file.
- Processes each row automatically.
- Generates marketing copy for all entries.

---

### 3. Prompt Engineering
- Uses a dynamic prompt builder.
- Adds platform-specific rules:
  - Instagram → short, hashtag-friendly
  - LinkedIn → professional tone
  - Email → structured and persuasive

---

### 4. Validation Layer
- Ensures clean input before sending to LLM.
- Rejects invalid:
  - empty product names
  - unsupported platforms
  - missing tone

---

### 5. LLM Integration
- Uses Groq API for text generation.
- Supports:
  - temperature (creativity control)
  - top_p (sampling diversity)

---

### 6. Output Handling
- Stores results in structured CSV format.
- Includes:
  - product_name
  - platform
  - tone
  - generated_copy

---

## 🧠 Architecture

CSV/Input → Validation → Prompt Builder → LLM Client → Output Generator → CSV File

---

## 📁 Project Structure

- main.py → core controller
- llm_client.py → AI API calls
- prompt_builder.py → prompt logic
- csv_loader.py → input CSV reader
- csv_writer.py → output CSV writer
- validator.py → input validation
- config.py → model settings

---

## 🚀 Future Improvements

- Async processing for multiple API calls
- Retry logic for API failures
- Rate limiting (semaphores)
- Structured outputs using Pydantic
- CLI using argparse

---

## 🎯 Goal of Project
To demonstrate:
- prompt engineering
- LLM integration
- modular Python design
- batch processing using CSV