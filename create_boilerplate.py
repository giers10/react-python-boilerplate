import os
import subprocess
import sys
from pathlib import Path

APP = sys.argv[1] if len(sys.argv) > 1 else "fullstack-app"

print(f"\n🚀 Creating fullstack boilerplate: {APP}\n")

# 1. BACKEND SETUP
backend_dir = Path(APP) / "backend"
backend_dir.mkdir(parents=True, exist_ok=True)

requirements = """fastapi
uvicorn
python-dotenv
pydantic
aiohttp
"""

env_content = """DUMMY_API_KEY=supersecret
DUMMY_API_URL=https://api.example.com/data
DATABASE_URL=sqlite:///./app.db
"""

db_py = '''import sqlite3
from contextlib import closing

DB_PATH = "app.db"

def init_db():
    with closing(sqlite3.connect(DB_PATH)) as conn:
        c = conn.cursor()
        c.execute("""
            CREATE TABLE IF NOT EXISTS items (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL
            )
        """)
        conn.commit()

def get_items():
    with closing(sqlite3.connect(DB_PATH)) as conn:
        c = conn.cursor()
        return [{"id": row[0], "name": row[1]} for row in c.execute("SELECT * FROM items")]

def add_item(name: str):
    with closing(sqlite3.connect(DB_PATH)) as conn:
        c = conn.cursor()
        c.execute("INSERT INTO items (name) VALUES (?)", (name,))
        conn.commit()
'''

main_py = '''from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from db import init_db, get_items, add_item
import os
from dotenv import load_dotenv
import aiohttp

load_dotenv()

DUMMY_API_KEY = os.getenv("DUMMY_API_KEY")
DUMMY_API_URL = os.getenv("DUMMY_API_URL")

init_db()
app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class ItemIn(BaseModel):
    name: str

@app.get("/items")
def list_items():
    return get_items()

@app.post("/items")
def create_item(item: ItemIn):
    add_item(item.name)
    return {"success": True}

@app.get("/external")
async def external():
    headers = {"Authorization": f"Bearer {DUMMY_API_KEY}"}
    async with aiohttp.ClientSession() as session:
        async with session.get(DUMMY_API_URL, headers=headers) as resp:
            return await resp.json()
'''

with open(backend_dir / "requirements.txt", "w") as f:
    f.write(requirements)
with open(backend_dir / ".env", "w") as f:
    f.write(env_content)
with open(backend_dir / "db.py", "w") as f:
    f.write(db_py)
with open(backend_dir / "main.py", "w") as f:
    f.write(main_py)

print(f"✅ Backend structure ready: {backend_dir}")

# 2. FRONTEND SETUP (Vite+React+Axios)
frontend_dir = Path(APP) / "frontend"
frontend_env = 'VITE_API_URL=http://localhost:8000\n'
print(f"🔧 Creating frontend app with Vite...")
subprocess.run(["npm", "create", "vite@latest", str(frontend_dir), "--", "--template", "react"], check=True)
subprocess.run(["npm", "install"], cwd=frontend_dir, check=True)
subprocess.run(["npm", "install", "axios"], cwd=frontend_dir, check=True)

with open(frontend_dir / ".env", "w") as f:
    f.write(frontend_env)

# Overwrite App.jsx, main.jsx, api.js
src = frontend_dir / "src"
(src / "api.js").write_text(
'''import axios from 'axios';
const API_URL = import.meta.env.VITE_API_URL;

export const fetchItems = async () => {
  const { data } = await axios.get(`${API_URL}/items`);
  return data;
};
export const addItem = async (name) => {
  await axios.post(`${API_URL}/items`, { name });
};
export const fetchExternal = async () => {
  const { data } = await axios.get(`${API_URL}/external`);
  return data;
};
'''
)

(src / "App.jsx").write_text(
'''import React, { useEffect, useState } from 'react';
import { fetchItems, addItem, fetchExternal } from './api';

function App() {
  const [items, setItems] = useState([]);
  const [input, setInput] = useState('');
  const [external, setExternal] = useState(null);

  useEffect(() => { refresh(); }, []);

  const refresh = async () => { setItems(await fetchItems()); };
  const handleAdd = async (e) => {
    e.preventDefault();
    if (input.trim()) {
      await addItem(input.trim());
      setInput('');
      refresh();
    }
  };
  const handleExternal = async () => {
    const result = await fetchExternal();
    setExternal(result);
  };

  return (
    <div style={{ maxWidth: 600, margin: '3rem auto', fontFamily: 'sans-serif' }}>
      <h2>Items</h2>
      <form onSubmit={handleAdd}>
        <input value={input} onChange={e => setInput(e.target.value)} placeholder="Add new item" />
        <button type="submit">Add</button>
      </form>
      <ul>
        {items.map(i => <li key={i.id}>{i.name}</li>)}
      </ul>
      <hr />
      <button onClick={handleExternal}>Call External API</button>
      {external && (
        <pre style={{ background: '#111', color: '#0f0', padding: '1em' }}>
          {JSON.stringify(external, null, 2)}
        </pre>
      )}
    </div>
  );
}

export default App;
'''
)

(src / "main.jsx").write_text(
'''import React from 'react';
import ReactDOM from 'react-dom/client';
import App from './App';

ReactDOM.createRoot(document.getElementById('root')).render(
  <React.StrictMode>
    <App />
  </React.StrictMode>
);
'''
)

print(f"✅ Frontend Vite+React+Axios ready: {frontend_dir}")

print("\n🎉 ALL DONE! Next steps:")
print(f"1. cd {APP}/backend && python3 -m venv venv && source venv/bin/activate && pip install -r requirements.txt && uvicorn main:app --reload")
print(f"2. cd {APP}/frontend && npm run dev")
print("3. Open http://localhost:5173 to see your app!\n")
print("✌️ Happy hacking!")