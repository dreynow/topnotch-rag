import re

def format_response(text: str) -> str:
    text = text.replace("\n\n", "\n").strip()
    if "\n- " in text or "\n* " in text:
        text = text.replace("\n- ", "\n• ")
        text = text.replace("\n* ", "\n• ")
    elif "\n1. " not in text:
        text = re.sub(r"(\n\d+\)\s+)", r"\n• ", text)
    return text
