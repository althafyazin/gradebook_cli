
import pytest
from gradebook.errors import (
    GradebookError,
    RecordFormatError,
    ScoreRangeError,
)
from gradebook.models import TraineeRecord


def test_record_format_error_inheritance():
    assert issubclass(RecordFormatError, GradebookError)


def test_score_range_error_inheritance():
    assert issubclass(ScoreRangeError, GradebookError)


def test_score_range_error_payload():
    error = ScoreRangeError(150)

    assert error.payload == 150


def test_score_range_error_message():
    error = ScoreRangeError(150)

    assert str(error) == "score must be 0-100, got 150"

#this section is for models.py testing

def test_object_created_succesfully():
    t=TraineeRecord("Althaf",90,)
    t.tags.append("Python")
    assert isinstance(t,TraineeRecord)==True
    assert t.name == "Althaf"
    assert t.score == 90

# def test_invalid_score():
#     with pytest.raises(ScoreRangeError):
#         TraineeRecord("althaf",150)

#     with pytest.raises(ScoreRangeError):
#       TraineeRecord("althaf",-10)

@pytest.mark.parametrize("score",[150,-10])
def test_invalid_scores(score):
    with pytest.raises(ScoreRangeError):
        TraineeRecord("althaf",score)


@pytest.mark.parametrize("score,expected_grade",[(90,'A'),(75,'B'),(60,'C'),(40,'D')])
def test_correct_grade(score,expected_grade):
    t=TraineeRecord("althaf",score)
    assert t.grade==expected_grade

def test__tag():
    t=TraineeRecord("Althaf",90)
    assert t.tags==[]

    t2=TraineeRecord("bigil",40)
    t2.tags.append("football")

    assert t.tags==[]
    assert t2.tags==["football"]




