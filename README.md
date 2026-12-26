# Nile Academy ETL Pipeline

A hands-on Data Engineering learning project built to practice ETL concepts and work with different data sources using Python.

## About the Project

This project simulates a data integration workflow for an educational platform called Nile Academy.

It was developed for learning and practice purposes, with the goal of gaining practical experience in building data pipelines and understanding the different stages of the ETL process.

The project focuses on extracting data from multiple sources, organizing it in a staging database, applying transformations and data validation, and loading processed data into a warehouse.

> **Note:** This is an educational project, not a production-ready data pipeline.

## Project Objectives

The main objectives of this project are:

- Practice building ETL pipelines using Python.
- Work with different data sources and formats.
- Understand data extraction and chunk processing.
- Practice API integration and pagination.
- Learn how to organize data using a staging database.
- Apply data cleaning and validation techniques.
- Understand incremental loading and watermark concepts.
- Practice logging, error handling, and modular project design.

## ETL Architecture

The project follows a modular ETL workflow:

```text
                 Data Sources
                      |
       +--------------+--------------+
       |              |              |
      CSV            JSON        REST API
       |              |              |
       +--------------+--------------+
                      |
                  SQL Server
                      |
                      v
                  Extraction
                      |
                      v
               Staging Database
                  (SQLite)
                      |
                      v
                Transformation
                      |
                      v
                  Validation
                      |
                      v
                Data Warehouse
                  (SQLite)
```

## Data Sources

The project uses different sources to practice data integration:

| Source | Data |
|---|---|
| CSV Files | Students and attendance records |
| JSON Files | Assignments and course reviews |
| REST API | Todos data from DummyJSON API |
| SQL Server | Product data from AdventureWorks2022 |

## Tools & Technologies

The following tools and technologies were used during the project:

- **Python:** Main programming language.
- **Pandas:** Data extraction and manipulation.
- **Requests:** Working with REST APIs.
- **SQLAlchemy:** SQL Server connectivity.
- **PyODBC:** Connecting Python to SQL Server.
- **SQLite:** Staging and warehouse databases.
- **SQL Server:** Source database.
- **Logging:** Tracking pipeline execution and errors.
- **Git & GitHub:** Version control.

## Key Concepts Practiced

- Modular ETL development.
- Reading large CSV files using chunks.
- Handling different JSON structures.
- Working with nested JSON data.
- REST API integration and pagination.
- Data staging.
- Data inspection and validation.
- Data transformation.
- Watermark-based incremental loading.
- Logging and error handling.

## Project Structure

```text
nile_academy_pipeline/
│
├── data/
│   ├── attendance/
│   ├── assignments_backup.json
│   ├── course_reviews.json
│   └── students.csv
│
├── sql/
│   └── create_tables.sql
│
├── src/
│   ├── extract/
│   │   ├── extract_api.py
│   │   ├── extract_csv.py
│   │   ├── extract_json.py
│   │   └── extract_sql.py
│   │
│   ├── transform/
│   │   ├── stage.py
│   │   ├── transform_data.py
│   │   └── transform_sd_csv.py
│   │
│   ├── validation/
│   │   ├── validation.py
│   │   ├── validate_data.py
│   │   └── load.py
│   │
│   ├── load/
│   │   └── load_data.py
│   │
│   ├── config.py
│   ├── logger.py
│   └── pipeline.py
│
├── state/
│   └── watermark.json
│
├── .env.example
├── config.json
├── main.py
├── requirements.txt
└── README.md
```

## Getting Started

### 1. Clone the Repository

```bash
git clone https://github.com/yusifradwan/train_python_pipeline.git

cd train_python_pipeline
```

### 2. Create a Virtual Environment

```bash
python -m venv .venv
```

Activate the environment on Windows:

```powershell
.venv\Scripts\activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure the Database Connection

Update the SQL Server connection settings in:

```text
src/extract/extract_sql.py
```

Make sure you have:

- SQL Server installed.
- Microsoft ODBC Driver 18 for SQL Server.
- AdventureWorks2022 database available.
- Windows Authentication configured correctly.

### 5. Run the Pipeline

From the project root directory:

```bash
python main.py
```

## Learning Outcomes

Through this project, I gained hands-on experience with:

- Building Python ETL components.
- Integrating data from different sources.
- Handling structured and semi-structured data.
- Working with databases and SQL queries.
- Understanding data quality and validation.
- Organizing a Python project into reusable modules.

## Future Improvements

This project is still a learning process, and I plan to improve it by:

- Extending transformation and loading to all datasets.
- Improving incremental loading and update handling.
- Adding more data quality checks.
- Improving configuration management.
- Adding automated tests.
- Expanding the pipeline to support more data sources.

## 🌟 About Me

Hi, I'm **Yousef Radwan**, an aspiring Data Engineer and AI graduate, passionate about building data pipelines and working with data.
