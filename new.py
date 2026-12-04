import sqlite3
from fastapi import FastAPI, HTTPException

def new_item(table: str, item_id: int, item: str, column_content: str=None, column_number: int=None):
    connection = sqlite3.connect("database.db")
    cursor = connection.cursor()

    try:
        cursor.execute(f"SELECT 1 FROM {table} WHERE id = ?", (item_id,))
        if cursor.fetchone() is not None:
            raise HTTPException(status_code=409, detail=f"Item ID {item_id} already exists")
        
        if column_number is None:
            cursor.execute(f"INSERT INTO {table} (id, item) VALUES (?, ?)", (item_id, item))
        else:
            cursor.execute(f"INSERT INTO {table}(id, item, {column_number}) VALUES (?, ?, ?)", (item_id, item, column_content))
        connection.commit()
        cursor.close()
        connection.close()
        return{
            f"Added item ({item}) to {table}"
        }
    except sqlite3.OperationalError:
        cursor.close()
        connection.close()
        raise HTTPException(status_code=404, detail=f"Table '{table}' not found")


def new_table(table_name: str):
    connection = sqlite3.connect("database.db")
    cursor = connection.cursor()
    try:
        cursor.execute(f"create table if not exists {table_name} (id INT, item TEXT)")
        connection.commit()
        cursor.close()
        connection.close()
        return{
            f"Table {table_name} created successfully or already exists"
        }
    except sqlite3.OperationalError:
        cursor.close()
        connection.close()
        raise HTTPException(status_code=404, detail=f"Could not create table {table_name}")

def new_column(table_name: str, column_number:str, column_class: str):
    connection = sqlite3.connect("database.db")
    cursor = connection.cursor()
    try:
        cursor.execute(f"alter table {table_name} add column {column_number} {column_class}")
        cursor.close()
        connection.close()
        return {
            f"Created {column_number} ({column_class}) at {table_name} succesfully"
        }
    except sqlite3.OperationalError:
        cursor.close()
        connection.close()
        raise HTTPException(status_code=404, detail=f"Could not create column {column_number}")