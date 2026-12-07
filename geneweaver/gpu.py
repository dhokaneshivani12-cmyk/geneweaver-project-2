
import numpy as np
from .models import MatchResult
from .parser import validate_dna

try:
    from numba import cuda
    NUMBA_AVAILABLE = True
except Exception:
    cuda = None
    NUMBA_AVAILABLE = False

def cuda_is_available():
    if not NUMBA_AVAILABLE:
        return False

    try:
        return bool(cuda.is_available())
    except Exception:
        return False

if NUMBA_AVAILABLE:

    @cuda.jit
    def mismatch_kernel(sequence, guide, counts):
        i = cuda.grid(1)

        if i < counts.size:
            total = 0

            for j in range(guide.size):
                if sequence[i + j] != guide[j]:
                    total += 1

            counts[i] = total

else:
    mismatch_kernel = None

def gpu_status():
    if cuda_is_available():
        return "CUDA available"

    return "CUDA unavailable - CPU mode"

def scan_record_gpu(record, guide, max_mismatches=3):

    if not cuda_is_available():
        raise RuntimeError("CUDA unavailable; use CPU")

    guide = validate_dna(guide)
    sequence = validate_dna(record.sequence)

    if not guide:
        raise ValueError("Guide cannot be empty")

    if max_mismatches < 0:
        raise ValueError("Maximum mismatches cannot be negative")

    n = len(sequence) - len(guide) + 1

    if n <= 0:
        return []

    seq = np.frombuffer(
        sequence.encode("ascii"), dtype=np.uint8
    )

    g = np.frombuffer(
        guide.encode("ascii"), dtype=np.uint8
    )

    out = cuda.to_device(np.zeros(n, dtype=np.int32))

    ds = cuda.to_device(seq)
    dg = cuda.to_device(g)

    threads = 128

    mismatch_kernel[
        (n + threads - 1) // threads, threads
    ](ds, dg, out)

    counts = out.copy_to_host()

    hits = []

    for start, count in enumerate(counts):

        if count <= max_mismatches:

            window = sequence[start:start + len(guide)]

            positions = tuple(
                i for i, (a, b)
                in enumerate(zip(guide, window))
                if a != b
            )

            hits.append(
                MatchResult(
                    record.record_id,
                    start,
                    window,
                    int(count),
                    positions
                )
            )

    return hits
def choose_engine(requested="auto"):
    if requested == "cpu":
        return "cpu"

    if requested == "gpu":
        if not cuda_is_available():
            raise RuntimeError("GPU requested but CUDA unavailable")
        return "gpu"

    if requested == "auto":
        return "gpu" if cuda_is_available() else "cpu"

    raise ValueError("Use auto, cpu or gpu")