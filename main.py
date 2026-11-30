from genericpath import exists

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
import sqlite3

app = FastAPI()

@app.get("/")
def read_root():
    return {"Server": "Online"}

# new item
@app.get("/new/item/{table}/{item_id}/{item}")
def new_item(table: str, item_id: int, item: str):
    connection = sqlite3.connect("database.db")
    cursor = connection.cursor()

    try:
        cursor.execute(f"SELECT 1 FROM {table} WHERE id = ?", (item_id,))
        if cursor.fetchone() is not None:
            raise HTTPException(status_code=409, detail=f"Item ID {item_id} already exists")
        
        cursor.execute(f"INSERT INTO {table} (id, item) VALUES ('{item_id}', '{item}');")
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

# new table
@app.get("/new/table/{table_name}")
def new_table(table_name: str):
    connection = sqlite3.connect("database.db")
    cursor = connection.cursor()
    cursor.execute(f"create table if not exists {table_name} (id INT, item TEXT)")
    connection.commit()
    cursor.close()
    connection.close()
    return{
        f"Table {table_name} created successfully or already exists"
    }

@app.get("/get/table/{table_name}")
def get_table(table_name: str):
    connection = sqlite3.connect("database.db")
    cursor = connection.cursor()
    try:
        cursor.execute(f"SELECT * FROM {table_name}")
        data=cursor.fetchall()
        connection.commit()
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

@app.get("/get/all/tables")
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

@app.get("/get/item/{table_name}/{item_id}")
def get_item(table_name: str, item_id: int):
    connection = sqlite3.connect("database.db")
    cursor = connection.cursor()
    try:
        cursor.execute(f"SELECT * FROM {table_name} WHERE id LIKE {item_id}")
        data=cursor.fetchall()
        connection.commit()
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

@app.get("/remove/item/{table_name}/{item_id}")
def remove_item(table_name: str, item_id: int):
    connection = sqlite3.connect("database.db")
    cursor = connection.cursor()
    try:
        cursor.execute(f"DELETE FROM {table_name} WHERE id = {item_id}")
        connection.commit()
        cursor.close()
        connection.close()
        return{
            f"Deleted item number {item_id}"
        }
    except sqlite3.OperationalError:
        cursor.close()
        connection.close()
        raise HTTPException(status_code=404, detail=f"could not delete {item_id}")

@app.get("/remove/table/{table_name}")
def remove_table(table_name: str):
    connection = sqlite3.connect("database.db")
    cursor = connection.cursor()
    try:
        cursor.execute(f"DROP TABLE {table_name}")
        connection.commit()
        cursor.close()
        connection.close()
        return{
            f"Successfully deleted {table_name}"
        }
    except sqlite3.OperationalError:
        cursor.close()
        connection.close()
        raise HTTPException(status_code=404, detail=f"Could not delete {table_name}")