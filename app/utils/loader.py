import json

def load_faq_data(file_path: str = "clinic_info.json"):
    with open(file_path, "r") as f:
        return json.load(f)
