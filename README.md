# pdf-to-excel

Extract data from PDF files and populate an Excel workbook automatically.

## Setup

```bash
pip install -r requirements.txt
```

## Usage

```bash
python -m pdf_extractor --input "C:\path\to\pdfs" --output "output.xlsx"
```

- `--input`  Folder containing PDF files (default: current directory)
- `--output` Target Excel file to write results into (default: `output.xlsx`)

## How it works

1. Scans the input folder for all `.pdf` files
2. Extracts text from each page using `pdfplumber`
3. Parses key fields (date, invoice number, amounts) using regex patterns
4. Writes one row per PDF into the Excel workbook

## Running tests

```bash
python -m pytest tests/
```
