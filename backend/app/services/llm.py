import os

from dotenv import load_dotenv
from openai import OpenAI


load_dotenv()

client = OpenAI(
    api_key=os.getenv("OPENAI_API_KEY")
)


def summarize_content(content: str) -> str:
    response = client.responses.create(
        model="gpt-5-mini",
        input=f"""
You are an AI assistant for a personal knowledge management system.

Analyze the following saved content.

Content:
{content}

Provide:
1. A concise summary
2. The main category
3. A subcategory
4. Five relevant tags
5. Three key points
"""
    )

    return response.output_text