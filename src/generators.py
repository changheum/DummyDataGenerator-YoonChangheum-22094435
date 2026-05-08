import random
import uuid
from src.models import Sample, Order, Inventory, ORDER_STATUSES

_SAMPLE_NAME_PREFIXES = ["GaAs", "InP", "SiGe", "GaN", "AlGaAs", "InGaAs", "SiC", "Ge"]
_SAMPLE_NAME_SUFFIXES = ["100", "200", "300", "NPN", "PNP", "MESA", "HEMT", "LED"]
_CUSTOMER_NAMES = [
    "KAIST", "SNU Lab", "Samsung SDI", "SK Hynix R&D", "POSTECH",
    "LG Chem", "Hanyang Univ", "ETRI", "KIST", "Yonsei Lab",
]


class SampleGenerator:
    @staticmethod
    def generate(count: int) -> list[Sample]:
        if count < 0:
            raise ValueError(f"count must be >= 0, got {count}")
        return [SampleGenerator._make_sample(index) for index in range(count)]

    @staticmethod
    def _make_sample(index: int) -> Sample:
        prefix = random.choice(_SAMPLE_NAME_PREFIXES)
        suffix = random.choice(_SAMPLE_NAME_SUFFIXES)
        return Sample(
            sample_id=f"S{str(uuid.uuid4())[:8].upper()}",
            name=f"{prefix}-{suffix}",
            avg_production_time=random.randint(30, 480),
            yield_rate=round(random.uniform(0.5, 1.0), 2),
        )


class OrderGenerator:
    @staticmethod
    def generate(count: int, sample_ids: list[str]) -> list[Order]:
        if count < 0:
            raise ValueError(f"count must be >= 0, got {count}")
        if count > 0 and not sample_ids:
            raise ValueError("sample_ids must not be empty when count > 0")
        return [OrderGenerator._make_order(sample_ids) for _ in range(count)]

    @staticmethod
    def _make_order(sample_ids: list[str]) -> Order:
        return Order(
            order_id=f"O{str(uuid.uuid4())[:8].upper()}",
            sample_id=random.choice(sample_ids),
            customer_name=random.choice(_CUSTOMER_NAMES),
            quantity=random.randint(1, 500),
            status=random.choice(ORDER_STATUSES),
        )


class InventoryGenerator:
    @staticmethod
    def generate(sample_ids: list[str]) -> list[Inventory]:
        return [
            Inventory(sample_id=sid, stock_quantity=random.randint(0, 1000))
            for sid in sample_ids
        ]
