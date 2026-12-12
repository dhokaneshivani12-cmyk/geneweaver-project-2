
import importlib.util
import pytest

from geneweaver.models import SequenceRecord
from geneweaver.scheduler import scan_with_scheduler

def test_cpu_fallback():
    records = [
        SequenceRecord("r1", "AACCGGTT")
    ]

    result = scan_with_scheduler(
        records, "CCGG", use_dask=False
    )

    assert isinstance(result, list)

@pytest.mark.skipif(
    importlib.util.find_spec("dask") is None,
    reason="Dask missing"
)
def test_dask_parity():
    records = [
        SequenceRecord("r1", "AACCGGTT")
    ]

    cpu_result = scan_with_scheduler(
        records, "CCGG", use_dask=False
    )

    dask_result = scan_with_scheduler(
        records, "CCGG", use_dask=True
    )

    assert cpu_result == dask_result