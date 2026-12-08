from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import Optional
import sqlite3
import os

app = FastAPI(title="ToDo Service with SQLite")

class Item(BaseModel):
    title: str
    description: Optional[str] = None
    completed: bool = False

DB_DIR = "data"
os.makedirs(DB_DIR, exist_ok=True)
conn = sqlite3.connect(os.path.join(DB_DIR, "todo.db"), check_same_thread=False)
cur = conn.cursor()

cur.execute("""
CREATE TABLE IF NOT EXISTS items (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    title TEXT NOT NULL,
    description TEXT,
    completed INTEGER DEFAULT 0
)
""")
conn.commit()

def row_to_dict(row):
    return {
        "id": row[0],
        "title": row[1],
        "description": row[2],
        "completed": bool(row[3])
    }

@app.post("/items")
def create_item(item: Item):
    cur.execute(
        "INSERT INTO items (title, description, completed) VALUES (?, ?, ?)",
        (item.title, item.description, int(item.completed))
    )
    conn.commit()
    return {"id": cur.lastrowid, **item.model_dump()}

@app.get("/items")
def get_items():
    cur.execute("SELECT id, title, description, completed FROM items")
    return [row_to_dict(row) for row in cur.fetchall()]

@app.get("/items/{item_id}")
def get_item(item_id: int):
    cur.execute("SELECT id, title, description, completed FROM items WHERE id = ?", (item_id,))
    row = cur.fetchone()
    if row is None:
        raise HTTPException(status_code=404, detail="Item not found")
    return row_to_dict(row)

@app.put("/items/{item_id}")
def update_item(item_id: int, item: Item):
    cur.execute("SELECT 1 FROM items WHERE id = ?", (item_id,))
    if cur.fetchone() is None:
        raise HTTPException(status_code=404, detail="Item not found")
    cur.execute(
        "UPDATE items SET title = ?, description = ?, completed = ? WHERE id = ?",
        (item.title, item.description, int(item.completed), item_id)
    )
    conn.commit()
    return {"id": item_id, **item.model_dump()}

@app.delete("/items/{item_id}")
def delete_item(item_id: int):
    cur.execute("SELECT 1 FROM items WHERE id = ?", (item_id,))
    if cur.fetchone() is None:
        raise HTTPException(status_code=404, detail="Item not found")
    cur.execute("DELETE FROM items WHERE id = ?", (item_id,))
    conn.commit()
    return {"detail": "Item deleted"}
