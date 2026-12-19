import pytest

from ai_engineering.llm.tfidf_search import TfIdfSearch


def test_search_returns_most_relevant_document():
    search = TfIdfSearch([
        "Python is used for data science",
        "PyTorch builds neural networks",
        "Docker packages applications",
    ])

    results = search.search("Python data")

    assert results[0][2] == "Python is used for data science"
    assert results[0][1] > results[1][1]


def test_search_rejects_empty_documents():
    with pytest.raises(ValueError):
        TfIdfSearch([])
