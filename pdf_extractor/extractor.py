import re
from pathlib import Path
from typing import Optional
import pdfplumber


def extract_text(pdf_path: Path) -> str:
    """Return concatenated text from all pages of a PDF."""
    with pdfplumber.open(pdf_path) as pdf:
        return "\n".join(page.extract_text() or "" for page in pdf.pages)


def parse_fields(text: str) -> dict:
    """Parse common invoice fields from extracted PDF text."""
    def find(pattern: str) -> Optional[str]:
        m = re.search(pattern, text, re.IGNORECASE)
        return m.group(1).strip() if m else None

    return {
        "invoice_number": find(r"invoice\s*(?:no\.?|number|#)\s*[:\-]?\s*([A-Z0-9/\-]+)"),
        "date":           find(r"(?:invoice\s+)?date\s*[:\-]?\s*(\d{1,2}[\/\-\.]\d{1,2}[\/\-\.]\d{2,4})"),
        "total_amount":   find(r"(?:grand\s+)?total\s*[:\-]?\s*(?:rs\.?|inr|₹)?\s*([\d,]+(?:\.\d{2})?)"),
        "gst_number":     find(r"GST(?:IN)?\s*(?:No\.?)?\s*[:\-]?\s*([0-9]{2}[A-Z]{5}[0-9]{4}[A-Z]{1}[1-9A-Z]{1}Z[0-9A-Z]{1})"),
    }


def process_folder(folder: Path) -> list[dict]:
    """Extract fields from every PDF in a folder. Returns list of row dicts."""
    rows = []
    for pdf_path in sorted(folder.glob("*.pdf")):
        text = extract_text(pdf_path)
        fields = parse_fields(text)
        fields["filename"] = pdf_path.name
        rows.append(fields)
    return rows
