import io
import pandas as pd


def summarize_csv_bytes(b: bytes) -> dict:
    """Parse CSV bytes and return a small summary: row_count, columns, numeric_summaries."""
    if not b:
        return {"row_count": 0, "columns": [], "numeric": {}}
    s = io.BytesIO(b)
    df = pd.read_csv(s)
    numeric = {}
    for c in df.select_dtypes(include='number').columns:
        numeric[c] = {
            "sum": float(df[c].sum()),
            "mean": float(df[c].mean()),
            "min": float(df[c].min()),
            "max": float(df[c].max()),
        }
    return {"row_count": int(len(df)), "columns": df.columns.tolist(), "numeric": numeric}
