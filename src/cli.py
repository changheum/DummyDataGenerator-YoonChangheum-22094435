import argparse
from src.dummy_data_generator import DummyDataGenerator


def create_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="Generate dummy test data for the S-Semi order system"
    )
    parser.add_argument("--output", required=True, help="Output JSON file path")
    parser.add_argument("--samples", type=int, default=10, help="Number of samples (default: 10)")
    parser.add_argument("--orders", type=int, default=20, help="Number of orders (default: 20)")
    return parser


def run(args=None) -> None:
    parsed = create_parser().parse_args(args)
    DummyDataGenerator.generate_and_save(
        output_path=parsed.output,
        sample_count=parsed.samples,
        order_count=parsed.orders,
    )
    print(f"Done: {parsed.samples} samples, {parsed.orders} orders -> {parsed.output}")
