from dataclasses import dataclass, field
from typing import Any

from gradebook.errors import ScoreRangeError


@dataclass
class TraineeRecord:
    name: str
    score: int
    grade: str = field(init=False)
    tags: list[str] = field(default_factory=list)

    def __post_init__(self) -> None:
        if not 0 <= self.score <= 100:
            raise ScoreRangeError(self.score)

        if self.score >= 90:
            self.grade = "A"
        elif self.score >= 75:
            self.grade = "B"
        elif self.score >= 60:
            self.grade = "C"
        elif self.score >= 40:
            self.grade = "D"
        else:
            self.grade = "F"

    def to_dict(self) -> dict[str, Any]:
        return {
            "name": self.name,
            "score": self.score,
            "tags": self.tags,
        }

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> "TraineeRecord":
        return cls(
            name=data["name"],
            score=data["score"],
            tags=data.get("tags", []),
        )