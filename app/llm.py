import json
import urllib.request
import urllib.error


OLLAMA_URL = "http://localhost:11434/api/generate"
MODEL_NAME = "llama3.2"

def analyze_with_ollama(text: str) -> str:
    prompt = f"""
Ты помощник сервиса Word Guard.

Проанализируй документ:
1. Сделай краткое резюме в 2 предложениях.
2. Определи уровень конфиденциальности: низкий, средний или высокий.
3. Объясни причину оценки.

Текст документа:
{text[:2000]}
"""

    data = json.dumps({
        "model": MODEL_NAME,
        "prompt": prompt,
        "stream": False
    }).encode("utf-8")

    request = urllib.request.Request(
        OLLAMA_URL,
        data=data,
        headers={"Content-Type": "application/json"},
        method="POST"
    )

    try:
        with urllib.request.urlopen(request, timeout=120) as response:
            result = json.loads(
                response.read().decode("utf-8")
            )

        return result.get(
            "response",
            "Модель не вернула ответ."
        )

    except (urllib.error.URLError, TimeoutError, OSError):
        return (
            "Ollama недоступна. "
            "Проверьте, что Ollama запущена."
        )