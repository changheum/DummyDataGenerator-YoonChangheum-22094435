import json
import os


class JsonFileWriter:
    @staticmethod
    def append(file_path: str, data: dict[str, list]) -> None:
        existing = JsonFileWriter._load(file_path)
        for key, items in data.items():
            existing.setdefault(key, []).extend(items)
        JsonFileWriter._save(file_path, existing)

    @staticmethod
    def _load(file_path: str) -> dict:
        if not os.path.exists(file_path):
            return {}
        with open(file_path, "r", encoding="utf-8") as f:
            return json.load(f)

    @staticmethod
    def _save(file_path: str, data: dict) -> None:
        with open(file_path, "w", encoding="utf-8") as f:
            json.dump(data, f, ensure_ascii=False, indent=2)
