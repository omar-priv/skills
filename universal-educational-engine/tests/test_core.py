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


def _question(stem, choices, correct_index=0):
    return {
        "stem": stem,
        "choices": choices,
        "correct_index": correct_index,
        "difficulty": "medium",
        "bloom": "understand",
        "explanation": "تفسير مرتبط بالمصدر.",
        "page_refs": [1],
    }


def test_exam_structure_passes_for_short_exam():
    exam = {"title": "اختبار", "questions": [
        _question("ما المفهوم؟", ["أ", "ب", "ج", "د"])
    ]}
    report = validate_exam(exam, {"pages": [{"page": 1, "text": "محتوى"}]})
    assert report["status"] == "pass"
    assert report["structural_score"] == 100


def test_cross_question_leakage_detects_distractor_equal_to_other_answer():
    exam = {"title": "اختبار", "questions": [
        _question("سؤال أول", ["الإجابة الأولى", "خيار ب", "خيار ج", "خيار د"], 0),
        _question("سؤال ثان", ["الإجابة الثانية", "الإجابة الأولى", "خيار هـ", "خيار و"], 0),
    ]}
    report = validate_exam(exam, {"pages": [{"page": 1, "text": "محتوى"}]})
    assert any(x["code"] == "CROSS_QUESTION_ANSWER_LEAK" for x in report["issues"])


def test_same_correct_answer_is_not_mistaken_for_distractor_leak():
    exam = {"title": "اختبار", "questions": [
        _question("سؤال أول", ["الإجابة المشتركة", "خيار ب", "خيار ج", "خيار د"], 0),
        _question("سؤال ثان", ["الإجابة المشتركة", "خيار هـ", "خيار و", "خيار ز"], 0),
    ]}
    report = validate_exam(exam, {"pages": [{"page": 1, "text": "محتوى"}]})
    assert not any(x["code"] == "CROSS_QUESTION_ANSWER_LEAK" for x in report["issues"])


def test_invalid_question_shapes_fail_without_crashing():
    report = validate_exam({"title": "اختبار", "questions": [None, "bad", {}]})
    assert report["status"] == "fail"
    assert any(x["code"] == "INVALID_QUESTION" for x in report["issues"])


def test_invalid_exam_root_fails_without_crashing():
    assert validate_exam([], None)["status"] == "fail"
