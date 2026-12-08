
import pytest

from gradebook.parsing import parse_line
from gradebook.models import TraineeRecord
from gradebook.errors import RecordFormatError, ScoreRangeError


def test_valid_record():
    trainee = parse_line("Althaf,90")

    assert isinstance(trainee, TraineeRecord)
    assert trainee.name == "Althaf"
    assert trainee.score == 90


def test_record_with_spaces():
    trainee = parse_line(" Althaf , 90 ")

    assert trainee.name == "Althaf"
    assert trainee.score == 90


@pytest.mark.parametrize(
    "text",
    [
        "Althaf",
        "Althaf,abc",
        "Althaf,90,Python",
        ",90",
    ],
)
def test_invalid_record_format(text):
    with pytest.raises(RecordFormatError) as exc_info:
        parse_line(text)

    assert exc_info.value.__cause__ is not None


def test_score_out_of_range():
    with pytest.raises(ScoreRangeError):
        parse_line("Althaf,150")


#this part is for load_file

from gradebook.parsing import load_file


def test_load_file_skips_invalid_records(tmp_path):
    file_path = tmp_path / "trainees.txt"

    file_path.write_text(
        "Althaf,90\n"
        "Rahul,75\n"
        "InvalidRecord\n"
        "John,150\n"
        "Maya,60\n",
        encoding="utf-8",
    )

    records = load_file(str(file_path))

    assert len(records) == 3
    assert [record.name for record in records] == [
        "Althaf",
        "Rahul",
        "Maya",
    ]


def test_load_file_empty_file(tmp_path):
    file_path = tmp_path / "empty.txt"
    file_path.write_text("", encoding="utf-8")

    records = load_file(str(file_path))

    assert records == []


def test_load_file_skips_blank_lines(tmp_path):
    file_path = tmp_path / "trainees.txt"

    file_path.write_text(
        "Althaf,90\n"
        "\n"
        "   \n"
        "Rahul,75\n",
        encoding="utf-8",
    )

    records = load_file(str(file_path))

    assert len(records) == 2
    assert records[0].name == "Althaf"
    assert records[1].name == "Rahul"
