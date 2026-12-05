
import streamlit as st
import pandas as pd
from time import perf_counter

from geneweaver.parser import read_fasta
from geneweaver.scheduler import scan_with_scheduler
from geneweaver.gpu import gpu_status

st.set_page_config(
    page_title="GeneWeaver Dashboard",
    page_icon="🧬",
    layout="wide"
)

st.title("🧬 GeneWeaver Dashboard")
st.caption("DNA Guide Sequence Matching System")

st.sidebar.header("Analysis Settings")

fasta_path = st.sidebar.text_input(
    "FASTA file path",
    value="data/sample.fasta"
)

guide = st.sidebar.text_input(
    "DNA Guide Sequence",
    value="GACTGACT"
).upper()

max_mismatches = st.sidebar.slider(
    "Maximum Mismatches",
    min_value=0,
    max_value=5,
    value=2
)

if st.sidebar.button("Run DNA Analysis", type="primary"):

    try:
        with st.spinner("Analyzing DNA sequences..."):

            started = perf_counter()

            records = read_fasta(fasta_path)

            hits = scan_with_scheduler(
                records,
                guide,
                max_mismatches=max_mismatches,
                use_dask=True
            )

            elapsed = perf_counter() - started

        exact_count = sum(
            hit.mismatches == 0 for hit in hits
        )

        near_count = len(hits) - exact_count

        st.success("DNA Analysis Completed!")

        col1, col2, col3, col4 = st.columns(4)

        col1.metric("DNA Records", len(records))
        col2.metric("Total Matches", len(hits))
        col3.metric("Exact Matches", exact_count)
        col4.metric("Near Matches", near_count)

        st.subheader("Processing Information")

        info1, info2 = st.columns(2)

        info1.metric("Elapsed Time", f"{elapsed:.4f} seconds")
        info2.metric("GPU Status", gpu_status())

        st.subheader("DNA Matching Results")

        if hits:
            results = [
                hit.to_dict()
                for hit in hits
            ]

            df = pd.DataFrame(results)

            st.dataframe(
                df,
                use_container_width=True,
                hide_index=True
            )
        else:
            st.info("No matching sequences found.")

    except Exception as exc:
        st.error(f"Analysis failed: {exc}")

else:
    st.info("Enter your analysis settings and click Run DNA Analysis.")

    st.subheader("About GeneWeaver")

    st.write(
        "GeneWeaver is a DNA guide sequence matching system "
        "that identifies exact and near matches in FASTA records."
    )

    st.write("Select your guide sequence and mismatch limit to begin.")