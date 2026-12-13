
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
## Dockerization and AWS EC2 Deployment

MeetMind AI was containerized using Docker and deployed on an AWS EC2 Ubuntu server.

### Deployment Architecture

The application runs inside a Docker container on an AWS EC2 instance.

**Deployment flow:**

Developer Machine → Docker Image → AWS EC2 Instance → Docker Container → Public Web Browser

### 1. AWS EC2 Configuration

The following configuration was used:

| Configuration | Details |
|---|---|
| Cloud Provider | Amazon Web Services (AWS) |
| Service | Amazon EC2 |
| Operating System | Ubuntu Server 24.04 LTS |
| Instance Type | t3.micro |
| Storage | 8 GB gp3 |
| Container Platform | Docker |
| Application Port | 5000 (container) |
| Public HTTP Port | 80 |

### 2. Install Docker on EC2

Connect to the EC2 instance through SSH and install Docker:

```bash
sudo apt update
sudo apt install -y docker.io
sudo systemctl enable --now docker
docker --version
```

### 3. Build the Docker Image

On the local development machine, build the application image:

```bash
docker build -t meetmind-ai:latest .
```

### 4. Transfer the Docker Image to AWS

Save the Docker image as a TAR archive:

```bash
docker save meetmind-ai:latest -o meetmind-ai.tar
```

Transfer the image to the EC2 instance using SCP:

```bash
scp -i "meetmind-ai-key.pem" meetmind-ai.tar ubuntu@YOUR_EC2_PUBLIC_IP:/home/ubuntu/
```

Load the image on the EC2 instance:

```bash
sudo docker load -i /home/ubuntu/meetmind-ai.tar
```

### 5. Configure Environment Variables

Create an environment file on the EC2 instance:

```bash
nano /home/ubuntu/.env
```

Add the Groq API key:

```env
GROQ_API_KEY=your_groq_api_key
```

Keep this file private. Never upload API keys or `.env` files to GitHub.

### 6. Run the Docker Container

Start the application:

```bash
sudo docker run -d \
  --name meetmind-container \
  --restart unless-stopped \
  -p 80:5000 \
  --env-file /home/ubuntu/.env \
  meetmind-ai:latest
```

Verify the running container:

```bash
sudo docker ps
```

### 7. Configure AWS Security Group

The EC2 security group was configured with:

| Type | Port | Source |
|---|---:|---|
| SSH | 22 | My IP |
| HTTP | 80 | 0.0.0.0/0 |

SSH access was restricted to the developer's IP address, while HTTP access was allowed for public website access.

### 8. Access the Deployed Application

The application can be accessed through the EC2 public IPv4 address:

**Live Demo:** http://13.201.22.252/

### Deployment Outcome

MeetMind AI was successfully containerized with Docker and deployed on AWS EC2. The deployed application was tested through a web browser, including meeting upload and AI-powered analysis.
### Deployment Screenshots

#### 1. AWS EC2 Instance
<img width="1911" height="870" alt="image" src="https://github.com/user-attachments/assets/6b6f9028-ab7c-4bfa-97dc-16dfbae2f345" />

#### 2. Docker Container Running on AWS
<img width="1465" height="708" alt="image" src="https://github.com/user-attachments/assets/bc1be4cc-731c-427f-9742-b4f98f180869" />

## Current Limitations

- Meeting data is maintained in application memory rather than a persistent database.
- The application is designed as a single-user prototype and does not provide multi-user session isolation.
- RAG answers do not currently include source citations or transcript timestamps.
- Chunking currently uses a simple word-based strategy without overlap.
- Automated test coverage is not yet implemented.
- HTTPS, user authentication, and additional production security hardening are not yet implemented.
- Audio transcription accuracy depends on recording quality and supported languages.

## Future Improvements

- Add database support for storing multiple meetings and analysis results.
- Implement user authentication and session management.
- Improve chunking with overlap and transcript metadata.
- Include source references and timestamps in RAG answers.
- Add automated unit and integration tests.
- Implement HTTPS and secure domain configuration.
- Add user authentication and session management.
- Add persistent database storage.
- Improve application monitoring and logging..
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

