# Schwab 1099-B PDF to TXF Converter

This tool extracts transaction data from Charles Schwab 1099-B tax documents (in PDF format) and converts them into the Tax Exchange Format (TXF). The resulting `.txf` file can be easily imported into desktop tax software like TurboTax.

## Features
- Extracts transaction data directly from Schwab 1099-B PDFs.
- Currently parses Long-Term Capital Gains where the cost basis is *not* reported to the IRS (Box E on Form 8949, mapped to TXF code `N713`).
- Generates a fully compliant ASCII Form 4 TXF file.
- Separates parsing logic from the main application, making it easy to extend for other broker formats.

## Prerequisites
- Python 3.8+

## Setup

1. Create a virtual environment:
   ```bash
   python -m venv venv
   ```

2. Activate the virtual environment:
   - On Windows (PowerShell): `.\venv\Scripts\Activate.ps1`
   - On macOS/Linux: `source venv/bin/activate`

3. Install the required dependencies:
   ```bash
   pip install -r requirements.txt
   ```

## Usage

Run the `main.py` script from your command line, providing the input PDF file and the desired output TXF file name as arguments:

```bash
python main.py "Schwab GOOG 1099B - 2025.PDF" output.txf
```

This will generate an `output.txf` file in your current directory containing all extracted transactions.

## Running Tests

To verify the core logic is working without needing an actual PDF, you can run the provided unit tests via `pytest`:

```bash
pytest test_converter.py
```
