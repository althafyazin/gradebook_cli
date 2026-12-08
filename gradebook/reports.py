from collections import Counter
from statistics import mean

from gradebook.models import TraineeRecord

def list_records(records:list[TraineeRecord],passing_only:bool =False)->list[TraineeRecord]:
    
    if passing_only:
        records=[record for record in records if record.grade!="F"]
    
    return sorted(records,key=lambda record:record.score,reverse=True)

def summarise(records:list[TraineeRecord])->dict:
    grades=Counter(record.grade for record in records)
    if not records:
        return{
            "count": 0,
            "mean": 0,
            "min": None,
            "max": None,
            "grades": {},
        }
    scores = [record.score for record in records]

    return {
        "count": len(records),
        "mean": mean(scores),
        "min": min(scores),
        "max": max(scores),
        "grades": dict(grades),
    }
