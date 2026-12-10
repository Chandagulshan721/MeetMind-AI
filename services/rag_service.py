from sentence_transformers import SentenceTransformer
import faiss
import numpy as np
# Load the sentence embedding model
embedding_model = SentenceTransformer("all-MiniLM-L6-v2")

def create_embeddings(chunks):

    embeddings = embedding_model.encode(chunks)

    embeddings = np.array(embeddings).astype("float32")

    return embeddings

def split_transcript(transcript):

    words = transcript.split()

    chunks = []

    chunk_size = 100

    for i in range(0, len(words), chunk_size):

        chunk = " ".join(words[i:i + chunk_size])

        chunks.append(chunk)

    return chunks

def create_faiss_index(embeddings):

    dimension = embeddings.shape[1]

    index = faiss.IndexFlatL2(dimension)

    index.add(embeddings)

    return index

def search_transcript(question, chunks, index):

    question_embedding = embedding_model.encode([question])

    question_embedding = np.array(question_embedding).astype("float32")

    distances, indices = index.search(question_embedding, k=3)

    results = []

    for i in indices[0]:

        if 0 <= i < len(chunks):
            results.append(chunks[i])

    return results
from services.meeting_analysis_service import client

def answer_question(question, chunks, index):

    relevant_chunks = search_transcript(
        question, chunks, index
    )

    context = "\n\n".join(relevant_chunks)

    response = client.chat.completions.create(
        model="openai/gpt-oss-20b",
        messages=[
            {
                "role": "system",
                "content": """
                You are a meeting assistant.

                Answer the user's question using only
                the provided meeting transcript context.

                If the answer is not available,
                say "This information was not found
                in the meeting transcript."
                """
            },
            {
                "role": "user",
                "content": f"""
                Meeting Transcript Context:
                {context}

                Question:
                {question}
                """
            }
        ],
        temperature=0.2
    )

    return response.choices[0].message.content
