from __future__ import annotations

from collections import Counter
from typing import Any

from .core import normalize_text, page_numbers


VALID_DIFFICULTIES = {"medium", "hard", "very_hard"}
VALID_BLOOM = {"remember", "understand", "apply", "analyze", "evaluate", "create"}


def validate_exam(exam: dict[str, Any], source: dict[str, Any] | None = None) -> dict[str, Any]:
    issues: list[dict[str, str]] = []
    warnings: list[dict[str, str]] = []
    questions = exam.get("questions", [])
    if not isinstance(questions, list) or not questions:
        return {
            "status": "fail",
            "structural_score": 0,
            "issues": [{"code": "NO_QUESTIONS", "message": "Exam must contain a non-empty questions array."}],
            "warnings": [],
            "question_count": 0,
        }

    valid_pages = page_numbers(source or {})
    answer_positions: list[int] = []
    stems: Counter[str] = Counter()
    correct_by_question: dict[int, str] = {}
    difficulties: Counter[str] = Counter()

    for index, question in enumerate(questions, start=1):
        prefix = f"Q{index}"
        stem = str(question.get("stem", "")).strip()
        if not stem:
            issues.append({"code": "EMPTY_STEM", "message": f"{prefix}: missing stem."})
        stems[normalize_text(stem)] += 1

        choices = question.get("choices", [])
        if not isinstance(choices, list) or len(choices) != 4:
            issues.append({"code": "FOUR_CHOICES_REQUIRED", "message": f"{prefix}: exactly four choices are required."})
            choices = choices if isinstance(choices, list) else []
        choice_texts = [str(c.get("text", "") if isinstance(c, dict) else c).strip() for c in choices]
        if any(not x for x in choice_texts):
            issues.append({"code": "EMPTY_CHOICE", "message": f"{prefix}: one or more choices are empty."})
        normalized_choices = [normalize_text(x) for x in choice_texts]
        if len(set(normalized_choices)) != len(normalized_choices):
            issues.append({"code": "DUPLICATE_CHOICES", "message": f"{prefix}: duplicate choices."})

        correct_index = question.get("correct_index")
        if not isinstance(correct_index, int) or isinstance(correct_index, bool) or not 0 <= correct_index < 4:
            issues.append({"code": "INVALID_CORRECT_INDEX", "message": f"{prefix}: correct_index must be an integer from 0 to 3."})
        elif len(choice_texts) == 4:
            answer_positions.append(correct_index)
            correct_by_question[index - 1] = normalize_text(choice_texts[correct_index])

        difficulty = question.get("difficulty", "")
        if not isinstance(difficulty, str):
            difficulty = ""
        difficulties[difficulty] += 1
        if difficulty not in VALID_DIFFICULTIES:
            issues.append({"code": "INVALID_DIFFICULTY", "message": f"{prefix}: difficulty must be medium, hard, or very_hard."})
        bloom = question.get("bloom", "")
        if bloom not in VALID_BLOOM:
            warnings.append({"code": "MISSING_BLOOM", "message": f"{prefix}: add a valid Bloom level."})
        if not str(question.get("explanation", "")).strip():
            warnings.append({"code": "MISSING_EXPLANATION", "message": f"{prefix}: add an explanation, not only an answer letter."})
        refs = question.get("page_refs", [])
        if not refs:
            warnings.append({"code": "MISSING_PAGE_REFERENCE", "message": f"{prefix}: no source page reference."})
        else:
            for page_ref in refs:
                try:
                    page_number = int(page_ref)
                except (TypeError, ValueError):
                    issues.append({"code": "INVALID_PAGE_REFERENCE", "message": f"{prefix}: page reference {page_ref!r} is not an integer."})
                    continue
                if valid_pages and page_number not in valid_pages:
                    issues.append({"code": "UNKNOWN_PAGE_REFERENCE", "message": f"{prefix}: references page {page_number}, which is absent from source.json."})

    for stem, count in stems.items():
        if stem and count > 1:
            issues.append({"code": "DUPLICATE_STEM", "message": f"Repeated question stem ({count} times)."})

    # Direct leakage: an option in one question exactly repeats another question's
    # correct answer. Semantic leakage still requires source-aware agent review.
    for question_index, question in enumerate(questions):
        choices = question.get("choices", [])
        if not isinstance(choices, list):
            continue
        for choice in choices:
            text = str(choice.get("text", "") if isinstance(choice, dict) else choice)
            normalized = normalize_text(text)
            if not normalized:
                continue
            for answer_index, answer in correct_by_question.items():
                if answer_index != question_index and normalized == answer:
                    issues.append({
                        "code": "CROSS_QUESTION_ANSWER_LEAK",
                        "message": f"Q{question_index + 1} contains the correct answer text of Q{answer_index + 1}.",
                    })

    for idx in range(2, len(answer_positions)):
        if answer_positions[idx] == answer_positions[idx - 1] == answer_positions[idx - 2]:
            issues.append({"code": "ANSWER_POSITION_RUN", "message": f"Three consecutive answers use position {answer_positions[idx]}."})
            break

    total = len(questions)
    hard_ratio = sum(difficulties[x] for x in ("hard", "very_hard")) / total
    very_hard_ratio = difficulties["very_hard"] / total
    if hard_ratio < 0.30:
        warnings.append({"code": "LOW_CHALLENGE_RATIO", "message": "Less than 30% of questions are hard or very hard."})
    if total >= 10 and not 0.10 <= very_hard_ratio <= 0.30:
        warnings.append({"code": "VERY_HARD_RATIO_REVIEW", "message": "Review the very-hard share; the default target is approximately 20%, adjusted to the requested difficulty and exam length."})

    # This is a transparent structural score, not a semantic correctness score.
    deductions = min(100, len(issues) * 18 + len(warnings) * 4)
    score = max(0, 100 - deductions)
    return {
        "status": "fail" if issues else ("needs_review" if warnings else "pass"),
        "structural_score": score,
        "score_notice": "Structural checks only; factual correctness, ambiguity, distractor plausibility, and semantic leakage require source-based human/agent review.",
        "question_count": total,
        "difficulty_distribution": dict(difficulties),
        "answer_position_distribution": dict(Counter(answer_positions)),
        "issues": issues,
        "warnings": warnings,
    }
