import json
from json.decoder import JSONDecodeError

def validate_json(filepath):
    try:
        with open(filepath, "r") as f:
            json.load(f)
        return True, "Valid JSON"
    except JSONDecodeError as e:
        with open(filepath, "r") as f:
            content = f.read()
        error_line = content.split("\n")[e.lineno - 1] if e.lineno else ""
        error_context = content[max(0, e.pos - 50): min(len(content), e.pos + 50)]
        return False, {
            "error_message": str(e),
            "line_number": e.lineno,
            "column": e.colno,
            "position": e.pos,
            "error_line": error_line.strip(),
            "context": error_context,
            "file_size": len(content),
            "first_100_chars": content[:100],
            "last_100_chars": content[-100:]
        }
