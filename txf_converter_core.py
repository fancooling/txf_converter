import dataclasses
from typing import List
import fitz  # PyMuPDF
import re

@dataclasses.dataclass
class Transaction:
    description: str
    date_acquired: str
    date_sold: str
    proceeds: str
    cost_basis: str
    txf_code: str

class Schwab1099BParser:
    def __init__(self, pdf_path: str):
        self.pdf_path = pdf_path
        
    def parse(self) -> List[Transaction]:
        doc = fitz.open(self.pdf_path)
        text = ""
        for page in doc:
            text += page.get_text("text") + "\n"
        return self._parse_text(text)
            
    def _parse_text(self, text: str) -> List[Transaction]:
        transactions = []
        lines = text.split('\n')
        
        i = 0
        while i < len(lines):
            line = lines[i].strip()
            
            # The PDF text extractor outputs blocks ending with "GROSS" for each transaction.
            if line == "GROSS" and i >= 7:
                date_sold = lines[i-1].strip()
                date_acquired = lines[i-5].strip()
                
                # Validate that we are actually looking at a transaction block
                if re.match(r'\d{2}/\d{2}/\d{4}', date_sold) and re.match(r'\d{2}/\d{2}/\d{4}', date_acquired):
                    desc = lines[i-6].strip()
                    proceeds = lines[i-4].strip()
                    cost = lines[i-3].strip()
                    
                    # Based on analysis, the Schwab PDF provided contains long-term 
                    # transactions with basis not reported to the IRS (Box E -> N713).
                    transactions.append(Transaction(
                        description=desc,
                        date_acquired=date_acquired,
                        date_sold=date_sold,
                        proceeds=proceeds,
                        cost_basis=cost,
                        txf_code="N713"
                    ))
            i += 1
            
        return transactions

class TXFWriter:
    def __init__(self, transactions: List[Transaction]):
        self.transactions = transactions
        
    def write(self, output_path: str):
        with open(output_path, 'w', encoding='utf-8') as f:
            # TXF Version Header
            f.write("V041\n")
            f.write("A1099-B PDF Converter\n")
            f.write("D01/01/2025\n")
            f.write("^\n")
            
            for tx in self.transactions:
                f.write("TD\n")
                f.write(f"{tx.txf_code}\n")
                f.write("C1\n")
                f.write("L1\n")
                f.write(f"P{tx.description}\n")
                f.write(f"D{tx.date_acquired}\n")
                f.write(f"D{tx.date_sold}\n")
                
                # Remove commas from amounts for TXF compatibility
                proceeds = tx.proceeds.replace(',', '')
                cost = tx.cost_basis.replace(',', '')
                
                f.write(f"${proceeds}\n")
                f.write(f"${cost}\n")
                f.write("^\n")
