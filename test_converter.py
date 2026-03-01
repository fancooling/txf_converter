import pytest
from txf_converter_core import Schwab1099BParser, TXFWriter, Transaction
import os

def test_parse_text_correct_extraction():
    # Simulate a portion of PyMuPDF output
    mock_pdf_text = """
Some random header
Box 1a: Description of
property
Date acquired
02079K107
55.42 SHARES OF GOOG
12/25/2023
10,722.08
7,909.54
X
02/06/2025
GROSS
other text
02079K107
29.532 SHARES OF GOOG
01/25/2024
5,713.54
4,440.14
X
02/06/2025
GROSS
"""
    parser = Schwab1099BParser("dummy.pdf")
    transactions = parser._parse_text(mock_pdf_text)
    
    assert len(transactions) == 2
    
    tx1 = transactions[0]
    assert tx1.description == "55.42 SHARES OF GOOG"
    assert tx1.date_acquired == "12/25/2023"
    assert tx1.date_sold == "02/06/2025"
    assert tx1.proceeds == "10,722.08"
    assert tx1.cost_basis == "7,909.54"
    assert tx1.txf_code == "N713"

    tx2 = transactions[1]
    assert tx2.description == "29.532 SHARES OF GOOG"
    assert tx2.date_acquired == "01/25/2024"

def test_txf_writer(tmp_path):
    transactions = [
        Transaction("10 GOOG", "01/01/2021", "12/31/2022", "1,500.50", "1,000.00", "N713")
    ]
    
    output_file = tmp_path / "test.txf"
    writer = TXFWriter(transactions)
    writer.write(str(output_file))
    
    with open(output_file, 'r', encoding='utf-8') as f:
        content = f.read()
        
    expected_content = """V041
A1099-B PDF Converter
D01/01/2025
^
TD
N713
C1
L1
P10 GOOG
D01/01/2021
D12/31/2022
$1500.50
$1000.00
^
"""
    assert content == expected_content
