# Databricks notebook source
# /// script
# [tool.databricks.environment]
# environment_version = "6"
# ///
# MAGIC %md
# MAGIC # Python for Data Engineers
# MAGIC *The basics you need on day one*
# MAGIC
# MAGIC Intern Onboarding · Week 2
# MAGIC
# MAGIC This notebook has the **same code as the slides**, in the same order. Run each cell with **Shift + Enter**.
# MAGIC
# MAGIC 👉 Run the **Setup** cell first. It creates the practice files (`orders.csv`, `customers.csv`, ...) from the Databricks sample tables.

# COMMAND ----------

# MAGIC %md
# MAGIC ## ⚙️ Setup (run first)

# COMMAND ----------

# MAGIC %md
# MAGIC 👉 **What this code does**
# MAGIC
# MAGIC *(Setup — run this once before the session starts)*
# MAGIC - `import` loads the libraries we need: `os` (folders/files), `json`, `pandas` (tables)
# MAGIC - `os.makedirs` creates the folder `/tmp/data/raw`, `os.chdir` moves us **into** it — so we can just write `"orders.csv"`
# MAGIC - `spark.sql(...)` reads the Databricks **sample tables** with SQL, `.toPandas()` turns the result into a pandas table
# MAGIC - We add some **missing values** and **duplicate rows** on purpose, so we have messy data to clean later
# MAGIC - `.to_csv(...)` saves them as `orders.csv`, `customers.csv` and `big.csv` (300,000 rows)
# MAGIC - `json.dump` writes a small `config.json` file
# MAGIC - The last line prints the list of files created

# COMMAND ----------

import os
import json
import pandas as pd

# Work inside one folder, so short names like "orders.csv" just work
os.makedirs("/tmp/data/raw", exist_ok=True)
os.chdir("/tmp/data/raw")

# orders.csv  -> from samples.tpch.orders
orders_src = spark.sql("""
    SELECT o_orderkey AS id, o_custkey AS customer_id, o_totalprice AS amount,
           o_orderdate AS order_date, o_orderstatus AS status
    FROM samples.tpch.orders
    WHERE o_custkey <= 500
""").toPandas()

# add a little mess (missing values + duplicate rows) so we can practise cleaning
orders_src.loc[[3, 10, 25], "amount"] = None
orders_src = pd.concat([orders_src, orders_src.head(5)])
orders_src.to_csv("orders.csv", index=False)

# customers.csv -> from samples.tpch.customer + nation (we use the country name as "city")
spark.sql("""
    SELECT c.c_custkey AS customer_id, c.c_name AS name, n.n_name AS city
    FROM samples.tpch.customer c JOIN samples.tpch.nation n ON c.c_nationkey = n.n_nationkey
    WHERE c.c_custkey <= 500
""").toPandas().to_csv("customers.csv", index=False)

# big.csv -> 300,000 rows of orders
spark.sql("""
    SELECT o_orderkey AS id, o_custkey AS customer_id, o_totalprice AS amount
    FROM samples.tpch.orders LIMIT 300000
""").toPandas().to_csv("big.csv", index=False)

# config.json
with open("config.json", "w") as f:
    json.dump({"input": "orders.csv", "output": "orders_clean.parquet"}, f, indent=2)

print("Files ready:", sorted(os.listdir(".")))

# COMMAND ----------

# MAGIC %md
# MAGIC ---
# MAGIC ## Why Python for data engineering?
# MAGIC - Easy to read and write
# MAGIC - Huge set of data libraries (pandas, requests, PySpark)
# MAGIC - Used everywhere: Databricks, Airflow, cloud tools
# MAGIC
# MAGIC **Source → Python → Clean data → Data lake**

# COMMAND ----------

# MAGIC %md
# MAGIC ---
# MAGIC ## Data types
# MAGIC | Type | Example |
# MAGIC |---|---|
# MAGIC | `int` | `42` |
# MAGIC | `float` | `99.5` |
# MAGIC | `str` | `"Pune"` |
# MAGIC | `bool` | `True` |
# MAGIC | `None` | no value (like SQL NULL) |

# COMMAND ----------

