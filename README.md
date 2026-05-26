# 🧹 Sales Data Cleaning Pipeline

<div align="center">

![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Pandas](https://img.shields.io/badge/Pandas-2.3%2B-150458?style=for-the-badge&logo=pandas&logoColor=white)
![uv](https://img.shields.io/badge/uv-package%20manager-DE5FE9?style=for-the-badge&logo=astral&logoColor=white)
![License](https://img.shields.io/badge/License-MIT-22c55e?style=for-the-badge)

**A robust, automated data cleaning pipeline for messy real-world sales CSV data.**  
Handles inconsistent formats, typos, duplicates, invalid values, and missing data — all in one run.

</div>

---

## 📋 Table of Contents

- [Overview](#-overview)
- [Features](#-features)
- [Project Structure](#-project-structure)
- [Getting Started](#-getting-started)
  - [Prerequisites](#prerequisites)
  - [Installation](#installation)
  - [Running the Pipeline](#running-the-pipeline)
- [Input Data Format](#-input-data-format)
- [What Gets Cleaned](#-what-gets-cleaned)
- [Output](#-output)
- [Example](#-example)
- [Tech Stack](#-tech-stack)

---

## 🔍 Overview

Real-world sales data is rarely clean. This pipeline automates the full cleaning process for CSV files containing sales records with common data quality issues such as:

- Inconsistent date formats (`2024/01/08`, `2024.01.09`, `2024-01-01`)
- Currency symbols stuck to numbers (`$500`, `600$`)
- Product name typos and noise (`fone`, `laptp`, `LAPTOP!`, `Phone%`)
- Negative prices and zero quantities
- Duplicate rows
- Missing values
- Broken/malformed lines

The pipeline transforms raw, messy data into a clean, analysis-ready CSV — and generates a summary report automatically.

---

## ✨ Features

| Feature | Description |
|---|---|
| 🗓️ **Date Normalization** | Parses mixed date formats, drops rows with unparseable dates, sorts by date |
| 💲 **Price Cleaning** | Strips currency symbols, converts to `float`, replaces negative values with `NaN → min` |
| 📦 **Quantity Cleaning** | Coerces to numeric, replaces zero/negative with `NaN → mean`, casts to `int` |
| 🏷️ **Product Name Normalization** | Lowercases, strips whitespace, removes special characters, fixes common typos |
| 🗑️ **Deduplication** | Removes exact duplicate rows before any transformations |
| 📄 **Auto Report** | Generates a `cleaning_report.txt` with before/after row counts and column info |
| 📁 **Clean CSV Export** | Saves cleaned data to `outputs/clean_sales.csv` with `date` as the index |

---

## 📁 Project Structure

```
data-cleaning-project/
│
├── data/
│   └── sales_dirty_data.csv     # Raw input data (messy)
│
├── outputs/
│   ├── clean_sales.csv          # Cleaned output (auto-generated)
│   └── cleaning_report.txt      # Summary report (auto-generated)
│
├── src/
│   └── __main__.py              # Main cleaning pipeline
│
├── pyproject.toml               # Project metadata & dependencies
├── uv.lock                      # Locked dependency versions
├── .python-version              # Python version pin
└── README.md
```

---

## 🚀 Getting Started

### Prerequisites

- [Python 3.10+](https://www.python.org/downloads/)
- [uv](https://docs.astral.sh/uv/) — fast Python package and project manager

> **Why `uv`?** `uv` is significantly faster than `pip`, handles virtual environments automatically, and locks dependencies reproducibly via `uv.lock`.

Install `uv` if you haven't already:

```bash
pip install uv
```

Or via the official installer (recommended):

```bash
# Windows (PowerShell)
powershell -ExecutionPolicy ByPass -c "irm https://astral.sh/uv/install.ps1 | iex"
```

---

### Installation

Clone the repository and let `uv` handle the rest:

```bash
git clone https://github.com/your-username/data-cleaning-project.git
cd data-cleaning-project
```

Install dependencies using `uv`:

```bash
uv sync
```

This will:
1. Create a virtual environment in `.venv/`
2. Install all pinned dependencies from `uv.lock`

No manual `pip install`, no manual `venv` creation. ✅

---

### Running the Pipeline

```bash
uv run src
```

That's it. The pipeline will:
1. Read `data/sales_dirty_data.csv`
2. Apply all cleaning steps
3. Save `outputs/clean_sales.csv`
4. Generate `outputs/cleaning_report.txt`
5. Print the cleaned DataFrame to the console

---

## 📥 Input Data Format

The pipeline expects a CSV file with the following columns:

| Column | Type | Notes |
|---|---|---|
| `date` | string | Any common date format is accepted |
| `product` | string | May contain typos, symbols, mixed case |
| `price` | string/number | May contain `$` symbol, negatives |
| `quantity` | string/number | May contain non-numeric or zero/negative values |

**Example raw input (`data/sales_dirty_data.csv`):**

```
date,product,price,quantity
2024-01-01,   Phone,500,2
2024-01-02,LAPTOP!  ,,1
2024-01-12,laptop,600$,1
2024-01-03,Headphones@,100$,5
2024/01/08,Phone%,500,-2
2024.01.09,Tablet,100,1
invalid_date,fone,500,1
invalid_date,laptp,500,1
```

---

## 🔧 What Gets Cleaned

### 🏷️ Product Column (`clean_product_column`)
- Converts to lowercase
- Strips leading/trailing whitespace
- Removes all non-alphabetic characters (symbols, digits)
- Fixes known typos: `fone → phone`, `laptp → laptop`
- Fills any remaining `NaN` with the most frequent product (mode)

### 🗓️ Date Column (`clean_date`)
- Parses mixed formats using `pd.to_datetime(..., format='mixed')`
- Drops rows where the date is completely unparseable
- Sorts all rows chronologically
- Sets `date` as the DataFrame index

### 💲 Price Column (`clean_price`)
- Strips `$` symbol
- Converts to numeric (invalid → `NaN`)
- Replaces negative prices with `NaN`, then fills with the minimum valid price
- Casts to `float`

### 📦 Quantity Column (`clean_quantity`)
- Converts to numeric (invalid → `NaN`)
- Replaces zero or negative quantities with `NaN`, then fills with the column mean
- Casts to `int`

---

## 📤 Output

After running the pipeline, two files are generated in `outputs/`:

### `clean_sales.csv`
A clean, sorted CSV indexed by date:
```
date,product,price,quantity
2024-01-01,phone,500.00,2
2024-01-03,headphones,100.00,5
2024-01-04,phone,500.00,1
...
```

### `cleaning_report.txt`
A plain-text summary:
```
DATA CLEANING REPORT
====================

Original Rows: 18
Cleaned Rows: 12

Remove Rows: 6

Columns:
product      object
price       float64
quantity      int64

Missing Values:
product     0
price       0
quantity    0
```

---

## 💡 Example

```bash
$ uv run src

                product    price  quantity
date
2024-01-01       phone   500.00         2
2024-01-03  headphones   100.00         5
2024-01-03  headphones   100.00         5
2024-01-04       phone   500.00         1
2024-01-05      laptop  1200.00         2
2024-01-06      tablet   100.00         3
...
```

---

## 🛠️ Tech Stack

| Tool | Purpose |
|---|---|
| **Python 3.10+** | Core language |
| **Pandas 2.3+** | Data manipulation and cleaning |
| **uv** | Dependency management & virtual environments |

---

## 📄 License

This project is open-source and available under the [MIT License](LICENSE).

---

<div align="center">
  Made with ❤️ for clean, reliable data.
</div>
