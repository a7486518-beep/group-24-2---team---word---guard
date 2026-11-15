import json
from pathlib import Path


DATA_FILE = Path("documents.json")
_documents = []


def save_document(document: dict) -> dict:
    """
    Сохраняет результат проверки документа.
    """

    document["id"] = len(_documents) + 1
    _documents.append(document)

    DATA_FILE.write_text(
        json.dumps(
            _documents,
            ensure_ascii=False,
            indent=4
        ),
        encoding="utf-8"
    )

    return document


def get_documents() -> list[dict]:
    """
    Возвращает все сохранённые документы.
    """

    return _documents