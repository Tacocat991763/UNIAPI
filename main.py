from genericpath import exists

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
import sqlite3

app = FastAPI()

@app.get("/")
def read_root():
    return {"Server": "Online"}


@app.get("/new/item/{table}/{item_id}/{item}")
def new_item(table: str, item_id: int, item: str):
    connection = sqlite3.connect("database.db")
    cursor = connection.cursor()
    try:
        cursor.execute(f"INSERT INTO {table} (id, item) VALUES ('{item_id}', '{item}');")
        cursor.close()
        connection.close()
        return{
            f"Added item ({item}) to {table}"
        }
    except sqlite3.OperationalError:
        cursor.close()
        connection.close()
        raise HTTPException(status_code=404, detail=f"Table '{table}' not found")


@app.get("/new/table/{table_name}")
def new_table(table_name: str):
    connection = sqlite3.connect("database.db")
    cursor = connection.cursor()
    cursor.execute(f"create table if not exists {table_name} (id INT, item TEXT)")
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