# MAGIC %md
# MAGIC 👉 **What this code does**
# MAGIC
# MAGIC - `"99.5"` in quotes is **text** (`str`) — you can't do maths with it
# MAGIC - `float(...)` converts it into a **decimal number**
# MAGIC - `=` stores the result in a variable called `price`

# COMMAND ----------

price = float("99.5")   # text -> number

# COMMAND ----------

# MAGIC %md
# MAGIC 👉 **What this code does**
# MAGIC
# MAGIC - `print(...)` shows values on the screen
# MAGIC - `type(...)` tells us what kind of value it is → we expect `float`

# COMMAND ----------

print(price, type(price))

# COMMAND ----------

# MAGIC %md
# MAGIC ---
# MAGIC ## Lists & dictionaries
# MAGIC A **dict = one row** of a table / one JSON object.

# COMMAND ----------

# MAGIC %md
# MAGIC 👉 **What this code does**
# MAGIC
# MAGIC - Square brackets `[ ]` create a **list** — many values in order
# MAGIC - `cities[0]` gets the **first** item — Python starts counting at **0**, not 1
# MAGIC - In a notebook, the last line's value is shown automatically → `'Pune'`

# COMMAND ----------

cities = ["Pune", "Delhi", "Mumbai"]
cities[0]            # "Pune"

# COMMAND ----------

# MAGIC %md
# MAGIC 👉 **What this code does**
# MAGIC
# MAGIC - Curly brackets `{ }` create a **dictionary** — `key: value` pairs
# MAGIC - This one is like **one row** of an orders table: id = 1, amount = 250
# MAGIC - `order["amount"]` gets the value by its key → `250`

# COMMAND ----------

order = {"id": 1, "amount": 250}
order["amount"]      # 250

# COMMAND ----------

# MAGIC %md
# MAGIC ---
# MAGIC ## Loops & conditions

# COMMAND ----------

# MAGIC %md
# MAGIC 👉 **What this code does**
# MAGIC
# MAGIC - `for amount in [...]` takes each number from the list **one by one** and puts it in `amount`
# MAGIC - `if amount > 1000:` checks a condition → print `high`
# MAGIC - `else:` runs when the condition is false → print `normal`
# MAGIC - The **indentation** (spaces at the start) shows which lines belong inside the loop / if
# MAGIC - Expected output: `normal`, `normal`, `high`

# COMMAND ----------

for amount in [50, 450, 5000]:
    if amount > 1000:
        print("high")
    else:
        print("normal")

# COMMAND ----------

# MAGIC %md
# MAGIC ---
# MAGIC ## Functions & list comprehensions
# MAGIC Write once, reuse everywhere.

# COMMAND ----------

# MAGIC %md
# MAGIC 👉 **What this code does**
# MAGIC
# MAGIC - `def add_tax(amount):` creates a **function** named `add_tax` that takes one input, `amount`
# MAGIC - `return amount * 1.18` sends back the amount + 18% tax
# MAGIC - The last line is a **list comprehension**: "give me each `a` from the list, **only if** `a > 100`"
# MAGIC - Nothing is printed yet — we just create things here

# COMMAND ----------

def add_tax(amount):
    return amount * 1.18

big = [a for a in [50, 450, 5000] if a > 100]

# COMMAND ----------

# MAGIC %md
# MAGIC 👉 **What this code does**
# MAGIC
# MAGIC - Call the function with 100 → `118.0`
# MAGIC - Print the list from the comprehension → `[450, 5000]`

# COMMAND ----------

print(add_tax(100))
print(big)

# COMMAND ----------

# MAGIC %md
# MAGIC ---
# MAGIC # 📁 Handling files

# COMMAND ----------

# MAGIC %md
# MAGIC ## File formats at a glance
# MAGIC | Format | Looks like | Use |
# MAGIC |---|---|---|
# MAGIC | CSV | rows of comma-separated text | simple tables, exports |
# MAGIC | JSON | `{"id": 1, "city": "Pune"}` | APIs, nested data |
# MAGIC | Parquet | binary, column by column | data lakes: small, fast, keeps types |

# COMMAND ----------

# MAGIC %md
# MAGIC ---
# MAGIC ## File paths — `pathlib` & `os`

# COMMAND ----------

