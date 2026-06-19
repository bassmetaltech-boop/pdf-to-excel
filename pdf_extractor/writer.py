from pathlib import Path
import openpyxl
from openpyxl.styles import Font, PatternFill, Alignment

HEADERS = ["Filename", "Invoice Number", "Date", "Total Amount", "GST Number"]
FIELD_KEYS = ["filename", "invoice_number", "date", "total_amount", "gst_number"]

HEADER_FILL = PatternFill("solid", fgColor="4F81BD")
HEADER_FONT = Font(color="FFFFFF", bold=True)


def write_to_excel(rows: list[dict], output_path: Path) -> None:
    """Write extracted rows to an Excel file, creating or overwriting it."""
    wb = openpyxl.Workbook()
    ws = wb.active
    ws.title = "Extracted Data"

    for col, header in enumerate(HEADERS, start=1):
        cell = ws.cell(row=1, column=col, value=header)
        cell.font = HEADER_FONT
        cell.fill = HEADER_FILL
        cell.alignment = Alignment(horizontal="center")

    for row_idx, row in enumerate(rows, start=2):
        for col_idx, key in enumerate(FIELD_KEYS, start=1):
            ws.cell(row=row_idx, column=col_idx, value=row.get(key))

    for col in ws.columns:
        max_len = max((len(str(c.value or "")) for c in col), default=10)
        ws.column_dimensions[col[0].column_letter].width = min(max_len + 4, 50)

    wb.save(output_path)
