
import os
from groq import Groq
from dotenv import load_dotenv

load_dotenv()

client = Groq(
    api_key=os.getenv("GROQ_API_KEY")
)

def analyze_meeting(transcript):

    response = client.chat.completions.create(
        model="openai/gpt-oss-20b",
        messages=[
            {
                "role": "system",
                "content": """
                You are a meeting intelligence assistant.

                Analyze the meeting transcript and provide:

                1. Meeting Summary
                2. Key Decisions
                3. Action Items
                4. Responsible People
                5. Deadlines

                Only use information from the transcript.
                If information is missing, mention "Not specified".
                Do not invent details.
                """
            },
            {
                "role": "user",
                "content": transcript
            }
        ],
        temperature=0.2
    )

    return response.choices[0].message.content

