import pytest
from src.models import Sample, Order, Inventory, ORDER_STATUSES


class TestSample:
    def test_should_create_sample_with_valid_fields(self):
        sample = Sample(sample_id="S001", name="GaAs-100", avg_production_time=120, yield_rate=0.9)
        assert sample.sample_id == "S001"
        assert sample.name == "GaAs-100"
        assert sample.avg_production_time == 120
        assert sample.yield_rate == 0.9

    def test_should_accept_yield_rate_of_one(self):
        sample = Sample(sample_id="S001", name="GaAs-100", avg_production_time=120, yield_rate=1.0)
        assert sample.yield_rate == 1.0

    def test_should_raise_when_avg_production_time_is_zero(self):
        with pytest.raises(ValueError):
            Sample(sample_id="S001", name="GaAs-100", avg_production_time=0, yield_rate=0.9)

    def test_should_raise_when_avg_production_time_is_negative(self):
        with pytest.raises(ValueError):
            Sample(sample_id="S001", name="GaAs-100", avg_production_time=-1, yield_rate=0.9)

    def test_should_raise_when_yield_rate_is_zero(self):
        with pytest.raises(ValueError):
            Sample(sample_id="S001", name="GaAs-100", avg_production_time=120, yield_rate=0.0)

    def test_should_raise_when_yield_rate_is_negative(self):
        with pytest.raises(ValueError):
            Sample(sample_id="S001", name="GaAs-100", avg_production_time=120, yield_rate=-0.1)

    def test_should_raise_when_yield_rate_exceeds_one(self):
        with pytest.raises(ValueError):
            Sample(sample_id="S001", name="GaAs-100", avg_production_time=120, yield_rate=1.1)


class TestOrder:
    def test_should_create_order_with_each_valid_status(self):
        for status in ORDER_STATUSES:
            order = Order(
                order_id="O001", sample_id="S001",
                customer_name="KAIST", quantity=10, status=status
            )
            assert order.status == status

    def test_should_raise_when_quantity_is_zero(self):
        with pytest.raises(ValueError):
            Order(order_id="O001", sample_id="S001",
                  customer_name="KAIST", quantity=0, status="RESERVED")

    def test_should_raise_when_quantity_is_negative(self):
        with pytest.raises(ValueError):
            Order(order_id="O001", sample_id="S001",
                  customer_name="KAIST", quantity=-5, status="RESERVED")

    def test_should_raise_when_status_is_invalid(self):
        with pytest.raises(ValueError):
            Order(order_id="O001", sample_id="S001",
                  customer_name="KAIST", quantity=10, status="UNKNOWN")

    def test_should_store_all_fields_correctly(self):
        order = Order(order_id="O042", sample_id="S003",
                      customer_name="Samsung Lab", quantity=50, status="CONFIRMED")
        assert order.order_id == "O042"
        assert order.sample_id == "S003"
        assert order.customer_name == "Samsung Lab"
        assert order.quantity == 50
        assert order.status == "CONFIRMED"


class TestInventory:
    def test_should_create_inventory_with_zero_stock(self):
        inventory = Inventory(sample_id="S001", stock_quantity=0)
        assert inventory.stock_quantity == 0

    def test_should_create_inventory_with_positive_stock(self):
        inventory = Inventory(sample_id="S001", stock_quantity=500)
        assert inventory.stock_quantity == 500

    def test_should_raise_when_stock_quantity_is_negative(self):
        with pytest.raises(ValueError):
            Inventory(sample_id="S001", stock_quantity=-1)

    def test_should_store_sample_id_correctly(self):
        inventory = Inventory(sample_id="S099", stock_quantity=10)
        assert inventory.sample_id == "S099"


class TestOrderStatuses:
    def test_should_define_all_valid_statuses(self):
        expected = {"RESERVED", "REJECTED", "PRODUCING", "CONFIRMED", "RELEASE"}
        assert set(ORDER_STATUSES) == expected
