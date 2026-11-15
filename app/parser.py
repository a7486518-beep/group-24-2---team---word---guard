from datetime import datetime


def parse_document(text: str) -> dict:
    """
    Анализ документа.
    Пока используется простая заглушка.
    """

    return {
        "document_name": "Загруженный документ",
        "text_preview": text[:500],
        "characters": len(text),
        "words": len(text.split()),
        "checked_at": datetime.now().isoformat(
            timespec="seconds"
        ),
        "status": "Документ проверен"
    }