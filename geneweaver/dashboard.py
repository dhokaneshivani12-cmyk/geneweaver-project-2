
from time import perf_counter

from textual.app import App, ComposeResult
from textual.widgets import Header, Footer, Static, DataTable

from .parser import read_fasta
from .scheduler import scan_with_scheduler
from .gpu import gpu_status

class GeneWeaverDashboard(App):

    def compose(self) -> ComposeResult:
        yield Header()
        yield Static(
            "Loading GeneWeaver analysis...",
            id="summary"
        )
        yield Static(
            "Demo input: data/sample.fasta | Close with Ctrl+C"
        )
        yield DataTable(id="results")
        yield Footer()

    def on_mount(self):
        table = self.query_one("#results", DataTable)

        table.add_columns(
            "Record ID",
            "Start Position",
            "Matched Sequence",
            "Mismatches",
            "Mismatch Positions"
        )

        try:
            started = perf_counter()

            records = read_fasta("data/sample.fasta")

            hits = scan_with_scheduler(
                records,
                "GACTGACT",
                max_mismatches=2,
                use_dask=True
            )

            elapsed = perf_counter() - started

            exact_count = sum(
                hit.mismatches == 0 for hit in hits
            )

            near_count = len(hits) - exact_count

            summary = (
                "GENEWEAVER DASHBOARD\n\n"
                f"Total DNA Records: {len(records)}\n"
                f"Total Matches: {len(hits)}\n"
                f"Exact Matches: {exact_count}\n"
                f"Near Matches: {near_count}\n"
                f"Elapsed Time: {elapsed:.4f} seconds\n"
                f"GPU Status: {gpu_status()}"
            )

            self.query_one("#summary", Static).update(summary)

            for hit in hits:
                table.add_row(
                    hit.record_id,
                    str(hit.start),
                    hit.matched_sequence,
                    str(hit.mismatches),
                    str(hit.mismatch_positions)
                )

        except Exception as exc:
            self.query_one("#summary", Static).update(
                f"Analysis failed: {exc}"
            )

def run_dashboard():
    GeneWeaverDashboard().run()

if __name__ == "__main__":
    run_dashboard()