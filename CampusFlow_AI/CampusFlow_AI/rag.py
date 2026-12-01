import chromadb
import requests
import re
import hashlib


# ==========================================
# 1. CREATE PERSISTENT VECTOR DATABASE
# ==========================================

client = chromadb.PersistentClient(
    path="campusflow_db"
)

collection = client.get_or_create_collection(
    name="college_documents_v4"
)


# ==========================================
# 2. GENERATE TEXT EMBEDDINGS
# ==========================================

def get_embedding(text):

    response = requests.post(
        "http://localhost:11434/api/embed",
        json={
            "model": "nomic-embed-text:latest",
            "input": text
        },
        timeout=120
    )

    response.raise_for_status()

    return response.json()["embeddings"][0]


# ==========================================
# 3. IDENTIFY TARGET DOCUMENT
# ==========================================

def identify_target_file(question):

    q = question.lower()

    # Fee-related questions
    if any(word in q for word in [
        "fee", "payment", "dues",
        "scholarship", "accounts"
    ]):
        return "fee_notice.txt"

    # Exam registration questions
    elif "registration" in q and any(word in q for word in [
        "exam", "examination"
    ]):
        return "fee_notice.txt"

    # Holiday-related questions
    elif any(word in q for word in [
        "holiday", "christmas",
        "college closed", "classes resume",
        "class resume", "regular classes"
    ]):
        return "holiday_notice.txt"

    # Internship-related questions
    elif any(word in q for word in [
        "internship", "orientation",
        "training", "intern"
    ]):
        return "internship_notice.txt"

    # Exam instructions and required documents
    elif any(word in q for word in [
        "carry", "documents", "bring",
        "student id", "report",
        "examination materials",
        "exam instructions", "exam rules",
        "what should i take"
    ]):
        return "exam_notification.txt"

    # Exam timetable questions
    elif any(word in q for word in [
        "exam", "examination", "timetable",
        "subject", "hall ticket", "semester",
        "next paper", "exam date"
    ]):
        return "exam_timetable.txt"

    return None


# ==========================================
# 4. EXTRACT DOCUMENTS AND FILENAMES
# ==========================================

def extract_documents(context):

    pattern = r'(?m)^([^\n]+\.(?:txt|pdf)):\s*$'

    matches = list(re.finditer(pattern, context))

    documents = []

    for i, match in enumerate(matches):

        filename = match.group(1).strip()

        start = match.end()

        end = (
            matches[i + 1].start()
            if i + 1 < len(matches)
            else len(context)
        )

        content = context[start:end].strip()

        if content:

            documents.append({
                "filename": filename,
                "content": content
            })

    return documents


# ==========================================
# 5. SPLIT DOCUMENTS INTO SMART CHUNKS
# ==========================================

def split_text(text, chunk_size=500, overlap=80):

    words = text.split()

    chunks = []

    start = 0

    while start < len(words):

        end = min(
            start + chunk_size,
            len(words)
        )

        chunk = " ".join(words[start:end])

        if chunk.strip():
            chunks.append(chunk)

        if end == len(words):
            break

        start = end - overlap

    return chunks


# ==========================================
# 6. INDEX DOCUMENTS INTO CHROMADB
# ==========================================

def index_documents(context):

    documents = extract_documents(context)

    indexed_count = 0

    for document in documents:

        filename = document["filename"]

        content = document["content"]

        chunks = split_text(content)

        for index, chunk in enumerate(chunks):

            try:

                embedding = get_embedding(chunk)

                unique_id = hashlib.md5(
                    f"{filename}_{index}_{chunk}".encode()
                ).hexdigest()

                collection.upsert(
                    ids=[unique_id],
                    embeddings=[embedding],
                    documents=[chunk],
                    metadatas=[{
                        "filename": filename,
                        "chunk_index": index,
                        "source": filename
                    }]
                )

                indexed_count += 1

            except Exception as e:

                print(
                    f"Indexing error in {filename}: {e}"
                )

    return indexed_count


# ==========================================
# 7. RETRIEVE RELEVANT DOCUMENTS
# ==========================================

def retrieve_context(question, top_k=3):

    if not question.strip():
        return ""

    try:

        target_file = identify_target_file(question)

        query_embedding = get_embedding(question)

        total_documents = collection.count()

        if total_documents == 0:
            return "No college documents have been indexed yet."

        query_args = {
            "query_embeddings": [query_embedding],
            "n_results": min(top_k, total_documents),
            "include": [
                "documents",
                "metadatas",
                "distances"
            ]
        }

        if target_file:

            query_args["where"] = {
                "filename": target_file
            }

        results = collection.query(**query_args)

        retrieved_context = []

        documents = results.get(
            "documents", [[]]
        )[0]

        metadatas = results.get(
            "metadatas", [[]]
        )[0]

        for document, metadata in zip(
            documents, metadatas
        ):

            filename = metadata.get(
                "filename",
                "Unknown document"
            )

            retrieved_context.append(
                f"""
SOURCE: {filename}

Content:
{document}

--------------------------------
"""
            )

        if not retrieved_context:
            return "No relevant information found."

        return "\n".join(retrieved_context)

    except Exception as e:

        print(f"Retrieval error: {e}")

        return "Unable to retrieve college documents."


# ==========================================
# 8. DISPLAY DOCUMENT SOURCES
# ==========================================

def get_sources(question, top_k=4):

    if not question.strip():
        return []

    try:

        target_file = identify_target_file(question)

        query_embedding = get_embedding(question)

        total_documents = collection.count()

        if total_documents == 0:
            return []

        query_args = {
            "query_embeddings": [query_embedding],
            "n_results": min(top_k, total_documents),
            "include": [
                "metadatas",
                "distances"
            ]
        }

        if target_file:

            query_args["where"] = {
                "filename": target_file
            }

        results = collection.query(**query_args)

        sources = []

        metadatas = results.get(
            "metadatas", [[]]
        )[0]

        distances = results.get(
            "distances", [[]]
        )[0]

        for metadata, distance in zip(
            metadatas, distances
        ):

            sources.append({

                "filename": metadata.get(
                    "filename",
                    "Unknown"
                ),

                "chunk_index": metadata.get(
                    "chunk_index",
                    "Unknown"
                ),

                "distance": round(
                    distance, 4
                )

            })

        return sources

    except Exception as e:

        print(f"Source retrieval error: {e}")

        return []


# ==========================================
# 9. GET DATABASE STATISTICS
# ==========================================

def get_database_stats():

    return {

        "total_chunks": collection.count(),

        "database": "ChromaDB",

        "embedding_model": "nomic-embed-text",

        "collection": "college_documents_v4"

    }