# MAGIC %md
# MAGIC 👉 **What this code does**
# MAGIC
# MAGIC - `from pathlib import Path` loads the `Path` tool for working with file locations
# MAGIC - `Path("/tmp/data/raw")` → a **folder** path
# MAGIC - `folder / "orders.csv"` → the `/` **joins** folder + file name into a full path
# MAGIC - `file.exists()` checks if the file is really there → `True` (setup created it)

# COMMAND ----------

from pathlib import Path
folder = Path("/tmp/data/raw")
file = folder / "orders.csv"     # join paths
file.exists()                    # True / False

# COMMAND ----------

# MAGIC %md
# MAGIC 👉 **What this code does**
# MAGIC
# MAGIC - `.suffix` gives the file **extension** → `'.csv'`
# MAGIC - Other useful ones: `file.name` (`orders.csv`), `file.parent` (the folder)

# COMMAND ----------

file.suffix                      # ".csv"

# COMMAND ----------

# MAGIC %md
# MAGIC ---
# MAGIC ## Opening files safely — `with open()`
# MAGIC `with` closes the file for you, even if something fails.

# COMMAND ----------

# MAGIC %md
# MAGIC 👉 **What this code does**
# MAGIC
# MAGIC - `open("notes.txt", "w")` opens a text file for **writing** (creates it if missing)
# MAGIC - `with ... as f:` gives us the file as `f` and **closes it automatically** at the end
# MAGIC - `f.write("hello\n")` writes one line (`\n` = new line)
# MAGIC - The second block opens the same file for **reading** and prints each line → `hello`

# COMMAND ----------

with open("notes.txt", "w") as f:    # "w" write, "a" append, "r" read
    f.write("hello\n")

with open("notes.txt") as f:
    for line in f:
        print(line)

# COMMAND ----------

# MAGIC %md
# MAGIC ---
# MAGIC ## CSV & JSON in Python
# MAGIC
# MAGIC ### 🐼 What is pandas?
# MAGIC **pandas** is the most popular Python library for working with **tables** (rows and columns) — like Excel, but in code.
# MAGIC
# MAGIC It lets you:
# MAGIC - **read and write files** — CSV, JSON, Parquet, Excel
# MAGIC - **look at** your data — first rows, column types, counts
# MAGIC - **filter and select** — like SQL `WHERE` and `SELECT`
# MAGIC - **clean** data — missing values, duplicates, wrong types
# MAGIC - **join** tables and **group by** — like SQL `JOIN` and `GROUP BY`
# MAGIC
# MAGIC We load it with `import pandas as pd` (already done in Setup). A table in pandas is called a **DataFrame** — we usually name it `df`.
# MAGIC
# MAGIC Everything read from CSV starts as **text** — check your types.

# COMMAND ----------

# MAGIC %md
# MAGIC 👉 **What this code does**
# MAGIC
# MAGIC - `pd.read_csv(...)` reads the CSV file into a pandas table (**DataFrame**) called `df`
# MAGIC - `df.to_csv("clean.csv", index=False)` saves it as a new CSV — `index=False` means "don't add an extra row-number column"
# MAGIC - `json.load(f)` reads the JSON file and turns it into a Python **dictionary** called `config`

# COMMAND ----------

df = pd.read_csv("orders.csv")
df.to_csv("clean.csv", index=False)

import json
with open("config.json") as f:
    config = json.load(f)        # JSON -> dict

# COMMAND ----------

# MAGIC %md
# MAGIC 👉 **What this code does**
# MAGIC
# MAGIC - Show the dictionary we read from `config.json`
# MAGIC - `df.head()` shows the **first 5 rows** of the table — always the first thing to check

# COMMAND ----------

print(config)
df.head()

# COMMAND ----------

# MAGIC %md
# MAGIC ---
# MAGIC ## Parquet & big files
# MAGIC - Parquet: compressed, keeps types, read only the columns you need
# MAGIC - Too big for memory? Read in **chunks**, or use **Spark**

# COMMAND ----------

# MAGIC %md
# MAGIC 👉 **What this code does**
# MAGIC
# MAGIC - `df.to_parquet(...)` saves the table as a **Parquet** file (smaller, keeps data types)
# MAGIC - `pd.read_parquet(..., columns=[...])` reads it back — but **only the columns we ask for** (`id`, `amount`) → faster

