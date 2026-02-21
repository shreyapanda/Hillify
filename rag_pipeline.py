import os
from langchain_community.document_loaders import TextLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.vectorstores import FAISS
from langchain_community.embeddings import HuggingFaceEmbeddings


# ----------------------------
# DATA PATH DETECTION
# ----------------------------

def get_data_path(destination: str):

    kumaun_places = ["Nainital", "Ranikhet", "Almora"]
    garhwal_places = ["Badrinath", "Kedarnath", "Rishikesh", "Auli"]

    if destination in kumaun_places:
        region_folder = "kumaun"
    elif destination in garhwal_places:
        region_folder = "garhwal"
    else:
        raise ValueError(f"Unknown destination: {destination}")

    filename = f"{destination.lower()}_cluster.txt"
    return os.path.join("data", region_folder, filename)


# ----------------------------
# VECTOR STORE CREATION
# ----------------------------

def create_vector_store(destination: str):

    data_path = get_data_path(destination)
    index_path = f"faiss_index_{destination.lower()}"

    embeddings = HuggingFaceEmbeddings(
        model_name="sentence-transformers/all-MiniLM-L6-v2",
        model_kwargs={"device": "cpu"}
    )

    if os.path.exists(index_path):
        return FAISS.load_local(
            index_path,
            embeddings,
            allow_dangerous_deserialization=True
        )

    loader = TextLoader(data_path)
    documents = loader.load()

    text_splitter = RecursiveCharacterTextSplitter(
        chunk_size=500,
        chunk_overlap=50
    )

    docs = text_splitter.split_documents(documents)

    vectorstore = FAISS.from_documents(docs, embeddings)
    vectorstore.save_local(index_path)

    return vectorstore


# ----------------------------
# RETRIEVAL FUNCTION
# ----------------------------

def retrieve_context(query: str, destination: str):

    vectorstore = create_vector_store(destination)

    # Reduced to k=2 for better grounding
    results = vectorstore.similarity_search(query, k=2)

    context = "\n\n".join([doc.page_content for doc in results])

    return context