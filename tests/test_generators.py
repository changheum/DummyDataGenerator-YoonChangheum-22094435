import pytest
from src.generators import SampleGenerator, OrderGenerator, InventoryGenerator
from src.models import Sample, Order, Inventory, ORDER_STATUSES


class TestSampleGenerator:
    def test_should_generate_requested_count(self):
        samples = SampleGenerator.generate(count=5)
        assert len(samples) == 5

    def test_should_return_empty_list_when_count_is_zero(self):
        samples = SampleGenerator.generate(count=0)
        assert samples == []

    def test_should_return_list_of_sample_instances(self):
        samples = SampleGenerator.generate(count=3)
        for sample in samples:
            assert isinstance(sample, Sample)

    def test_should_generate_samples_with_valid_fields(self):
        samples = SampleGenerator.generate(count=20)
        for sample in samples:
            assert sample.sample_id
            assert sample.name
            assert sample.avg_production_time > 0
            assert 0 < sample.yield_rate <= 1.0

    def test_should_generate_unique_sample_ids(self):
        samples = SampleGenerator.generate(count=10)
        ids = [s.sample_id for s in samples]
        assert len(ids) == len(set(ids))

    def test_should_generate_single_sample(self):
        samples = SampleGenerator.generate(count=1)
        assert len(samples) == 1
        assert isinstance(samples[0], Sample)

    def test_should_raise_when_count_is_negative(self):
        with pytest.raises(ValueError):
            SampleGenerator.generate(count=-1)


class TestOrderGenerator:
    def setup_method(self):
        self.sample_ids = ["S001", "S002", "S003"]

    def test_should_generate_requested_count(self):
        orders = OrderGenerator.generate(count=5, sample_ids=self.sample_ids)
        assert len(orders) == 5

    def test_should_return_empty_list_when_count_is_zero(self):
        orders = OrderGenerator.generate(count=0, sample_ids=self.sample_ids)
        assert orders == []

    def test_should_return_list_of_order_instances(self):
        orders = OrderGenerator.generate(count=3, sample_ids=self.sample_ids)
        for order in orders:
            assert isinstance(order, Order)

    def test_should_generate_orders_with_valid_fields(self):
        orders = OrderGenerator.generate(count=20, sample_ids=self.sample_ids)
        for order in orders:
            assert order.order_id
            assert order.sample_id in self.sample_ids
            assert order.customer_name
            assert order.quantity > 0
            assert order.status in ORDER_STATUSES

    def test_should_generate_unique_order_ids(self):
        orders = OrderGenerator.generate(count=10, sample_ids=self.sample_ids)
        ids = [o.order_id for o in orders]
        assert len(ids) == len(set(ids))

    def test_should_only_reference_provided_sample_ids(self):
        orders = OrderGenerator.generate(count=50, sample_ids=self.sample_ids)
        for order in orders:
            assert order.sample_id in self.sample_ids

    def test_should_raise_when_sample_ids_is_empty(self):
        with pytest.raises(ValueError):
            OrderGenerator.generate(count=5, sample_ids=[])

    def test_should_raise_when_count_is_negative(self):
        with pytest.raises(ValueError):
            OrderGenerator.generate(count=-1, sample_ids=self.sample_ids)

    def test_should_generate_single_order(self):
        orders = OrderGenerator.generate(count=1, sample_ids=self.sample_ids)
        assert len(orders) == 1
        assert isinstance(orders[0], Order)


class TestInventoryGenerator:
    def setup_method(self):
        self.sample_ids = ["S001", "S002", "S003"]

    def test_should_generate_one_inventory_per_sample_id(self):
        inventories = InventoryGenerator.generate(sample_ids=self.sample_ids)
        assert len(inventories) == len(self.sample_ids)

    def test_should_return_list_of_inventory_instances(self):
        inventories = InventoryGenerator.generate(sample_ids=self.sample_ids)
        for inv in inventories:
            assert isinstance(inv, Inventory)

    def test_should_cover_all_provided_sample_ids(self):
        inventories = InventoryGenerator.generate(sample_ids=self.sample_ids)
        generated_ids = {inv.sample_id for inv in inventories}
        assert generated_ids == set(self.sample_ids)

    def test_should_generate_non_negative_stock(self):
        inventories = InventoryGenerator.generate(sample_ids=self.sample_ids)
        for inv in inventories:
            assert inv.stock_quantity >= 0

    def test_should_return_empty_list_when_sample_ids_is_empty(self):
        inventories = InventoryGenerator.generate(sample_ids=[])
        assert inventories == []

    def test_should_generate_for_single_sample_id(self):
        inventories = InventoryGenerator.generate(sample_ids=["S001"])
        assert len(inventories) == 1
        assert inventories[0].sample_id == "S001"
