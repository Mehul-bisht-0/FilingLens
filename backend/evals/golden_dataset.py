"""
Golden dataset for evaluating FilingLens
These are sample queries for testing the system
"""
from typing import List
from dataclasses import dataclass


@dataclass
class EvaluationQuery:
    query: str
    query_type: str
    expected_keywords: List[str]


GOLDEN_DATASET: List[EvaluationQuery] = [
    # Narrative queries
    EvaluationQuery(
        query="What are the main risk factors discussed?",
        query_type="narrative",
        expected_keywords=["risk", "factors"],
    ),
    EvaluationQuery(
        query="Who is the CEO?",
        query_type="narrative",
        expected_keywords=["CEO", "officer"],
    ),
    EvaluationQuery(
        query="What products and services does the company offer?",
        query_type="narrative",
        expected_keywords=["products", "services"],
    ),
    # Numeric queries
    EvaluationQuery(
        query="What was the total revenue for the latest fiscal year?",
        query_type="numeric",
        expected_keywords=["revenue"],
    ),
    EvaluationQuery(
        query="What was the net income for the latest fiscal year?",
        query_type="numeric",
        expected_keywords=["income", "net"],
    ),
    # Comparative queries
    EvaluationQuery(
        query="How does revenue compare to the previous fiscal year?",
        query_type="comparative",
        expected_keywords=["previous", "compare"],
    ),
    # Adversarial/edge cases
    EvaluationQuery(
        query="What is the meaning of life?",
        query_type="unsupported",
        expected_keywords=["unable", "cannot"],
    ),
    EvaluationQuery(
        query="What is the price of the stock?",
        query_type="unsupported",
        expected_keywords=["unable", "cannot"],
    ),
]
