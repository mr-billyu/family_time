#!/usr/bin/env python3
"""
build_page.py

Builds a standalone HTML page from:

  - an HTML template containing placeholders
  - a Markdown file containing one or more items
  - an image to embed in the page
  - a title

Item file format:

  Each item is written using Markdown.

  A line containing only:

      &&

  marks the end of an item.

Example:

    This is the first paragraph.

    This is the second paragraph.

    **This text is bold.**

    &&

    ## A New Item

    This is another item.

Run with -h for a complete list of options.
"""

import argparse
import base64
import json
import sys
from pathlib import Path

import markdown


def read_items(items_path: Path) -> list[str]:
    """
    Read Markdown items from the input file.

    A line containing only && ends the current item.

    Each completed item is converted from Markdown to HTML.
    """

    items = []
    current_item = []

    with items_path.open("r", encoding="utf-8") as f:

        for line in f:

            # A line containing only && marks the end of an item.
            if line.strip() == "&&":

                if current_item:

                    # Join the lines into one Markdown item.
                    item_markdown = "".join(current_item)

                    # Convert Markdown to HTML.
                    item_html = markdown.markdown(item_markdown)

                    items.append(item_html)

                    current_item = []

            else:
                current_item.append(line)

    # Add the final item if the file does not end with &&.
    if current_item:

        item_markdown = "".join(current_item)

        if item_markdown.strip():

            item_html = markdown.markdown(item_markdown)

            items.append(item_html)

    return items


def build(template_path: Path,
          items_path: Path,
          image_path: Path,
          title: str,
          interval: str,
          output_path: Path) -> None:

    # Make sure all required input files exist.
    if not template_path.exists():
        sys.exit(f"Template not found: {template_path}")

    if not items_path.exists():
        sys.exit(f"Items file not found: {items_path}")

    if not image_path.exists():
        sys.exit(f"Image not found: {image_path}")

    # Read and convert the Markdown items.
    items = read_items(items_path)

    if not items:
        sys.exit(
            f"No items found in {items_path} -- aborting, "
            f"won't overwrite {output_path} with an empty list."
        )

    # Convert the list into JavaScript/JSON format.
    items_json = json.dumps(items, ensure_ascii=False)

    # Read and base64-encode the image.
    image_b64 = base64.b64encode(
        image_path.read_bytes()
    ).decode("ascii")

    # Determine the image MIME type.
    suffix = image_path.suffix.lower()

    if suffix == ".png":
        image_type = "image/png"
    elif suffix in (".jpg", ".jpeg"):
        image_type = "image/jpeg"
    else:
        sys.exit(
            f"Unsupported image type: {image_path.suffix}\n"
            "Supported types are PNG, JPG, and JPEG."
        )

    # Read the template and replace its placeholders.
    template = template_path.read_text(encoding="utf-8")

    html = template.replace("__TITLE__", title)
    html = html.replace("__ITEMS_JSON__", items_json)
    html = html.replace("__IMAGE_BASE64__", image_b64)
    html = html.replace("__IMAGE_TYPE__", image_type)
    html = html.replace("__INTERVAL__", interval)

    # Write the finished HTML page.
    output_path.write_text(html, encoding="utf-8")

    print(
        f"Built {output_path} "
        f"({len(items)} items, "
        f"{output_path.stat().st_size:,} bytes)"
    )


def main() -> None:

    script_dir = Path(__file__).resolve().parent

    parser = argparse.ArgumentParser(
        description=__doc__
    )

    parser.add_argument(
        "--template",
        type=Path,
        default=script_dir / "page_template.html",
        help="HTML template containing placeholders"
    )

    parser.add_argument(
        "--items",
        type=Path,
        default=script_dir / "content.md",
        help="Markdown file containing items"
    )

    parser.add_argument(
        "--image",
        type=Path,
        default=script_dir / "image.png",
        help="Image to embed"
    )

    parser.add_argument(
        "--title",
        default="My Page",
        help="Title to display on the page"
    )

    parser.add_argument(
        "--interval",
        default="0",
        help=(
            "Selection interval: 0 for immediate selection, "
            "or a number followed by s, m, h, or d "
            "(examples: 10s, 5m, 2h, 1d)"
        )
    )

    parser.add_argument(
        "--output",
        type=Path,
        default=script_dir / "page.html",
        help="Output HTML file"
    )

    args = parser.parse_args()

    build(
        args.template,
        args.items,
        args.image,
        args.title,
        args.interval,
        args.output
    )


if __name__ == "__main__":
    main()
