
from dataclasses import dataclass

@dataclass(frozen=True)
class SequenceRecord:
    record_id: str
    sequence: str

@dataclass(frozen=True)
class MatchResult:
    record_id: str
    start: int
    matched_sequence: str
    mismatches: int
    mismatch_positions: tuple[int, ...]

    def to_dict(self):
        return {
            "record_id": self.record_id,
            "start": self.start,
            "matched_sequence": self.matched_sequence,
            "mismatches": self.mismatches,
            "mismatch_positions": list(self.mismatch_positions)
        }