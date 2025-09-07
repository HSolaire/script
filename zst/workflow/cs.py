import json

def main(data: str) -> dict:
    try:
        return {
            "card": json.loads(data)
        }
    except Exception as e:
        return {
            "card": []
        }
