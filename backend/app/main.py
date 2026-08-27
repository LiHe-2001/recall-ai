from app.schemas.content import SavedItem
from app.services.llm import summarize_content


def main():
    content = """
    Machine learning is a branch of artificial intelligence that
    allows computers to learn patterns from data rather than being
    explicitly programmed for every task.

    Supervised learning uses labeled training data. Common supervised
    learning algorithms include linear regression, logistic regression,
    decision trees, random forests, and neural networks.

    Unsupervised learning works with unlabeled data. Clustering,
    dimensionality reduction, and anomaly detection are common
    examples.

    A machine learning workflow typically involves collecting data,
    cleaning the data, performing exploratory analysis, engineering
    features, training a model, evaluating its performance, and
    deploying the model.

    Model evaluation depends on the problem. Classification may use
    accuracy, precision, recall, F1 score, or ROC-AUC. Regression may
    use metrics such as MAE, MSE, RMSE, or R-squared.

    Overfitting occurs when a model learns the training data too
    closely and performs poorly on unseen data. Techniques such as
    cross-validation, regularization, feature selection, and early
    stopping can help reduce overfitting.

    The ultimate goal is not simply to perform well on the training
    data, but to generalize effectively to new, unseen observations.
    """

    analysis = summarize_content(content)

    saved_item = SavedItem(
        platform="youtube",
        content_type="video",
        content_source="youtube_transcript",
        title="Introduction to Machine Learning",
        url="https://example.com/video",
        author="Example Creator",
        raw_content=content,
        analysis=analysis,
    )

    print(saved_item.model_dump_json(indent=2))


if __name__ == "__main__":
    main()

from app.database import engine


def main():
    connection = engine.connect()

    print("Database connected!")

    connection.close()


if __name__ == "__main__":
    main()