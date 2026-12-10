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


def test_exam_structure_passes_for_short_exam():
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


def test_cross_question_leakage_is_detected_even_with_invalid_question():
    exam = {"questions": [
        {"stem": "سؤال أول", "choices": ["ألف", "باء", "جيم", "دال"], "correct_index": 0, "difficulty": "medium", "bloom": "remember", "explanation": "x", "page_refs": [1]},
        {"stem": "سؤال ثان", "choices": ["ألف", "هاء", "واو", "زاي"], "correct_index": 9, "difficulty": "medium", "bloom": "remember", "explanation": "x", "page_refs": [1]},
        {"stem": "سؤال ثالث", "choices": ["باء", "طاء", "ياء", "كاف"], "correct_index": 0, "difficulty": "medium", "bloom": "remember", "explanation": "x", "page_refs": [1]},
    ]}
    report = validate_exam(exam, {"pages": [{"page": 1, "text": "محتوى"}]})
    assert any(x["code"] == "CROSS_QUESTION_ANSWER_LEAK" for x in report["issues"])
