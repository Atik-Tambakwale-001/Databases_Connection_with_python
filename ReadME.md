# Databases Connection with Python

A collection of beginner-friendly Python scripts demonstrating how to connect to and perform CRUD (Create, Read, Update, Delete) and schema operations across three database systems: **MongoDB**, **MySQL**, and **SQLite**.

---

## Repository Structure

```text
Databases_Connection_with_python/
├── MongoDB_with_python/
│   ├── mongodb_connector.py
│   ├── mongodb_insert_many_record.py
│   ├── mongodb_find_single_record.py
│   ├── mongodb_filter_records.py
│   ├── mongodb_fetch_limit_record.py
│   ├── mongodb_update_single_record.py
│   └── mongodb_delete_record.py
├── MySQL_with_python/
│   ├── mysql_connector.py
│   ├── mysql_show_databases_list.py
│   ├── mysql_creating_database_and_testing.py
│   ├── mysql_creating_tables_and_checking.py
│   ├── mysql_add_primary_key_table.py
│   ├── mysql_alter_column_table.py
│   ├── msyql_insert_record.py
│   ├── mysql_insert_many_record.py
│   ├── mysql_select_table_data.py
│   ├── mysql_select_column_table_data.py
│   ├── mysql_fetch_single_record_table.py
│   ├── mysql_filter_record_table.py
│   ├── mysql_sorting_table_data.py
│   ├── mysql_limitation_record_table.py
│   ├── mysql_update_record_table.py
│   ├── mysql_delete_record.py
│   └── mysql_drop_table.py
└── SQLite_with_python/
    ├── sqlite_connector.py
    ├── sqlite_create_table_insert_record.py
    ├── sqlite_select_table_record.py
    ├── sqlite_current_datetime.py
    ├── sqlite_with_connector.py
    ├── sqlite_full_program.py
    ├── data_testing.db
    └── data_tesing.db
```

---

## Prerequisites & Setup

- **Python 3.x**
- **SQLite**: Uses Python's built-in `sqlite3` standard library module (no external packages required).
- **MongoDB**: Requires a running MongoDB instance at `mongodb://localhost:27017/` and the `pymongo` driver:
  ```bash
  pip install pymongo
  ```
- **MySQL**: Requires a running MySQL server at `127.0.0.1` (default scripts connect with `user="root"` and `password=""`) and the `mysql-connector-python` driver:
  ```bash
  pip install mysql-connector-python
  ```

---

## Folder & Script Breakdown

### 1. `MongoDB_with_python/`

Connects to a local MongoDB server (`mongodb://localhost:27017/`) and operates on the `data_test` database and `students` collection.

| File | Description |
| --- | --- |
| `mongodb_connector.py` | Connects to MongoDB, accesses `data_test.students`, and inserts a single document using `insert_one()`. |
| `mongodb_insert_many_record.py` | Inserts a list of 6 student documents into `students` using `insert_many()`. |
| `mongodb_find_single_record.py` | Retrieves one document with `find_one()` and iterates through all documents with `find()`. |
| `mongodb_filter_records.py` | Filters documents matching `{"code": "Code01"}` and sorts all documents in descending order by `name` (`sort("name", -1)`). |
| `mongodb_fetch_limit_record.py` | Limits query output to 3 documents using `find().limit(3)`. |
| `mongodb_update_single_record.py` | Updates a single document matching `{"code": "Code00"}` to `{"code": "CodeZero"}` using `update_one()` and `$set`. |
| `mongodb_delete_record.py` | Demonstrates `delete_one()`, `delete_many()` with a `$regex` filter (`^Code03`), and `delete_many({})` to remove all documents from the collection. |

---

### 2. `MySQL_with_python/`

Connects to a local MySQL server (`host="127.0.0.1"`, `user="root"`, `password=""`). Most table/CRUD scripts target the `newdata` database and the `students` (or `client`) table.

