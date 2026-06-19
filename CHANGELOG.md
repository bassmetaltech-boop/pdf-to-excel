# Changelog

## [0.1.0] - 2026-06-19

### Added
- Initial release: scan a folder of PDFs and write extracted fields to Excel
- Parses invoice number, date, total amount, and GST number via regex
- Styled Excel output with auto-sized columns and header formatting
- `--version` flag (`python -m pdf_extractor --version`)
- Unit tests for `parse_fields`
