from fastapi import FastAPI, Request, Form
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates
import sqlite3
import os

app = FastAPI()
templates = Jinja2Templates(directory="templates")

DB_FILE = os.path.join(os.path.dirname(__file__), "posts.db")

def search_posts(query):
    conn = sqlite3.connect(DB_FILE)
    c = conn.cursor()
    
    sql = f"""
        SELECT id, userId, title, body FROM posts
        WHERE title LIKE '%{query}%' OR body LIKE '%{query}%'
    """
    c.execute(sql)
    rows = c.fetchall()
    conn.close()
    return [
        {"id": row[0], "userId": row[1], "title": row[2], "body": row[3]} for row in rows
    ]

@app.get("/", response_class=HTMLResponse)
async def read_root(request: Request):
    return templates.TemplateResponse("search_form.html", {"request": request, "results": None, "query": ""})

@app.post("/search", response_class=HTMLResponse)
async def search(request: Request, query: str = Form(...)):
    results = search_posts(query)
    return templates.TemplateResponse("search_form.html", {"request": request, "results": results, "query": query})
