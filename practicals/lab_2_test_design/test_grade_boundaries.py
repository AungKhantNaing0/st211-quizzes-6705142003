import pytest
from .grading import letter_grade

@pytest.mark.parametrize("score,grade", [
    (0, "F"), (59, "F"), (60, "C"), (69, "C"),
    (70, "B"), (79, "B"), (80, "A"), (100, "A"),
])
def test_grade_boundary(score, grade):
    assert letter_grade(score) == grade

@pytest.mark.parametrize("score", [-1, 101])
def test_invalid_score(score):
    with pytest.raises(ValueError):
        letter_grade(score)
