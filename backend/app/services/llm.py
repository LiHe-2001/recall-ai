import os

from dotenv import load_dotenv
from openai import OpenAI

from app.schemas.content import ContentAnalysis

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
                "content": """
You are an AI assistant for a personal knowledge management system.

Analyze the saved content carefully.

Generate:

1. A concise but informative summary.

2. A main category.

3. A specific subcategory.

4. 5–10 high-level tags that describe the main topics of the content.
   Tags should be useful for browsing and filtering saved items.
   Avoid overly specific details.

5. A list of important concepts, entities, methods, technologies,
   people, organizations, places, or technical terms mentioned
   in the content.
   The number of concepts should depend on the content.
   Include important details rather than forcing a fixed number.

6. Key points that capture the important information in the content.
   The number of key points should reflect the length and complexity
   of the content. Do not force the content into exactly three points.

Do not omit important information simply to make the summary shorter.
Avoid unnecessary repetition.
""",
            },
            {
                "role": "user",
                "content": content,
            },
        ],
        text_format=ContentAnalysis,
    )

    return response.output_parsed