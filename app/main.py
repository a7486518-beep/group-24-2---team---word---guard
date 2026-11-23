from fastapi import FastAPI, File, UploadFile
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles

from app.extract import extract_text
from app.parser import parse_document
from app.storage import get_documents, save_document
from app.llm import analyze_with_ollama


app = FastAPI(
    title="Word Guard",
    description="Система проверки и защиты текстовых документов"
)


@app.get("/", response_class=HTMLResponse)
def index():
    with open(
        "app/templates/index.html",
        "r",
        encoding="utf-8"
    ) as file:
        return file.read()


@app.get("/api/documents")
def documents():
    return get_documents()


@app.post("/api/documents")
async def upload_document(
    file: UploadFile = File(...)
):
    data = await file.read()

    text = extract_text(data)
    document = parse_document(text)

    document["file_name"] = file.filename
    document["ai_summary"] = analyze_with_ollama(text)

    return save_document(document)