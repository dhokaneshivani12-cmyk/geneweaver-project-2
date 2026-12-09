
# GeneWeaver Dashboard

## 1. Introduction

The GeneWeaver Dashboard is a terminal-based interface used to display DNA sequence matching results.

It helps users view DNA records, matching sequences, exact matches, near matches and processing time.

## 2. Requirements

The following Python packages are required:

- Python
- Textual
- Biopython
- NumPy
- Numba
- Dask

## 3. How to Run the Dashboard

Follow these steps:

1. Open the GeneWeaver project folder in VS Code.
2. Activate the virtual environment.
3. Open the terminal.
4. Run the following command:

   python -m geneweaver.dashboard

5. The dashboard will display the DNA matching results.

To close the dashboard, press Ctrl + C.

## 4. Dashboard Features

- Displays total DNA records.
- Displays total matching sequences.
- Shows exact matches.
- Shows near matches.
- Displays matching positions.
- Shows elapsed processing time.
- Displays GPU availability.
- Provides CPU fallback when CUDA is unavailable.

## 5. GPU Requirements

GPU processing requires a compatible NVIDIA GPU, appropriate NVIDIA drivers and a working CUDA environment.

If CUDA is unavailable, GeneWeaver can use CPU processing instead.

CUDA execution has not been verified on this computer because a compatible NVIDIA GPU is unavailable.

## 6. Testing Checklist

- Dashboard launches successfully.
- DNA records are loaded successfully.
- Matching results are displayed.
- Exact and near matches are counted.
- Dask processing is tested.
- CPU fallback is available.
- GPU availability status is displayed.
- Error handling is implemented.

## 7. Conclusion

The GeneWeaver Dashboard provides a simple way to view DNA sequence matching results. It supports CPU processing and Dask-based execution, while also checking CUDA availability for GPU processing.
