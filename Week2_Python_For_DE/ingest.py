import json
import logging
import re
import sys
from pathlib import Path

import pandas as pd


logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s",
)


def clean_column_names(df: pd.DataFrame) -> pd.DataFrame:
    names = (
        pd.Index(df.columns)
        .str.strip()
        .str.lower()
        .map(lambda name: re.sub(r"[^a-z0-9]+", "_", name).strip("_"))
    )
    if names.duplicated().any():
        duplicates = names[names.duplicated()].unique().tolist()
        raise ValueError(f"Column names are not unique after cleaning: {duplicates}")
    df.columns = names
    return df


def ingest(input_path: str | Path, output_path: str | Path) -> pd.DataFrame:
    logging.info("Reading %s", input_path)
    df = pd.read_csv(input_path)
    logging.info("Loaded %s rows and %s columns", len(df), len(df.columns))

    df = clean_column_names(df)
    logging.info("Cleaned column names: %s", list(df.columns))

    before = len(df)
    df = df.drop_duplicates()
    logging.info("Removed %s duplicate rows", before - len(df))

    id_columns = [column for column in df.columns if column == "id" or column.endswith("_id")]
    if not id_columns:
        raise ValueError("No ID column found; expected a column named 'id' or ending in '_id'")
    id_column = id_columns[0]
    before = len(df)
    df = df.dropna(subset=[id_column]).copy()
    logging.info("Dropped %s rows missing %s", before - len(df), id_column)
    df[id_column] = df[id_column].astype("int64")

    for column in df.columns:
        if column == id_column or not df[column].isna().any():
            continue
        if "date" in column:
            df[column] = df[column].fillna("1970-01-01")
        elif pd.api.types.is_numeric_dtype(df[column]):
            df[column] = df[column].fillna(0)
        else:
            df[column] = df[column].fillna("unknown")
        logging.info("Filled missing values in %s", column)

    for column in df.columns:
        if "date" in column:
            df[column] = pd.to_datetime(df[column], errors="raise")
        elif column != id_column and pd.api.types.is_numeric_dtype(df[column]):
            df[column] = df[column].astype(float)
        elif "amount" in column or "price" in column:
            df[column] = pd.to_numeric(df[column], errors="raise").astype(float)
    logging.info("Converted date and numeric column types")

    amount_columns = [
        column for column in df.columns if "amount" in column or "price" in column
    ]
    for column in amount_columns:
        if (df[column] < 0).any():
            raise ValueError(f"Negative values found in column '{column}'")
    logging.info("Validation passed: no negative amounts")

    logging.info("Cleaned DataFrame info:")
    df.info()
    logging.info("First five cleaned rows:")
    print(df.head())

    df.to_parquet(output_path, index=False)
    logging.info("Saved %s rows to %s", len(df), output_path)
    return df


def main() -> int:
    try:
        with Path("config.json").open(encoding="utf-8") as config_file:
            config = json.load(config_file)
        input_path = config["input"]
        output_path = config["output"]
        ingest(input_path, output_path)
    except FileNotFoundError as error:
        logging.error("File not found: %s", error.filename or error)
        return 1
    except (KeyError, json.JSONDecodeError) as error:
        logging.error("Invalid config.json: %s", error)
        return 1
    except ValueError as error:
        logging.error("Ingestion failed: %s", error)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
