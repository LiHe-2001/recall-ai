import os

from dotenv import load_dotenv
from openai import OpenAI

from app.models.content import ContentAnalysis


load_dotenv()

client = OpenAI(
    api_key=os.getenv("OPENAI_API_KEY")
)


def summarize_content(content: str) -> ContentAnalysis:
    response = client.responses.parse(
        model="gpt-5-mini",
        input=[
            {
                "role": "system",
                "content": (
                    "You are an AI assistant for a personal "
                    "knowledge management system. "
                    "Analyze saved content and classify it accurately."
                ),
            },
            {
                "role": "user",
                "content": content,
            },
        ],
        text_format=ContentAnalysis,
    )

    return response.output_parsed