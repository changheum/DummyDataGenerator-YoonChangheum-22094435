import json
import os
import tempfile
import pytest
from src.dummy_data_generator import DummyDataGenerator


class TestDummyDataGeneratorOutput:
    def test_should_create_output_file(self):
        with tempfile.TemporaryDirectory() as tmpdir:
            path = os.path.join(tmpdir, "out.json")
            DummyDataGenerator.generate_and_save(path, sample_count=2, order_count=3)
            assert os.path.exists(path)

    def test_should_generate_correct_sample_count(self):
        with tempfile.TemporaryDirectory() as tmpdir:
            path = os.path.join(tmpdir, "out.json")
            DummyDataGenerator.generate_and_save(path, sample_count=5, order_count=0)
            with open(path, encoding="utf-8") as f:
                data = json.load(f)
            assert len(data["samples"]) == 5

    def test_should_generate_correct_order_count(self):
        with tempfile.TemporaryDirectory() as tmpdir:
            path = os.path.join(tmpdir, "out.json")
            DummyDataGenerator.generate_and_save(path, sample_count=3, order_count=10)
            with open(path, encoding="utf-8") as f:
                data = json.load(f)
            assert len(data["orders"]) == 10

    def test_should_generate_one_inventory_per_sample(self):
        with tempfile.TemporaryDirectory() as tmpdir:
            path = os.path.join(tmpdir, "out.json")
            DummyDataGenerator.generate_and_save(path, sample_count=4, order_count=0)
            with open(path, encoding="utf-8") as f:
                data = json.load(f)
            assert len(data["inventories"]) == 4

    def test_should_produce_valid_sample_fields_in_json(self):
        with tempfile.TemporaryDirectory() as tmpdir:
            path = os.path.join(tmpdir, "out.json")
            DummyDataGenerator.generate_and_save(path, sample_count=3, order_count=0)
            with open(path, encoding="utf-8") as f:
                data = json.load(f)
            for s in data["samples"]:
                assert "sample_id" in s and "name" in s
                assert s["avg_production_time"] > 0
                assert 0 < s["yield_rate"] <= 1.0

    def test_should_produce_valid_order_fields_in_json(self):
        with tempfile.TemporaryDirectory() as tmpdir:
            path = os.path.join(tmpdir, "out.json")
            DummyDataGenerator.generate_and_save(path, sample_count=3, order_count=5)
            with open(path, encoding="utf-8") as f:
                data = json.load(f)
            valid_statuses = {"RESERVED", "REJECTED", "PRODUCING", "CONFIRMED", "RELEASE"}
            for o in data["orders"]:
                assert "order_id" in o and "sample_id" in o
                assert o["quantity"] > 0
                assert o["status"] in valid_statuses

    def test_should_accumulate_data_on_multiple_calls(self):
        with tempfile.TemporaryDirectory() as tmpdir:
            path = os.path.join(tmpdir, "out.json")
            DummyDataGenerator.generate_and_save(path, sample_count=2, order_count=3)
            DummyDataGenerator.generate_and_save(path, sample_count=2, order_count=3)
            with open(path, encoding="utf-8") as f:
                data = json.load(f)
            assert len(data["samples"]) == 4
            assert len(data["orders"]) == 6
            assert len(data["inventories"]) == 4

    def test_should_handle_zero_samples_and_zero_orders(self):
        with tempfile.TemporaryDirectory() as tmpdir:
            path = os.path.join(tmpdir, "out.json")
            DummyDataGenerator.generate_and_save(path, sample_count=0, order_count=0)
            with open(path, encoding="utf-8") as f:
                data = json.load(f)
            assert data["samples"] == []
            assert data["orders"] == []
            assert data["inventories"] == []


class TestDummyDataGeneratorValidation:
    def test_should_raise_when_sample_count_is_negative(self):
        with tempfile.TemporaryDirectory() as tmpdir:
            path = os.path.join(tmpdir, "out.json")
            with pytest.raises(ValueError):
                DummyDataGenerator.generate_and_save(path, sample_count=-1, order_count=0)

    def test_should_raise_when_order_count_is_negative(self):
        with tempfile.TemporaryDirectory() as tmpdir:
            path = os.path.join(tmpdir, "out.json")
            with pytest.raises(ValueError):
                DummyDataGenerator.generate_and_save(path, sample_count=3, order_count=-1)

    def test_should_raise_when_orders_requested_but_no_samples(self):
        with tempfile.TemporaryDirectory() as tmpdir:
            path = os.path.join(tmpdir, "out.json")
            with pytest.raises(ValueError):
                DummyDataGenerator.generate_and_save(path, sample_count=0, order_count=5)
