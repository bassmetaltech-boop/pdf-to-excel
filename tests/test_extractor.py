from pdf_extractor.extractor import parse_fields


def test_parse_invoice_number():
    text = "Invoice No: INV-2024/001\nDate: 18/06/2026\nGrand Total: Rs. 5,900.00"
    fields = parse_fields(text)
    assert fields["invoice_number"] == "INV-2024/001"


def test_parse_date():
    text = "Invoice Date: 18/06/2026\nTotal: 1,000.00"
    fields = parse_fields(text)
    assert fields["date"] == "18/06/2026"


def test_parse_total_amount():
    text = "Grand Total: Rs. 5,900.00"
    fields = parse_fields(text)
    assert fields["total_amount"] == "5,900.00"


def test_parse_gst_number():
    text = "GSTIN: 27AABCU9603R1ZX"
    fields = parse_fields(text)
    assert fields["gst_number"] == "27AABCU9603R1ZX"


def test_missing_fields_return_none():
    fields = parse_fields("No structured data here.")
    assert fields["invoice_number"] is None
    assert fields["date"] is None
    assert fields["total_amount"] is None
    assert fields["gst_number"] is None
