# UNIAPI

V1.0.1

A quick and simple solution to your database needs

## What's UNIAPI?
UNIAPI is a (currently) universal database, you call the API and you can make a SQL table, edit it, or delete it, simple with GET requests.

## Why should I use it?
UNIAPI is great when you need a quick and simple backend, since it's already set up as one.

## UNIAPI?? Sounds more like UNISQL!
Yes, UNIAPI is currently just a database, but this is V1.0.0 there is much more to come, eventually it will be an entire backend and OS-like service with many different capabilities, so you can focus on the frontend.

## Install
First, pull this repo
- Then create a new virtual environment
- Then run `pip install requirements.txt`
- Then run `fastapi dev main.py`
- Done!

## Actual documentation
Okay, so currently UNIAPI has 7 API calls. They are as follows:

### /
This will return `Server: Online` it is simply a status page (like a landing page for your code)

### /new/
This will create a new item or table, to create a new table, call:

`/new/table/{table_name}`

to create a new item call:

`/new/item/{table}/{item_id}/{item}` //FIX THIS <-- no column content support

Notice the item ID, this must be a unique intiger. The item itself is a string.

### /get/
This is how you can read an item, table, or table's contents

To read all tables, call:

`/get/all/tables`

To read all of one table, call:

`/get/table/{table_name}`

To read a column, call:

`/get/column/{table_name}/{column_name}`

To read a specific item, call:

`/get/item/{table_name}/{item_id}`

### /remove/
This is how you can remove items or tables from the database.

To remove an item, call:

`/remove/item/{table_name}/{item_id}`

To remove a table, call:

`/remove/table/{table_name}`

To remove a column, call:

`/remove/column/{table_name}/{column_name}`

## Thank you for using UNIAPI!
If you notice any errors or problems, please submit and issue, or a pr if you fixed it.

This is still an early version of UNIAPI so much more is coming soon!

Made with <3 by @screaminbanana