# COMMAND ----------

df.to_parquet("orders.parquet")
pd.read_parquet("orders.parquet", columns=["id", "amount"])

# COMMAND ----------

# MAGIC %md
# MAGIC 👉 **What this code does**
# MAGIC
# MAGIC - `big.csv` has 300,000 rows. Instead of loading it all at once…
# MAGIC - `chunksize=100_000` reads it **100,000 rows at a time**
# MAGIC - Each piece is called `chunk`; we print how many rows it has
# MAGIC - Expected output: `100000` three times

# COMMAND ----------

for chunk in pd.read_csv("big.csv", chunksize=100_000):
    print(len(chunk))            # process piece by piece

# COMMAND ----------

# MAGIC %md
# MAGIC ---
# MAGIC ## Pandas — a table in Python
# MAGIC A **DataFrame** (`df`) is a table: **rows** are records (one order each), **columns** are fields (`id`, `amount`, ...).
# MAGIC Below: look at the data, filter rows, and pick columns.

# COMMAND ----------

# MAGIC %md
# MAGIC 👉 **What this code does**
# MAGIC
# MAGIC - Load pandas (as `pd`) and read `orders.csv` into `df`
# MAGIC - `df.head()` → the first 5 rows, so we can see the columns: `id`, `customer_id`, `amount`, `order_date`, `status`

# COMMAND ----------

import pandas as pd
df = pd.read_csv("orders.csv")
df.head()                        # first rows

# COMMAND ----------

# MAGIC %md
# MAGIC 👉 **What this code does**
# MAGIC
# MAGIC **Filtering rows** (like SQL `WHERE`)
# MAGIC - `df["amount"] > 100` checks every row → True / False
# MAGIC - `df[ ... ]` keeps only the rows where it is **True**

# COMMAND ----------

df[df["amount"] > 100]           # filter

# COMMAND ----------

# MAGIC %md
# MAGIC 👉 **What this code does**
# MAGIC
# MAGIC **Selecting columns** (like SQL `SELECT id, amount`)
# MAGIC - Put a **list** of column names inside the brackets → note the **double** `[[ ]]`

# COMMAND ----------

df[["id", "amount"]]             # select columns

# COMMAND ----------

# MAGIC %md
# MAGIC ---
# MAGIC ## Cleaning data

# COMMAND ----------

# MAGIC %md
# MAGIC 👉 **What this code does**
# MAGIC
# MAGIC - `dropna()` **removes** every row that has a missing value (shown as `NaN`)
# MAGIC - Compare the row count at the bottom with the full table — 3 rows fewer

# COMMAND ----------

df.dropna()                      # remove missing values

# COMMAND ----------

# MAGIC %md
# MAGIC 👉 **What this code does**
# MAGIC
# MAGIC - `fillna(0)` **keeps** the rows but **replaces** missing values with `0`
# MAGIC - Drop or fill? Depends on the business meaning — think before deleting data

# COMMAND ----------

df.fillna(0)                     # fill missing values

# COMMAND ----------

# MAGIC %md
# MAGIC 👉 **What this code does**
# MAGIC
# MAGIC - `drop_duplicates()` removes rows that are **exact copies** of another row
# MAGIC - Our setup added 5 duplicate rows — they disappear here

# COMMAND ----------

df.drop_duplicates()             # remove duplicates

# COMMAND ----------

# MAGIC %md
# MAGIC 👉 **What this code does**
# MAGIC
# MAGIC - `df["amount"]` picks **one column**
# MAGIC - `.astype(float)` changes its **data type** to decimal number
# MAGIC - Useful when numbers arrive as text from a CSV

# COMMAND ----------

df["amount"].astype(float)       # change type

# COMMAND ----------

# MAGIC %md
# MAGIC ---
# MAGIC ## Joins & group by

# COMMAND ----------

# MAGIC %md
# MAGIC 👉 **What this code does**
# MAGIC
# MAGIC **Prep:** read our two files into two tables — `orders` and `customers`.
# MAGIC Both have a `customer_id` column, so we can join them.

