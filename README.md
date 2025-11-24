# Data Ingestion & ELT Summary Pipeline

This project demonstrates a small data pipeline.

- **Extract**: Reads an invalid JSON file and converts it into valid format
- **Load**: Loads raw data into a PostgreSQL table  
- **Transform**: SQL scripts inside the database generate a summary table per publication year

The dataset is in:

```
/data/task1_d.json
```

The ingestion logic is in:

```
/scripts/ingest_data.py
```

And the pipeline entrypoint is:

```
main.py
```

---

## Project Structure

```
project/
│
├── main.py
├── scripts/
│   └── ingest_data.py
├── sql/
│   ├── schema.sql
│   ├── transform_clean.sql
│   └── summary_table.sql
├── data/
│   └── task1_d.json
├── requirements.txt
└── README.md
```

---

## Requirements

Before running the project, ensure you have:

- **Python 3.9+**
- **PostgreSQL 12+**
- Ability to create a database
- Environment variables configured

---

## 1. Create PostgreSQL Database

Open the PostgreSQL terminal and run:

```sql
CREATE DATABASE task1;
```

Load the schema:

```sql
\c task1
\i sql/schema.sql
```

---

## 2. Configure Environment Variables

Create a `.env` file in the root directory with the following:

```
DB_HOST=localhost
DB_USER=your_user
DB_PASSWORD=your_password
DB_NAME=task1
```

---

## 3. Setup & Run the Project

After cloning the repository, run the following commands in your terminal:

### **Step 1 — Create a virtual environment**
```bash
python3 -m venv venv
```

### **Step 2 — Activate the virtual environment**
```bash
source venv/bin/activate
```

### **Step 3 — Install required dependencies**
```bash
pip install -r requirements.txt
```

### **Step 4 — Run the ingestion pipeline**
```bash
python main.py
```

---

## What Happens During Execution?

Running `python main.py` will:

1. Read and parse the non-standard JSON file
2. Convert it into valid JSON  
3. Insert all records into the PostgreSQL `raw_data` table  

To run transformations inside the database, execute:

```sql
\i sql/transform_clean.sql
\i sql/summary_table.sql
```

This produces a final analytics table:

```
summary_stats
```

Containing:

- `publication_year`
- `book_count`
- `average_price_usd` (EUR converted using €1 = $1.2)

---

## View Final Results

Run the following SQL query:

```sql
SELECT * FROM summary_stats ORDER BY publication_year;
```

Thank you Pavel if you really read it this far