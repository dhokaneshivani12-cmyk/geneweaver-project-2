
from .matcher import scan_record

def sort_hits(hits):
    return sorted(
        hits,
        key=lambda h: (
            h.mismatches,
            h.record_id,
            h.start
        )
    )

def scan_with_scheduler(
    records,
    guide,
    max_mismatches=3,
    use_dask=True
):
    if use_dask:
        try:
            from dask import compute, delayed

            jobs = [
                delayed(scan_record)(
                    record, guide, max_mismatches
                )
                for record in records
            ]

            groups = compute(*jobs, scheduler="threads")

            hits = [
                hit
                for group in groups
                for hit in group
            ]

            return sort_hits(hits)

        except ImportError:
            pass

    hits = [
        hit
        for record in records
        for hit in scan_record(
            record, guide, max_mismatches
        )
    ]

    return sort_hits(hits)