# COMMAND ----------

# prep: load the two tables we want to join
orders = pd.read_csv("orders.csv")
customers = pd.read_csv("customers.csv")

# COMMAND ----------

# MAGIC %md
# MAGIC 👉 **What this code does**
# MAGIC
# MAGIC - `orders.merge(customers, on="customer_id")` → **join** the two tables where `customer_id` matches (like SQL `JOIN`)
# MAGIC - `.groupby("city")["amount"].sum()` → **total amount per city** (like SQL `GROUP BY`)
# MAGIC - (Our "city" column holds the country name from the sample data)

# COMMAND ----------

df = orders.merge(customers, on="customer_id")
df.groupby("city")["amount"].sum()

# COMMAND ----------

# MAGIC %md
# MAGIC ---
# MAGIC ## Calling an API
# MAGIC - **GET** = read, **POST** = send
# MAGIC - **200** OK · **404** not found · **500** server error
# MAGIC
# MAGIC 💡 Always set a `timeout`. Never put passwords in code.

# COMMAND ----------

# MAGIC %md
# MAGIC 👉 **What this code does**
# MAGIC
# MAGIC **Prep:** store the API address in a variable `url`.
# MAGIC This free API gives the current **USD → INR** exchange rate. Open the link in a browser to see the JSON it returns.

# COMMAND ----------

# prep: a free currency-rate API
url = "https://api.frankfurter.app/latest?from=USD&to=INR"

# COMMAND ----------

# MAGIC %md
# MAGIC 👉 **What this code does**
# MAGIC
# MAGIC - `import requests` loads the library for calling APIs
# MAGIC - `requests.get(url, timeout=10)` sends a **GET** request — wait max **10 seconds**
# MAGIC - The answer is stored in `r`
# MAGIC - `r.json()` turns the JSON answer into a Python **dictionary** called `data`

# COMMAND ----------

import requests
r = requests.get(url, timeout=10)
data = r.json()

# COMMAND ----------

# MAGIC %md
# MAGIC 👉 **What this code does**
# MAGIC
# MAGIC - `r.status_code` → `200` means OK ✅
# MAGIC - `data` → the rate, e.g. `{'rates': {'INR': 95.2}}` — get it with `data["rates"]["INR"]`

# COMMAND ----------

print(r.status_code)
print(data)

# COMMAND ----------

# MAGIC %md
# MAGIC ---
# MAGIC ## Errors & logging
# MAGIC - `try/except` = don't crash, handle it
# MAGIC - `logging` = print with time + level (INFO / WARNING / ERROR)
# MAGIC
# MAGIC ### 📝 What is logging?
# MAGIC **logging** is Python's built-in library for **recording what your program is doing**. It's like `print`, but better for real pipelines:
# MAGIC - every message gets a **time** and a **level**
# MAGIC - you can choose which levels to show (e.g. hide DEBUG in production)
# MAGIC - messages can be saved to a **file** or sent to monitoring tools
# MAGIC
# MAGIC | Level | Use for |
# MAGIC |---|---|
# MAGIC | `DEBUG` | extra detail while developing |
# MAGIC | `INFO` | normal progress — "Read 5000 rows" |
# MAGIC | `WARNING` | something odd, but we continue |
# MAGIC | `ERROR` | something failed |
# MAGIC
# MAGIC Pipelines often run at night with nobody watching — **logs are how you find out what happened.**
# MAGIC
# MAGIC `logging.basicConfig(...)` sets it up once: which level to show and the message format (time - level - message).

# COMMAND ----------

# MAGIC %md
# MAGIC 👉 **What this code does**
# MAGIC
# MAGIC **Prep:** turn on logging.
# MAGIC - `level=logging.INFO` → show INFO, WARNING and ERROR messages
# MAGIC - `format=...` → every message shows **time - level - message**
# MAGIC - `force=True` → needed on Databricks so our settings replace the default ones

# COMMAND ----------

# prep: turn on logging
import logging
logging.basicConfig(level=logging.INFO, format="%(asctime)s - %(levelname)s - %(message)s", force=True)

# COMMAND ----------

