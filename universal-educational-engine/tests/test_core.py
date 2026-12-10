from uee.core import normalize_text
from uee.exam import validate_exam
from uee.cli import rank_books


def test_normalize_arabic_diacritics():
    assert normalize_text("مُهَارَات   رقمية") == "مهارات رقمية"


def test_rank_books_penalizes_curriculum_mismatch():
    items = [
        {"country": "Jordan", "grade": "11", "track": "Academic", "semester": "First", "subject": "Digital Skills", "official": True, "edition_year": 2025},
        {"country": "Jordan", "grade": "10", "track": "Academic", "semester": "First", "subject": "Digital Skills", "official": True, "edition_year": 2026},
    ]
    ranked = rank_books(items, {"country": "Jordan", "grade": "11", "track": "Academic", "semester": "First", "subject": "Digital Skills"})
    assert ranked[0]["grade"] == "11"
    assert all(x["verification_status"] == "candidate_only" for x in ranked)


def test_exam_requires_four_choices_and_medium_minimum():
    exam = {"questions": [{
        "stem": "ما المفهوم؟",
        "choices": [{"text": "أ"}, {"text": "ب"}, {"text": "ج"}, {"text": "د"}],
        "correct_index": 0,
        "difficulty": "medium",
        "bloom": "understand",
        "explanation": "لأنه مطابق للمصدر.",
        "page_refs": [1],
    }]}
    report = validate_exam(exam, {"pages": [{"page": 1, "text": "محتوى"}]})
    assert report["status"] == "pass"
    assert report["structural_score"] == 100
