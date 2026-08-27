from app.models.content import SavedItem
from app.services.llm import summarize_content


def main():
    content = """
    Machine learning is a field of artificial intelligence
    that allows computers to learn patterns from data.
    """

    analysis = summarize_content(content)

    saved_item = SavedItem(
        platform="youtube",
        content_type="video",
        title="Introduction to Machine Learning",
        url="https://example.com/video",
        author="Example Creator",
        raw_content=content,
        analysis=analysis,
    )

    print(saved_item.model_dump_json(indent=2))


if __name__ == "__main__":
    main()