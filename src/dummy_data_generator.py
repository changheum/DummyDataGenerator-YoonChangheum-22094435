import dataclasses
from src.generators import SampleGenerator, OrderGenerator, InventoryGenerator
from src.file_writer import JsonFileWriter


class DummyDataGenerator:
    @staticmethod
    def generate_and_save(output_path: str, sample_count: int, order_count: int) -> None:
        samples = SampleGenerator.generate(count=sample_count)
        sample_ids = [s.sample_id for s in samples]
        orders = OrderGenerator.generate(count=order_count, sample_ids=sample_ids)
        inventories = InventoryGenerator.generate(sample_ids=sample_ids)

        data = {
            "samples": [dataclasses.asdict(s) for s in samples],
            "orders": [dataclasses.asdict(o) for o in orders],
            "inventories": [dataclasses.asdict(inv) for inv in inventories],
        }
        JsonFileWriter.append(output_path, data)
