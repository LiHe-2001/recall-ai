from app.services.llm import summarize_content


def main():
    content = """
    Machine learning is a field of artificial intelligence
    that allows computers to learn patterns from data.
    """

    result = summarize_content(content)

    print(result)


if __name__ == "__main__":
    main()