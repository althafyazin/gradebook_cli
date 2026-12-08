
import logging
from pathlib import Path

from gradebook.models import TraineeRecord
from gradebook.errors import RecordFormatError, ScoreRangeError


logger = logging.getLogger(__name__)


def parse_line(text: str) -> TraineeRecord:
    try:
        text = text.strip()

        name, score = text.split(",")

        name = name.strip()
        score = score.strip()

        if not name:
            raise ValueError("Name cannot be empty")

        return TraineeRecord(name, int(score))

    except ValueError as error:
        raise RecordFormatError(
            f"Invalid trainee record: {text}"
        ) from error


def load_file(path: str) -> list[TraineeRecord]:
    records: list[TraineeRecord] = []

    file_path = Path(path)

    with file_path.open("r", encoding="utf-8") as file:
        for line_number, line in enumerate(file, start=1):

            if not line.strip():
                continue

            try:
                trainee = parse_line(line)
                records.append(trainee)

            except (RecordFormatError, ScoreRangeError) as error:
                logger.warning(
                    "Skipping invalid record at line %d: %s",
                    line_number,
                    error,
                )

    return records
