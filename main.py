import os
import requests
from fastapi import FastAPI, UploadFile, File, Request
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates
from dotenv import load_dotenv
from docx import Document
from PyPDF2 import PdfReader

load_dotenv()
app = FastAPI(title="LLM Log Analyzer")

templates = Jinja2Templates(directory="templates")

HF_API_URL = "https://api-inference.huggingface.co/models/facebook/bart-large-cnn"
HEADERS = {"Authorization": f"Bearer {os.getenv('HF_TOKEN')}"}


def extract_text_from_file(file: UploadFile, content: bytes) -> str:
    """Extract text from log, txt, pdf, or docx files."""
    filename = file.filename.lower()

    if filename.endswith((".log", ".txt")):
        return content.decode("utf-8", errors="ignore")

    elif filename.endswith(".pdf"):
        reader = PdfReader(file.file)
        return "\n".join(page.extract_text() or "" for page in reader.pages)

    elif filename.endswith(".docx"):
        with open("temp.docx", "wb") as temp_file:
            temp_file.write(content)
        doc = Document("temp.docx")
        text = "\n".join(p.text for p in doc.paragraphs)
        os.remove("temp.docx")
        return text

    else:
        return "Unsupported file type. Please upload a .log, .txt, .pdf, or .docx file."


def summarize_logs(log_text: str):
    """Send logs to Hugging Face for summarization."""
    payload = {"inputs": f"Summarize these logs and explain issues:\n{log_text[:4000]}"}
    response = requests.post(HF_API_URL, headers=HEADERS, json=payload)
    if response.status_code != 200:
        return f"Error: {response.text}"
    try:
        return response.json()[0]["summary_text"]
    except Exception:
        return "Unexpected response format from model."


@app.get("/", response_class=HTMLResponse)
async def home(request: Request):
    """Render upload form."""
    return templates.TemplateResponse("index.html", {"request": request, "summary": None})


@app.post("/analyze", response_class=HTMLResponse)
async def analyze_log(request: Request, file: UploadFile = File(...)):
    """Handle file upload and display AI-generated summary."""
    content = await file.read()
    text = extract_text_from_file(file, content)
    summary = summarize_logs(text)
    return templates.TemplateResponse("index.html", {"request": request, "summary": summary})
