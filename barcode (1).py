"""
Barcode Generator Tool
Generates Code128 barcodes and saves them as PNG images.
Usage: python barcode.py
"""

import barcode
from barcode.writer import ImageWriter
import os


def generate_barcode(data: str, filename: str = "barcode", output_dir: str = "output") -> str:
    """
    Generate a barcode image from the given data.

    Args:
        data: The string to encode in the barcode
        filename: Output filename (without extension)
        output_dir: Directory to save the barcode image

    Returns:
        Path to the saved barcode image
    """
    os.makedirs(output_dir, exist_ok=True)

    code128 = barcode.get_barcode_class("code128")
    barcode_instance = code128(data, writer=ImageWriter())

    output_path = os.path.join(output_dir, filename)
    saved_path = barcode_instance.save(output_path)

    print(f"✅ Barcode saved to: {saved_path}")
    return saved_path


def generate_bulk_barcodes(items: list[dict]) -> list[str]:
    """
    Generate multiple barcodes from a list of items.

    Args:
        items: List of dicts with 'data' and 'filename' keys

    Returns:
        List of saved file paths
    """
    paths = []
    for item in items:
        path = generate_barcode(item["data"], item["filename"])
        paths.append(path)
    return paths


if __name__ == "__main__":
    # Single barcode example
    generate_barcode("PRODUCT-001-2024", "product_001")

    # Bulk generation example
    products = [
        {"data": "SKU-100", "filename": "sku_100"},
        {"data": "SKU-200", "filename": "sku_200"},
        {"data": "SKU-300", "filename": "sku_300"},
    ]
    generate_bulk_barcodes(products)
    print("🎉 All barcodes generated successfully!")
