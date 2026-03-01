import argparse
import sys
from txf_converter_core import Schwab1099BParser, TXFWriter

def main():
    parser = argparse.ArgumentParser(description="Convert Schwab 1099-B PDF to TXF format.")
    parser.add_argument("input_pdf", help="Path to the input Schwab 1099-B PDF file")
    parser.add_argument("output_txf", help="Path to the output TXF file")
    
    args = parser.parse_args()
    
    print(f"Reading {args.input_pdf}...")
    try:
        schwab_parser = Schwab1099BParser(args.input_pdf)
        transactions = schwab_parser.parse()
    except Exception as e:
        print(f"Error parsing PDF: {e}")
        sys.exit(1)
        
    if not transactions:
        print("No transactions found in the PDF. Please ensure this is a valid Schwab 1099-B.")
        sys.exit(1)
        
    print(f"Successfully extracted {len(transactions)} transactions.")
    
    print(f"Writing to {args.output_txf}...")
    try:
        writer = TXFWriter(transactions)
        writer.write(args.output_txf)
        print("Conversion complete. You can import this TXF file into TurboTax.")
    except Exception as e:
        print(f"Error writing TXF file: {e}")
        sys.exit(1)

if __name__ == "__main__":
    main()
