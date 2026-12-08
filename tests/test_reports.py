from gradebook.models import TraineeRecord
from gradebook.reports import list_records, summarise


def test_list_records_sorted():
    records = [
        TraineeRecord("Althaf", 75),
        TraineeRecord("Rahul", 90),
        TraineeRecord("Anu", 60),
    ]

    result = list_records(records)

    assert [record.score for record in result] == [90, 75, 60]


def test_list_records_passing_only():
    records = [
        TraineeRecord("Althaf", 75),
        TraineeRecord("Rahul", 30),
        TraineeRecord("Anu", 90),
    ]

    result = list_records(records, passing_only=True)

    assert [record.name for record in result] == ["Anu", "Althaf"]


def test_summarise():
    records = [
        TraineeRecord("Althaf", 90),
        TraineeRecord("Rahul", 75),
        TraineeRecord("Anu", 60),
    ]

    result = summarise(records)

    assert result["count"] == 3
    assert result["mean"] == 75
    assert result["min"] == 60
    assert result["max"] == 90
    assert result["grades"] == {"A": 1, "B": 1, "C": 1}


def test_summarise_empty_records():
    result = summarise([])

    assert result["count"] == 0
    assert result["grades"] == {}