# Clean Parquet ingestion
Reads `orders.csv`, cleans column names, duplicates, nulls and data types, and rejects negative amount or price values.
The ID column must be named `id` or end in `_id`; missing IDs are dropped and other nulls receive type-aware defaults.
Set the input and output paths in `config.json` before running the script.
Install dependencies with `pip install pandas pyarrow`, then run `python ingest.py`.