# MAGIC %md
# MAGIC 👉 **What this code does**
# MAGIC
# MAGIC - Python **tries** the code inside `try:`
# MAGIC - If the file is missing, a `FileNotFoundError` happens → instead of crashing, the `except` part runs and **logs an error**
# MAGIC - Here the file exists, so nothing is printed — no error, no message

# COMMAND ----------

try:
    df = pd.read_csv("orders.csv")
except FileNotFoundError:
    logging.error("orders.csv not found")

# COMMAND ----------

# MAGIC %md
# MAGIC 👉 **What this code does**
# MAGIC
# MAGIC - Same code, but `missing.csv` does **not** exist
# MAGIC - The error is caught, and we see a log line with **time + ERROR + message** — and the notebook keeps running

# COMMAND ----------

# Try it: a file that does not exist
try:
    df = pd.read_csv("missing.csv")
except FileNotFoundError:
    logging.error("missing.csv not found")

# COMMAND ----------

# MAGIC %md
# MAGIC ---
# MAGIC ## Recap & next steps
# MAGIC **API / File → pandas (clean, join, group) → Parquet**
# MAGIC - Practise on Databricks sample tables (`samples.tpch`)
# MAGIC - Next: PySpark & Delta Lake
# MAGIC - Take-home assignment → below 📝

# COMMAND ----------

# MAGIC %md
# MAGIC ---
# MAGIC # 📝 Take-home assignment — Clean Parquet + reusable ingestion script
# MAGIC **Goal:** write one Python script that turns a messy CSV into a clean Parquet file — and works for *any* similar file.
# MAGIC
# MAGIC **Input:** `orders.csv` (export it from Databricks: `spark.table("samples.tpch.orders").limit(5000).toPandas().to_csv(...)`, then add a few blank values and duplicate rows yourself)
# MAGIC
# MAGIC **Steps**
# MAGIC 1. **Read** the CSV with pandas
# MAGIC 2. **Clean column names** → lowercase, no spaces (`Order ID` → `order_id`)
# MAGIC 3. **Remove duplicates**
# MAGIC 4. **Handle nulls** → drop rows missing the ID, fill others with a default
# MAGIC 5. **Fix types** → numbers to `float`, dates with `pd.to_datetime`
# MAGIC 6. **Check** → no negative amounts; stop with a clear error if found
# MAGIC 7. **Save** as Parquet
# MAGIC 8. **Log** each step (`logging.info`) and use `try/except` for missing files
# MAGIC
# MAGIC **Submit:** `ingest.py` · the output `.parquet` file · a 5-line `README.md` (what it does, how to run it)

# COMMAND ----------

# MAGIC %md
# MAGIC ## Starter template — fill in the blanks
# MAGIC - Build it **one step at a time** — run after every change
# MAGIC - Use `df.info()` and `df.head()` to check your work
# MAGIC - "Reusable" = no hard-coded file names inside the function
# MAGIC - ⭐ **Bonus:** read the file paths from a small `config.json`

# COMMAND ----------

# MAGIC %md
# MAGIC 👉 **What this code does**
# MAGIC
# MAGIC **Starter template for the assignment**
# MAGIC - `def ingest(input_path, output_path):` → one function that reads a CSV and saves a Parquet file
# MAGIC - File names are **inputs** to the function — nothing is hard-coded inside → **reusable**
# MAGIC - `logging.info(...)` records each step with the time
# MAGIC - The `# TODO` lines are the steps **you** will add (clean names, duplicates, nulls, types, checks)
# MAGIC - The last two lines run the same function on **two different files**

# COMMAND ----------

import logging
import pandas as pd

logging.basicConfig(level=logging.INFO, format="%(asctime)s - %(levelname)s - %(message)s", force=True)

def ingest(input_path, output_path):
    logging.info(f"Reading {input_path}")
    df = pd.read_csv(input_path)

    # TODO 1: clean column names
    # TODO 2: drop duplicates
    # TODO 3: handle nulls
    # TODO 4: fix data types
    # TODO 5: check for bad values

    df.to_parquet(output_path, index=False)
    logging.info(f"Saved {len(df)} rows to {output_path}")

ingest("orders.csv", "orders_clean.parquet")
ingest("customers.csv", "customers_clean.parquet")   # same script, new file = reusable!