
from pathlib import Path
from Bio import SeqIO
from .models import SequenceRecord

def validate_dna(sequence):
    cleaned = "".join(sequence.split()).upper()

    if not cleaned:
        raise ValueError("DNA sequence is empty")

    valid = set("ACGTN")
    bad = sorted(set(cleaned) - valid)

    if bad:
        raise ValueError(f"Invalid DNA symbols: {bad}")

    return cleaned

def read_fasta(path):
    file_path = Path(path)

    if not file_path.exists():
        raise FileNotFoundError(file_path)

    records = []

    for record in SeqIO.parse(str(file_path), "fasta"):
        sequence = validate_dna(str(record.seq))

        records.append(
            SequenceRecord(record.id, sequence)
        )

    if not records:
        raise ValueError("No FASTA records found")

    return records