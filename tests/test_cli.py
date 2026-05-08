import json
import os
import tempfile
import pytest
from src.cli import create_parser, run


class TestCliParser:
    def test_should_parse_output_argument(self):
        parser = create_parser()
        args = parser.parse_args(["--output", "data.json"])
        assert args.output == "data.json"

    def test_should_parse_samples_argument(self):
        parser = create_parser()
        args = parser.parse_args(["--output", "data.json", "--samples", "5"])
        assert args.samples == 5

    def test_should_parse_orders_argument(self):
        parser = create_parser()
        args = parser.parse_args(["--output", "data.json", "--orders", "15"])
        assert args.orders == 15

    def test_should_use_default_10_samples_when_not_specified(self):
        parser = create_parser()
        args = parser.parse_args(["--output", "data.json"])
        assert args.samples == 10

    def test_should_use_default_20_orders_when_not_specified(self):
        parser = create_parser()
        args = parser.parse_args(["--output", "data.json"])
        assert args.orders == 20


class TestCliRun:
    def test_should_create_output_file_when_run(self):
        with tempfile.TemporaryDirectory() as tmpdir:
            path = os.path.join(tmpdir, "out.json")
            run(["--output", path, "--samples", "3", "--orders", "5"])
            assert os.path.exists(path)

    def test_should_generate_correct_counts_when_run(self):
        with tempfile.TemporaryDirectory() as tmpdir:
            path = os.path.join(tmpdir, "out.json")
            run(["--output", path, "--samples", "4", "--orders", "6"])
            with open(path, encoding="utf-8") as f:
                data = json.load(f)
            assert len(data["samples"]) == 4
            assert len(data["orders"]) == 6

    def test_should_use_defaults_when_only_output_given(self, capsys):
        with tempfile.TemporaryDirectory() as tmpdir:
            path = os.path.join(tmpdir, "out.json")
            run(["--output", path])
            with open(path, encoding="utf-8") as f:
                data = json.load(f)
            assert len(data["samples"]) == 10
            assert len(data["orders"]) == 20

    def test_should_print_completion_message(self, capsys):
        with tempfile.TemporaryDirectory() as tmpdir:
            path = os.path.join(tmpdir, "out.json")
            run(["--output", path, "--samples", "2", "--orders", "3"])
            captured = capsys.readouterr()
            assert "2" in captured.out
            assert "3" in captured.out
