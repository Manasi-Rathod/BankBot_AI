import numpy as np

from src.chatbot import BankingChatbot
from src.doc_loader import load_docx
from src.retriever import retrieve_relevant_text


DOC_PATH = "data/Banking_Knowledge_Base.docx"
EMBEDDINGS_PATH = "data/kb_docx_embeddings.npy"


def main():
    print("Loading Banking Knowledge Base...")

    texts = load_docx(DOC_PATH)
    embeddings = np.load(EMBEDDINGS_PATH)
    chatbot = BankingChatbot()

    print("\n===== BANKING CHATBOT =====")
    print("Type 'exit' to quit.\n")

    while True:
        query = input("You: ")

        if query.lower() == "exit":
            break

        context = retrieve_relevant_text(query, texts, embeddings)
        answer = chatbot.generate_response(query, context)

        print("\nBot:", answer)
        print()


if __name__ == "__main__":
    main()
