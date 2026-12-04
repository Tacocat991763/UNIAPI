#####################
# To Do:            #
# Add remove column #
#####################

from genericpath import exists

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
import sqlite3
from remove import remove_item, remove_table, remove_column, remove_all
from get import get_all_table, get_item, get_table, get_column
from new import new_item, new_table, new_column

app = FastAPI()

@app.get("/")
def read_root():
    return {"Server": "Online"}

# /new/
@app.get("/new/item/{table}/{item_id}/{item}")
def add_item(
    table: str,
    item_id: int,
    item: str,
    column_number: int | None = None,
    column_content: str | None = None,
):
    return new_item(table, item_id, item, column_content, column_number)

@app.get("/new/table/{table_name}")
def add_table(table_name: str):
    return new_table(table_name)

@app.get("/new/column/{table_name}/{column_name}/{column_class}")
def add_column(table_name: str, column_name: str, column_class: str):
    return new_column(table_name, column_name, column_class)

# /get/
@app.get("/get/table/{table_name}")
def grab_table(table_name: str):
    return get_table(table_name)

@app.get("/get/all/tables")
def grab_all_table():
    return get_all_table()

@app.get("/get/item/{table_name}/{item_id}")
def grab_item(table_name: str, item_id: int):
    return get_item(table_name, item_id)

@app.get("/get/column/{table_name}/{column_name}")
def grab_column(table_name: str, column_name: str):
    return get_column(table_name, column_name)

# /remove/
@app.get("/remove/item/{table_name}/{item_id}")
def delete_item(table_name: str, item_id: int):
    return remove_item(table_name, item_id)

@app.get("/remove/table/{table_name}")
def delete_table(table_name: str):
    return remove_table(table_name)

@app.get("/remove/column/{table_name}/{column_name}")
def delete_column(table_name: str, column_name: str):
    return remove_column(table_name, column_name)

@app.get("/remove/all")
def delete_all():
    return remove_all()




#############################
# Coded by a human, Finn,   #
# in 2026.                  #
#############################