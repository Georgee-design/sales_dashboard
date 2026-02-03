import sqlite3
import os

def initialize_database():
    """Initialize SQLite database with sample data"""
    
    # Create data directory if it doesn't exist
    os.makedirs('data', exist_ok=True)
    
    # Connect to SQLite database
    conn = sqlite3.connect('data/sales_company.db')
    cursor = conn.cursor()
    
    # Read and execute SQL file
    with open('data/sales_data.sql', 'r') as sql_file:
        sql_script = sql_file.read()
    
    cursor.executescript(sql_script)
    conn.commit()
    
    print("Database initialized successfully!")
    print("Tables created: products, customers, sales, employees")
    
    # Display sample data
    tables = ['products', 'customers', 'sales', 'employees']
    for table in tables:
        cursor.execute(f"SELECT COUNT(*) FROM {table}")
        count = cursor.fetchone()[0]
        print(f"{table}: {count} records")
    
    conn.close()

if __name__ == "__main__":
    initialize_database()