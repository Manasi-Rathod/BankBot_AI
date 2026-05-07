from pathlib import Path

import numpy as np
from docx import Document

from src.doc_loader import load_docx
from src.embedder import create_embeddings


DOC_PATH = Path("data/Banking_Knowledge_Base.docx")
EMBEDDINGS_PATH = Path("data/kb_docx_embeddings.npy")

STARTER_KNOWLEDGE_BASE = [
    "KYC stands for Know Your Customer. It is a process banks use to verify a customer's identity and address before opening or maintaining an account.",
    "Common documents required for opening a bank account include proof of identity, proof of address, PAN card, passport-size photographs, and a completed application form.",
    "NEFT stands for National Electronic Funds Transfer. It is an electronic payment system used to transfer money from one bank account to another in batches.",
    "RTGS stands for Real Time Gross Settlement. It is used for high-value fund transfers that are processed individually and in real time.",
    "IMPS stands for Immediate Payment Service. It allows instant money transfer between bank accounts at any time, including weekends and holidays.",
    "A fixed deposit is a banking product where a customer deposits money for a fixed period at a predetermined interest rate.",
    "A savings account is a deposit account that allows customers to keep money safely while earning interest and making withdrawals when needed.",
    "EMI stands for Equated Monthly Installment. It is the fixed monthly amount a borrower pays to repay a loan over a specified tenure.",
    "A credit card allows customers to borrow money up to a pre-approved limit and repay it later, usually with interest if not paid by the due date.",
    "A debit card is linked directly to a bank account and allows customers to withdraw cash or make payments using available account balance.",
    "Internet banking allows customers to access banking services online, including balance checks, fund transfers, bill payments, and account statements.",
    "Mobile banking allows customers to perform banking services through a bank's mobile application or mobile-enabled services.",
]


def create_starter_docx(path):
    path.parent.mkdir(parents=True, exist_ok=True)
    document = Document()
    document.add_heading("Banking Knowledge Base", level=1)

    for item in STARTER_KNOWLEDGE_BASE:
        document.add_paragraph(item)

    document.save(path)


def main():
    if not DOC_PATH.exists():
        print("Knowledge base not found. Creating starter DOCX...")
        create_starter_docx(DOC_PATH)

    print("Loading knowledge base...")
    chunks = load_docx(DOC_PATH)

    print("Creating embeddings...")
    embeddings = create_embeddings(chunks)

    EMBEDDINGS_PATH.parent.mkdir(parents=True, exist_ok=True)
    np.save(EMBEDDINGS_PATH, embeddings)

    print("Embeddings saved successfully!")


if __name__ == "__main__":
    main()
