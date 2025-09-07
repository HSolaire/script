import json

def main(data: list) -> dict:

    res =  []
    for item in data:
        if item is not None and item != {}:
            res.append(item)
    return {
        "cards": json.dumps(data),
    }
