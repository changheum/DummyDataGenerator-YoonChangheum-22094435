import json
import os
import tempfile
import pytest
from src.file_writer import JsonFileWriter


class TestJsonFileWriterNewFile:
    def test_should_create_file_when_not_exists(self):
        with tempfile.TemporaryDirectory() as tmpdir:
            file_path = os.path.join(tmpdir, "data.json")
            JsonFileWriter.append(file_path, {"samples": [{"sample_id": "S001"}]})
            assert os.path.exists(file_path)

    def test_should_write_data_correctly_to_new_file(self):
        with tempfile.TemporaryDirectory() as tmpdir:
            file_path = os.path.join(tmpdir, "data.json")
            data = {"samples": [{"sample_id": "S001", "name": "GaAs-100"}]}
            JsonFileWriter.append(file_path, data)
            with open(file_path, encoding="utf-8") as f:
                result = json.load(f)
            assert result["samples"] == data["samples"]

    def test_should_support_multiple_keys_in_single_append(self):
        with tempfile.TemporaryDirectory() as tmpdir:
            file_path = os.path.join(tmpdir, "data.json")
            data = {
                "samples": [{"sample_id": "S001"}],
                "orders": [{"order_id": "O001"}],
                "inventories": [{"sample_id": "S001", "stock_quantity": 100}],
            }
            JsonFileWriter.append(file_path, data)
            with open(file_path, encoding="utf-8") as f:
                result = json.load(f)
            assert len(result["samples"]) == 1
            assert len(result["orders"]) == 1
            assert len(result["inventories"]) == 1

    def test_should_handle_empty_list_for_a_key(self):
        with tempfile.TemporaryDirectory() as tmpdir:
            file_path = os.path.join(tmpdir, "data.json")
            JsonFileWriter.append(file_path, {"samples": []})
            with open(file_path, encoding="utf-8") as f:
                result = json.load(f)
            assert result["samples"] == []


class TestJsonFileWriterAppend:
    def test_should_accumulate_items_on_repeated_append(self):
        with tempfile.TemporaryDirectory() as tmpdir:
            file_path = os.path.join(tmpdir, "data.json")
            JsonFileWriter.append(file_path, {"samples": [{"sample_id": "S001"}]})
            JsonFileWriter.append(file_path, {"samples": [{"sample_id": "S002"}]})
            with open(file_path, encoding="utf-8") as f:
                result = json.load(f)
            assert len(result["samples"]) == 2
            ids = [s["sample_id"] for s in result["samples"]]
            assert "S001" in ids and "S002" in ids

    def test_should_preserve_existing_keys_when_new_key_appended(self):
        with tempfile.TemporaryDirectory() as tmpdir:
            file_path = os.path.join(tmpdir, "data.json")
            JsonFileWriter.append(file_path, {"samples": [{"sample_id": "S001"}]})
            JsonFileWriter.append(file_path, {"orders": [{"order_id": "O001"}]})
            with open(file_path, encoding="utf-8") as f:
                result = json.load(f)
            assert "samples" in result
            assert "orders" in result
            assert len(result["samples"]) == 1

    def test_should_not_change_existing_data_when_empty_list_appended(self):
        with tempfile.TemporaryDirectory() as tmpdir:
            file_path = os.path.join(tmpdir, "data.json")
            JsonFileWriter.append(file_path, {"samples": [{"sample_id": "S001"}]})
            JsonFileWriter.append(file_path, {"samples": []})
            with open(file_path, encoding="utf-8") as f:
                result = json.load(f)
            assert len(result["samples"]) == 1

    def test_should_accumulate_all_keys_across_multiple_appends(self):
        with tempfile.TemporaryDirectory() as tmpdir:
            file_path = os.path.join(tmpdir, "data.json")
            for i in range(3):
                JsonFileWriter.append(file_path, {
                    "samples": [{"sample_id": f"S00{i}"}],
                    "orders": [{"order_id": f"O00{i}"}],
                })
            with open(file_path, encoding="utf-8") as f:
                result = json.load(f)
            assert len(result["samples"]) == 3
            assert len(result["orders"]) == 3


class TestJsonFileWriterErrorHandling:
    def test_should_raise_when_directory_does_not_exist(self):
        with pytest.raises(OSError):
            JsonFileWriter.append("/nonexistent/path/data.json", {"samples": []})
