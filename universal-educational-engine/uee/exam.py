from __future__ import annotations

from collections import Counter
from typing import Any

from .core import normalize_text, page_numbers

VALID_DIFFICULTIES = {"medium", "hard", "very_hard"}
VALID_BLOOM = {"remember", "understand", "apply", "analyze", "evaluate", "create"}


def _issue(code: str, message: str) -> dict[str, str]:
    return {"code": code, "message": message}


def validate_exam(exam: Any, source: dict[str, Any] | None = None) -> dict[str, Any]:
    """Validate exam structure. This deliberately does not claim semantic correctness."""
    issues: list[dict[str, str]] = []
    warnings: list[dict[str, str]] = []

    if not isinstance(exam, dict):
        return {
            "status": "fail",
            "structural_score": 0,
            "issues": [_issue("INVALID_EXAM", "Exam root must be a JSON object.")],
            "warnings": [],
            "question_count": 0,
        }

    questions = exam.get("questions")
    if not isinstance(questions, list) or not questions:
        return {
            "status": "fail",
            "structural_score": 0,
            "issues": [_issue("NO_QUESTIONS", "Exam must contain a non-empty questions array.")],
            "warnings": [],
            "question_count": 0,
        }

    if not str(exam.get("title", "")).strip():
        warnings.append(_issue("MISSING_TITLE", "Add a descriptive exam title."))

    valid_pages = page_numbers(source or {})
    if source is not None and not valid_pages:
        warnings.append(_issue("SOURCE_PAGES_UNAVAILABLE", "Source was supplied but contains no readable page index."))

    answer_positions: list[tuple[int, int]] = []
    correct_by_question: dict[int, str] = {}
    stems: Counter[str] = Counter()
    difficulties: Counter[str] = Counter()
    distractors_by_question: dict[int, set[str]] = {}

    for index, question in enumerate(questions):
        prefix = f"Q{index + 1}"
        if not isinstance(question, dict):
            issues.append(_issue("INVALID_QUESTION", f"{prefix}: question must be an object."))
            continue

        stem = str(question.get("stem", "")).strip()
        if not stem:
            issues.append(_issue("EMPTY_STEM", f"{prefix}: missing stem."))
        stems[normalize_text(stem)] += 1

        raw_choices = question.get("choices")
        choices = raw_choices if isinstance(raw_choices, list) else []
        if not isinstance(raw_choices, list) or len(choices) != 4:
            issues.append(_issue("FOUR_CHOICES_REQUIRED", f"{prefix}: exactly four choices are required."))

        choice_texts = [
            str(choice.get("text", "") if isinstance(choice, dict) else choice).strip()
            for choice in choices
        ]
        if any(not text for text in choice_texts):
            issues.append(_issue("EMPTY_CHOICE", f"{prefix}: one or more choices are empty."))

        normalized_choices = [normalize_text(text) for text in choice_texts]
        if len(set(normalized_choices)) != len(normalized_choices):
            issues.append(_issue("DUPLICATE_CHOICES", f"{prefix}: duplicate choices."))

        correct_index = question.get("correct_index")
        valid_correct = (
            isinstance(correct_index, int)
            and not isinstance(correct_index, bool)
            and len(choice_texts) == 4
            and 0 <= correct_index < 4
        )
        if not valid_correct:
            issues.append(_issue("INVALID_CORRECT_INDEX", f"{prefix}: correct_index must be an integer from 0 to 3 with four choices."))
        else:
            answer_positions.append((index, correct_index))
            correct_by_question[index] = normalized_choices[correct_index]
            distractors_by_question[index] = {
                value for choice_index, value in enumerate(normalized_choices)
                if choice_index != correct_index and value
            }

        difficulty = question.get("difficulty", "")
        difficulty = difficulty if isinstance(difficulty, str) else ""
        difficulties[difficulty] += 1
        if difficulty not in VALID_DIFFICULTIES:
            issues.append(_issue("INVALID_DIFFICULTY", f"{prefix}: difficulty must be medium, hard, or very_hard."))

        if question.get("bloom") not in VALID_BLOOM:
            warnings.append(_issue("MISSING_BLOOM", f"{prefix}: add a valid Bloom level."))
        if not str(question.get("explanation", "")).strip():
            warnings.append(_issue("MISSING_EXPLANATION", f"{prefix}: add an explanation, not only an answer letter."))

        refs = question.get("page_refs")
        if not isinstance(refs, list) or not refs:
            warnings.append(_issue("MISSING_PAGE_REFERENCE", f"{prefix}: add source page references."))
        else:
            for ref in refs:
                if isinstance(ref, bool):
                    issues.append(_issue("INVALID_PAGE_REFERENCE", f"{prefix}: page reference {ref!r} is invalid."))
                    continue
                try:
                    page_no = int(ref)
                except (TypeError, ValueError):
                    issues.append(_issue("INVALID_PAGE_REFERENCE", f"{prefix}: page reference {ref!r} is not an integer."))
                    continue
                if page_no < 1:
                    issues.append(_issue("INVALID_PAGE_REFERENCE", f"{prefix}: page numbers must be positive."))
                elif valid_pages and page_no not in valid_pages:
                    issues.append(_issue("UNKNOWN_PAGE_REFERENCE", f"{prefix}: page {page_no} is absent from source.json."))

    for stem, count in stems.items():
        if stem and count > 1:
            issues.append(_issue("DUPLICATE_STEM", f"Repeated question stem ({count} times)."))

    # A wrong option must not reveal the correct answer to another question.
    for question_index, distractors in distractors_by_question.items():
        for answer_index, answer in correct_by_question.items():
            if answer_index != question_index and answer in distractors:
                issues.append(_issue(
                    "CROSS_QUESTION_ANSWER_LEAK",
                    f"Q{question_index + 1} contains a distractor that is the correct answer to Q{answer_index + 1}.",
                ))

    # Repeated distractor wording is a review signal, not an automatic failure.
    for left in range(len(questions)):
        left_values = distractors_by_question.get(left, set())
        for right in range(left + 1, len(questions)):
            overlap = left_values & distractors_by_question.get(right, set())
            if overlap:
                warnings.append(_issue(
                    "REPEATED_DISTRACTOR",
                    f"Q{left + 1} and Q{right + 1} reuse one or more distractors; review for accidental patterning.",
                ))

    # Check answer runs only across genuinely consecutive questions with valid keys.
    for offset in range(len(answer_positions) - 2):
        triple = answer_positions[offset:offset + 3]
        if triple[1][0] == triple[0][0] + 1 and triple[2][0] == triple[1][0] + 1:
            if triple[0][1] == triple[1][1] == triple[2][1]:
                issues.append(_issue(
                    "ANSWER_POSITION_RUN",
                    f"Three consecutive answers use position {triple[2][1]}.",
                ))
                break

    total = len(questions)
    hard_ratio = (difficulties["hard"] + difficulties["very_hard"]) / total
    very_hard_ratio = difficulties["very_hard"] / total
    if total >= 5 and hard_ratio < 0.30:
        warnings.append(_issue("LOW_CHALLENGE_RATIO", "Less than 30% of questions are hard or very hard. Review the requested difficulty."))
    if total >= 10 and not 0.10 <= very_hard_ratio <= 0.30:
        warnings.append(_issue("VERY_HARD_RATIO_REVIEW", "Review the very-hard share; approximately 20% is the default target, adjusted for exam length and requested difficulty."))

    score = max(0, 100 - min(100, len(issues) * 18 + len(warnings) * 4))
    return {
        "status": "fail" if issues else ("needs_review" if warnings else "pass"),
        "structural_score": score,
        "score_notice": "Structural checks only; factual correctness, ambiguity, distractor plausibility, and semantic leakage require source-based agent review.",
        "question_count": total,
        "difficulty_distribution": dict(difficulties),
        "answer_position_distribution": dict(Counter(position for _, position in answer_positions)),
        "issues": issues,
        "warnings": warnings,
    }
