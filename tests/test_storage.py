from gradebook.models import TraineeRecord
from gradebook.storage import save, load


def test_save_and_load_round_trip(tmp_path):
    records = [
        TraineeRecord("Althaf", 90, ["Python"]),
        TraineeRecord("Rahul", 75, ["Java"]),
        TraineeRecord("Anu", 60),
    ]

    file_path = tmp_path / "gradebook.json"

    save(records, str(file_path))
    loaded_records = load(str(file_path))

    assert len(loaded_records) == 3

    assert loaded_records[0].name == "Althaf"
    assert loaded_records[0].score == 90
    assert loaded_records[0].grade == "A"
    assert loaded_records[0].tags == ["Python"]

    assert loaded_records[1].name == "Rahul"
    assert loaded_records[1].grade == "B"

    assert loaded_records[2].name == "Anu"
    assert loaded_records[2].grade == "C"


def test_save_empty_records(tmp_path):
    file_path = tmp_path / "empty.json"

    save([], str(file_path))

    loaded_records = load(str(file_path))

    assert loaded_records == []