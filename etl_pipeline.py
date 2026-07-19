import pandas as pd
import pyodbc as db

####################################
# 1- EXTRACT
####################################
import_file = pd.read_csv(r'C:\Users\Home Lab\Desktop\archive\netflix_titles.csv')

####################################
# 2- TRANSFORM
####################################
print('#### Data Cleaning & Transformation Starting ###')

# A- Fix date formatting
import_file['date_added'] = import_file['date_added'].str.strip()
import_file['date_added'] = pd.to_datetime(import_file['date_added'], format='%B %d, %Y', errors='coerce')

# B- Handle missing values (Imputation)
import_file['director'] = import_file['director'].fillna('unknown') 
import_file['cast'] = import_file['cast'].fillna('unknown') 
import_file['country'] = import_file['country'].fillna('unknown') 

# C- Convert NaN to None for SQL Server compatibility
import_file = import_file.astype(object).where(pd.notnull(import_file), None)
print('Data transformation completed. Ready to load.')

#####################################
# 3- LOAD (SQL Server Database Injection)
####################################
print('Loading data into database...')

# 1. Database connection settings
conn_string = (
    r'DRIVER={ODBC Driver 17 for SQL Server};'
    r'SERVER=localhost\SQLEXPRESS;'
    r'DATABASE=NetflixDB;'
    r'Trusted_Connection=yes;'
)

try:
    # 2. Establish connection
    conn = db.connect(conn_string)
    cursor = conn.cursor()
    
    # 3. Prepare the INSERT SQL statement
    insert_query = """
    INSERT INTO netflix_titles (
        show_id, type, title, director, cast, country, 
        date_added, release_year, rating, duration, listed_in, description
    ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
    """
    
    # 4. Insert data row by row
    for index, row in import_file.iterrows():
        cursor.execute(insert_query, (
            row['show_id'], row['type'], row['title'], row['director'], row['cast'], row['country'],
            row['date_added'], row['release_year'], row['rating'], row['duration'], row['listed_in'], row['description']
        ))
    
    # 5. Commit changes and close connections
    conn.commit()
    cursor.close()
    conn.close()
    
    print("--- Success! All 8,807 rows have been successfully loaded into SQL Server! ---")

except Exception as e:
    print("An error occurred during the data loading process:")
    print(e)
