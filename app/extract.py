def extract_text(data: bytes) -> str:
    """
    Временное извлечение текста из загруженного файла.
    Позже можно заменить на обработку DOCX/PDF.
    """

    text = data.decode("utf-8", errors="ignore")

    return text[:5000]