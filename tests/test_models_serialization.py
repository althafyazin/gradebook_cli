from gradebook.models import TraineeRecord


def test_to_dict():
    trainee = TraineeRecord("Althaf", 90, ["Python"])

    result = trainee.to_dict()

    assert result == {
        "name": "Althaf",
        "score": 90,
        "tags": ["Python"],
    }


def test_from_dict():
    data = {
        "name": "Althaf",
        "score": 90,
        "tags": ["Python"],
    }

    trainee = TraineeRecord.from_dict(data)

    assert trainee.name == "Althaf"
    assert trainee.score == 90
    assert trainee.grade == "A"
    assert trainee.tags == ["Python"]


def test_from_dict_without_tags():
    data = {
        "name": "Rahul",
        "score": 75,
    }

    trainee = TraineeRecord.from_dict(data)

    assert trainee.tags == []