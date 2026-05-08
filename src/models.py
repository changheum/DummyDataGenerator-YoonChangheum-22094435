from dataclasses import dataclass

ORDER_STATUSES = ("RESERVED", "REJECTED", "PRODUCING", "CONFIRMED", "RELEASE")


@dataclass
class Sample:
    sample_id: str
    name: str
    avg_production_time: int
    yield_rate: float

    def __post_init__(self):
        if self.avg_production_time <= 0:
            raise ValueError(
                f"avg_production_time must be > 0, got {self.avg_production_time}"
            )
        if not (0 < self.yield_rate <= 1.0):
            raise ValueError(
                f"yield_rate must be in (0, 1], got {self.yield_rate}"
            )


@dataclass
class Order:
    order_id: str
    sample_id: str
    customer_name: str
    quantity: int
    status: str

    def __post_init__(self):
        if self.quantity <= 0:
            raise ValueError(f"quantity must be > 0, got {self.quantity}")
        if self.status not in ORDER_STATUSES:
            raise ValueError(
                f"status must be one of {ORDER_STATUSES}, got {self.status!r}"
            )


@dataclass
class Inventory:
    sample_id: str
    stock_quantity: int

    def __post_init__(self):
        if self.stock_quantity < 0:
            raise ValueError(
                f"stock_quantity must be >= 0, got {self.stock_quantity}"
            )
