import pandas as pd
from typing import Optional, Dict, Any

# simple in-process state for demo; fine for local dev
_DF: Optional[pd.DataFrame] = None
_PATH: Optional[str] = None


def csv_load(path: str) -> Dict[str, Any]:
    """Load a CSV file from `path`. Returns basic info about rows/columns."""
    global _DF, _PATH
    _DF = pd.read_csv(path)  # NOTE: read_csv is all lowercase
    _PATH = path
    return {
        "status": "success",
        "message": f"Loaded {path}",
        "rows": len(_DF),
        "columns": list(_DF.columns),
    }


def csv_columns() -> Dict[str, Any]:
    """Return the list of column names for the currently loaded CSV."""
    if _DF is None:
        return {"status": "error", "message": "No CSV loaded yet."}
    df = _DF  # help the type checker: df is non-None here
    return {"status": "success", "columns": list(df.columns)}


def csv_summary() -> Dict[str, Any]:
    """Return basic info (rows, columns, first 3 records) for the loaded CSV."""
    if _DF is None:
        return {"status": "error", "message": "No CSV loaded yet."}
    df = _DF
    return {
        "status": "success",
        "rows": len(df),
        "columns": list(df.columns),
        "sample": df.head(3).to_dict(orient="records"),
        "path": _PATH,
    }


def csv_mean(column: str) -> Dict[str, Any]:
    """Compute the mean of a numeric column in the loaded CSV."""
    if _DF is None:
        return {"status": "error", "message": "No CSV loaded yet."}
    df = _DF
    if column not in df.columns:
        return {"status": "error", "message": f"Column '{column}' not found."}
    return {"status": "success", "column": column, "mean": float(df[column].mean())}
