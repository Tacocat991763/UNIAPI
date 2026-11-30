from fastapi import FastAPI, HTTPException
import sqlite3

# Read one table
def get_table(table_name: str):
    connection = sqlite3.connect("database.db")
    cursor = connection.cursor()
    try:
        cursor.execute(f"SELECT * FROM {table_name}")
        data=cursor.fetchall()
        cursor.close()
        connection.close()
        return {
            "table_exists": "true",
            "table_data": f"{data}"
        }
    except sqlite3.OperationalError:
        cursor.close()
        connection.close()
        raise HTTPException(status_code=404, detail=f"Table '{table_name}' not found")

# Read all tables
def get_all_table():
    connection = sqlite3.connect("database.db")
    cursor = connection.cursor()
    try:
        cursor.execute("SELECT name FROM sqlite_master WHERE type='table';")
        all_tables = [row[0] for row in cursor.fetchall()]
        cursor.close()
        connection.close()
        return{
            f"{all_tables}"
        }
    except sqlite3.OperationalError:
        cursor.close()
        connection.close()
        raise HTTPException(status_code = 404, detail="Could not read tables")

# Read one item
def get_item(table_name: str, item_id: int):
    connection = sqlite3.connect("database.db")
    cursor = connection.cursor()
    try:
        cursor.execute(f"SELECT * FROM {table_name} WHERE id LIKE {item_id}")
        data=cursor.fetchall()
        cursor.close()
        connection.close()
        return {
            "table_exists": "true",
            "item_exists": "true",
            "table_data": f"{data}"
        }
    except sqlite3.OperationalError:
        cursor.close()
        connection.close()
        raise HTTPException(status_code=404, detail=f"Table {table_name} not found or item {item_id} not found")

# Read whole column
def get_column(table_name=str, column_name=str):
    connection = sqlite3.connect("database.db")
    cursor = connection.cursor()
    try:
        cursor.execute(f"SELECT {column_name} FROM {table_name}")
        cursor.close()
        connection.close()
    except sqlite3.OperationalError:
        cursor.close()
        connection.close()
        raise HTTPException(status_code=404, detail=f"Could not find column or table")