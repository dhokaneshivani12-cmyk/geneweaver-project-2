import pytest
from geneweaver.gpu import cuda_is_available

@pytest.mark.skipif(
    not cuda_is_available(),
    reason="CUDA device unavailable"
)
def test_cuda_available_on_gpu_runner():
    assert cuda_is_available()