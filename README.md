# Netflix Data Engineering Project (ETL Pipeline)

## 📌 Project Overview
This project focuses on building an end-to-end ETL (Extract, Transform, Load) pipeline for the Netflix dataset. The goal was to take raw, unformatted data, perform rigorous data cleaning and transformation using **Python (Pandas)**, and load the structured data into **Microsoft SQL Server (SSMS)** for future analysis and querying.

---

## 🏗️ Architecture & Workflow
1. **Extract**: Sourced the raw Netflix dataset containing information about movies and TV shows.
2. **Transform (Python/Pandas)**: 
   - Handled missing values and anomalies in the dataset.
   - Standardized and unified varied date formats into a consistent `YYYY-MM-DD` format.
   - Cleaned text data and optimized data types for efficient database storage.
3. **Load**: Successfully loaded the cleaned data into **SQL Server Management Studio (SSMS)** using `pyodbc`.

---

## 🛠️ Tech Stack & Tools
* **Language:** Python
* **Libraries:** Pandas, pyodbc
* **Database:** Microsoft SQL Server (SSMS)
* **Version Control:** Git & GitHub

---

## 📂 Project Structure
* `etl_pipeline.py` - Main Python script containing the transformation logic and database pipeline.
* `create_tables.sql` - SQL script generated from SSMS to initialize the database schema.
* `netflix_titles.csv` - The raw data source used for this project.

---

## 🚀 Key Transformation Steps Covered
* **Date Standardization:** Fixed inconsistent date-added formats, ensuring smooth transition into SQL `DATE` data type.
* **Data Typings:** Converted object columns into proper categorical or text formats (`nvarchar`/`varchar`) to save database memory.
* **Handling Nulls:** Replaced missing entries in critical columns (Director, Cast, Country) with 'unknown' without losing rows.
