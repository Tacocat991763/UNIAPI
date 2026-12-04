import sqlite3
from fastapi import FastAPI, HTTPException, Path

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

def remove_column(table_name: str, column_name: str):
    if column_name == "id":
        raise HTTPException(status_code=400, detail=f"Cannot delete id column")
    connection = sqlite3.connect("database.db")
    cursor = connection.cursor()
    try:
        cursor.execute(f"ALTER TABLE {table_name} DROP COLUMN {column_name}")
        connection.commit()
        cursor.close()
        connection.close()
        return{
            f"Succesfully deleted {column_name} from {table_name}"
        }
    except sqlite3.OperationalError:
        cursor.close()
        connection.close()
        raise HTTPException(status_code=404, detail=f"Could not find table or column")

def remove_all():
    from pathlib import Path
    file_path = Path("database.db")
    file_path.unlink(missing_ok=True)
    return{
        "Deleted database.db"
    }