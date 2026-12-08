class GradebookError(Exception):
    pass
class RecordFormatError(GradebookError):
    pass

class ScoreRangeError(GradebookError):
    def __init__(self,payload:int)-> None:
        self.payload=payload
        super().__init__(f"score must be 0-100, got {payload}")