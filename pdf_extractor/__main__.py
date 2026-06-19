import argparse
from pathlib import Path
from .extractor import process_folder
from .writer import write_to_excel

__version__ = "0.1.0"


def main():
    parser = argparse.ArgumentParser(description="Extract PDF data into Excel")
    parser.add_argument("--input",   type=Path, default=Path("."), help="Folder with PDF files")
    parser.add_argument("--output",  type=Path, default=Path("output.xlsx"), help="Output Excel file")
    parser.add_argument("--version", action="version", version=f"%(prog)s {__version__}")
    args = parser.parse_args()

    if not args.input.is_dir():
        parser.error(f"Input folder not found: {args.input}")

    print(f"Scanning {args.input} for PDFs...")
    rows = process_folder(args.input)

    if not rows:
        print("No PDF files found.")
        return

    write_to_excel(rows, args.output)
    print(f"Done — {len(rows)} file(s) written to {args.output}")


if __name__ == "__main__":
    main()
