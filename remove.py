import sqlite3
from fastapi import FastAPI, HTTPException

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