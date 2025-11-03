import os
from dotenv import load_dotenv
from llama_index.core import (
    SimpleDirectoryReader,
    VectorStoreIndex,
    StorageContext,
    load_index_from_storage,
)
import openai

# Load environment variables
load_dotenv()
openai.api_key = os.getenv("OPENAI_API_KEY")

STORAGE_DIR = "./storage"

def build_index(folder_path: str):
    """Reads all files in the folder and builds a LlamaIndex."""
    print(f"\nReading folder: {folder_path}")
    documents = SimpleDirectoryReader(folder_path, recursive=True).load_data()
    print(f"Loaded {len(documents)} documents")

    index = VectorStoreIndex.from_documents(documents)
    index.storage_context.persist(persist_dir=STORAGE_DIR)
    print("Index built and saved successfully.\n")
    return index


def load_or_build_index(folder_path: str):
    """Load existing index if present, otherwise build a new one."""
    if os.path.exists(STORAGE_DIR):
        print("Found existing index, loading...")
        storage_context = StorageContext.from_defaults(persist_dir=STORAGE_DIR)
        return load_index_from_storage(storage_context)
    else:
        print("Building new index...")
        return build_index(folder_path)


def main():
    print("Welcome to LlamaIndex Project Analyzer\n")
    folder_path = input("Enter the folder path you want to index: ").strip()

    if not os.path.exists(folder_path):
        print("Folder not found. Exiting.")
        return

    index = load_or_build_index(folder_path)
    query_engine = index.as_query_engine()

    print("\nYou can now ask questions about your project folder.")
    print(
        "Example: 'Explain what this project does' or 'Where is the main entry point?'"
    )
    print("Type 'exit' to quit.\n")

    while True:
        query = input("Your question: ").strip()
        if query.lower() == "exit":
            print("Exiting... Goodbye!")
            break

        response = query_engine.query(query)
        print(f"\nAnswer:\n{response}\n")


if __name__ == "__main__":
    main()