| File | Description |
| --- | --- |
| `mysql_connector.py` | Establishes a basic MySQL connection and prints the connection object. |
| `mysql_show_databases_list.py` | Runs `SHOW DATABASES` and prints all available databases. |
| `mysql_creating_database_and_testing.py` | Creates a new database named `newData1` via `CREATE DATABASE`. |
| `mysql_creating_tables_and_checking.py` | Creates the `students` table (`name`, `code`) inside `newdata` and lists tables with `SHOW TABLES`. |
| `mysql_add_primary_key_table.py` | Creates a `client` table with an auto-incrementing `id` primary key (`INT AUTO_INCREMENT PRIMARY KEY`). |
| `mysql_alter_column_table.py` | Alters the existing `students` table to add an `id INT AUTO_INCREMENT PRIMARY KEY` column. |
| `msyql_insert_record.py` | Inserts a single row (`("Ronaldo", "CODE12")`) into `students` using parameterized `%s` placeholders and `commit()`. |
| `mysql_insert_many_record.py` | Inserts 4 rows into `students` at once using `executemany()` and `commit()`. |
| `mysql_select_table_data.py` | Queries all columns and rows (`SELECT * FROM students`) using `fetchall()`. |
| `mysql_select_column_table_data.py` | Queries only the `name` column (`SELECT name FROM students`) using `fetchall()`. |
| `mysql_fetch_single_record_table.py` | Fetches a single row from `SELECT name FROM students` using `fetchone()`. |
| `mysql_filter_record_table.py` | Filters rows using `WHERE name='Ronaldo'`. |
| `mysql_sorting_table_data.py` | Sorts results alphabetically using `ORDER BY name ASC`. |
| `mysql_limitation_record_table.py` | Limits and offsets query results using `LIMIT 2 OFFSET 1`. |
| `mysql_update_record_table.py` | Updates `code` from `"CODE12"` to `"CODE07"` in `students` using a parameterized `UPDATE` statement. |
| `mysql_delete_record.py` | Deletes rows from `students` where `name = "Messi"` using a parameterized `DELETE` statement. |
| `mysql_drop_table.py` | Drops the `client` table safely with `DROP TABLE IF EXISTS client`. |

> **Note:** Check the filename spelling when running `msyql_insert_record.py` (`msyql` instead of `mysql`). Also ensure the `newdata` database exists before running scripts that specify `database="newdata"`.

---

### 3. `SQLite_with_python/`

Uses Python's built-in `sqlite3` module to interact with local SQLite database files (`data_testing.db` and `data_tesing.db`).

| File | Description |
| --- | --- |
| `sqlite_connector.py` | Connects to `data_testing.db` and initializes a cursor. |
| `sqlite_create_table_insert_record.py` | Creates the `clients` table (`Name TEXT, Number INT`), inserts `('Dany', 2030)`, commits, and closes the connection. |
| `sqlite_select_table_record.py` | Queries `SELECT * FROM clients;` and prints the first record using `fetchone()`. |
| `sqlite_current_datetime.py` | Executes `SELECT datetime('now','localtime');` to fetch and print the current local date and time. |
| `sqlite_with_connector.py` | Uses a `with sqlite3.connect("data_tesing.db")` context manager to query `datetime('now','localtime')`. |
| `sqlite_full_program.py` | Complete workflow using `with sqlite3.connect("data_testing.db")`: drops/recreates `clients`, bulk-inserts 3 records with `executemany()` (`?` placeholders), and selects records where `Number > 7`. |

---

## Running a Script

Navigate to the folder corresponding to the database you want to test so relative SQLite `.db` paths resolve inside that folder, then run any script with Python:

```bash
# Example: SQLite
cd SQLite_with_python
python sqlite_full_program.py

# Example: MongoDB
cd MongoDB_with_python
python mongodb_insert_many_record.py

# Example: MySQL
cd MySQL_with_python
python mysql_select_table_data.py
```

> **Caution:** Some scripts perform destructive operations—for example, `mongodb_delete_record.py` deletes all documents from the `students` collection (`delete_many({})`), `mysql_drop_table.py` drops the `client` table, and `sqlite_full_program.py` drops and recreates the `clients` table. Review each script before running it against existing data.
