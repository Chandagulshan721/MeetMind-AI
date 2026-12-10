
# MeetMind AI – Meeting Intelligence Assistant

MeetMind AI is an AI-powered meeting intelligence application that helps users understand meeting discussions, identify important decisions, extract action items, and ask questions about meeting content.

Users can upload meeting transcripts (`.txt`) or audio recordings (`.mp3`, `.wav`, `.m4a`). The application uses a Large Language Model (LLM) to generate meeting insights and Retrieval-Augmented Generation (RAG) to answer questions based on the uploaded meeting transcript.

## Key Features

- Upload meeting transcripts and audio recordings.
- Convert audio recordings into text using speech-to-text.
- Generate AI-powered meeting summaries.
- Identify key decisions and action items.
- Extract responsible people and deadlines when mentioned.
- Ask questions about meeting discussions using RAG.
- View meeting analysis through a web dashboard.

## Technology Stack

| Component | Technology |
|---|---|
| Programming Language | Python 3.12 |
| Backend Framework | Flask |
| Large Language Model | Groq API – openai/gpt-oss-20b |
| Audio Transcription | Groq Whisper – whisper-large-v3-turbo |
| Embedding Model | Sentence Transformers – all-MiniLM-L6-v2 |
| Vector Database | FAISS |
| Frontend | HTML, CSS |
| Markdown Formatting | Python-Markdown |
| HTML Sanitization | Bleach |
| Environment Management | python-dotenv |

## System Architecture

MeetMind AI follows a simple pipeline combining LLM-based meeting analysis and Retrieval-Augmented Generation (RAG).

### Workflow

1. **Meeting Upload:** The user uploads a text transcript or audio recording through the Flask web interface.
2. **Audio Transcription:** If an audio file is uploaded, Groq Whisper converts it into text.
3. **Meeting Analysis:** The transcript is sent to the Groq LLM to generate a summary, key decisions, action items, responsible people, and deadlines.
4. **Text Chunking:** The transcript is divided into smaller chunks for retrieval.
5. **Embedding Generation:** Sentence Transformers converts the chunks into numerical embeddings.
6. **Vector Indexing:** FAISS stores the embeddings and enables similarity search.
7. **Question Answering:** When the user asks a question, the system retrieves the three most relevant chunks and sends them as context to the Groq LLM.
8. **Response Display:** The answer is displayed through the MeetMind AI dashboard.

### Architecture Diagram

```text
             User
               |
               v
       Flask Web Interface
               |
               v
         Meeting Upload
               |
          +----+----+
          |         |
       TXT File   Audio File
          |         |
          |      Groq Whisper
          |         |
          +----+----+
               |
               v
        Meeting Transcript
               |
          +----+-----+
          |          |
          v          v
     Groq LLM    Text Chunking
   Meeting       |
   Analysis      v
             Sentence Transformers
                  |
                  v
                 FAISS
                  |
             User Question
                  |
                  v
           Similarity Search
                  |
                  v
          Relevant Text Chunks
                  |
                  v
               Groq LLM
                  |
                  v
            Final Answer
```

## Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/Chandagulshan721/MeetMind-AI.git
cd MeetMind-AI
```

### 2. Create a Virtual Environment

```bash
python -m venv .venv
```

Activate it on Windows:

```bash
.venv\Scripts\activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure Environment Variables

Create a `.env` file in the project root directory.

Add your Groq API key:

```env
GROQ_API_KEY=your_groq_api_key
```

Replace the placeholder with your own Groq API key.

### 5. Run the Application

```bash
python app.py
```

Open your browser and visit:

```text
http://127.0.0.1:5000
```

The MeetMind AI application should now be running locally.

**Note:** Never upload your `.env` file or share your API key publicly.

## RAG and LLM Design Decisions

### Large Language Model (LLM)

I used `openai/gpt-oss-20b` through the Groq API for meeting analysis and question answering.

**Reason for selection:**
- Provides language understanding and generation capabilities.
- Supports summarization and question answering.
- Can be integrated through the Groq API.

### Embedding Model

I used `all-MiniLM-L6-v2` from Sentence Transformers.

**Reason for selection:**
- Lightweight sentence embedding model.
- Converts text into numerical representations.
- Suitable for semantic similarity search.

### Vector Database

I used FAISS with `IndexFlatL2`.

**Reason for selection:**
- Enables similarity search over transcript embeddings.
- Simple to integrate with Python.
- Suitable for a small-scale prototype.

### Chunking Strategy

The meeting transcript is divided into chunks of approximately 100 words.

The system retrieves the top 3 relevant chunks for each user question.

This helps provide the LLM with relevant meeting context instead of sending the entire transcript for every question.

### Orchestration

I used simple Python service modules instead of an orchestration framework.

This keeps the application architecture straightforward and easier to understand and maintain.

### Prompt Design and Guardrails

- The LLM is instructed to use only the uploaded meeting transcript.
- Missing information should be reported as "Not specified".
- The model is instructed not to invent meeting details.
- During RAG question answering, responses are based on retrieved transcript context.

## Engineering Decisions

- Used Flask to build a lightweight web application.
- Separated meeting analysis, audio transcription, and RAG logic into individual service modules.
- Used environment variables to manage API credentials.
- Added `.gitignore` to prevent sensitive files and local development folders from being uploaded.
- Used `secure_filename` for uploaded file names.
- Used Markdown formatting to improve the readability of AI-generated reports.
- Used Bleach to sanitize formatted HTML before displaying it.

## Current Limitations

- Meeting data is maintained in application memory rather than a persistent database.
- The application is designed as a single-user prototype and does not provide multi-user session isolation.
- RAG answers do not currently include source citations or transcript timestamps.
- Chunking currently uses a simple word-based strategy without overlap.
- Automated test coverage is not yet implemented.
- Production deployment and authentication are not yet implemented.
- Audio transcription accuracy depends on recording quality and supported languages.

## Future Improvements

- Add database support for storing multiple meetings and analysis results.
- Implement user authentication and session management.
- Improve chunking with overlap and transcript metadata.
- Include source references and timestamps in RAG answers.
- Add automated unit and integration tests.
- Containerize the application using Docker.
- Deploy the application on a cloud platform such as AWS.
- Add structured logging, monitoring, and error handling.

## AI Tools Used During Development

- **ChatGPT:** Used for technical guidance, understanding RAG concepts, debugging errors, improving prompts, and planning the application architecture.
- **Groq API:** Used for meeting analysis and context-based question answering.
- **PyCharm:** Used as the development environment.

AI assistance was used as a development aid. I reviewed, integrated, tested, and refined the implementation while building the project.

## What I Would Do Differently With More Time

If I had more time to develop MeetMind AI, I would focus on improving reliability, scalability, and the overall user experience.

My priorities would be:

1. Improve the RAG pipeline with overlapping chunks and better retrieval strategies.
2. Add source references and timestamps so users can verify answers against the original meeting.
3. Store meeting transcripts, summaries, and action items in a database.
4. Build a more structured action-item extraction system.
5. Add automated tests to validate the application.
6. Containerize the application using Docker and explore cloud deployment.
7. Improve error handling, logging, and monitoring.

This project helped me understand how LLMs, embeddings, vector search, and retrieval-augmented generation can be combined to build a practical AI application.

