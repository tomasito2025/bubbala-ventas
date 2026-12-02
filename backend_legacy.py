from fastapi import FastAPI, HTTPException, Request, Form, Body
from fastapi.responses import RedirectResponse, JSONResponse
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
import sqlite3
import uuid
import urllib.parse
import os
import datetime
from typing import Optional, List

# Configuration
DB_NAME = "bubbala.db"

# Database Initialization
def init_db():
    conn = sqlite3.connect(DB_NAME)
    cur = conn.cursor()
    
    # Table: Clients
    cur.execute("""CREATE TABLE IF NOT EXISTS clientes (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        nombre TEXT,
        rubro TEXT,
        contacto TEXT,
        etapa TEXT,
        metadata TEXT,
        created_at TEXT
    )""")

    # Table: Links (Generated WhatsApp links)
    cur.execute("""CREATE TABLE IF NOT EXISTS links (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        uuid TEXT UNIQUE,
        cliente_nombre TEXT,
        telefono TEXT,
        mensaje TEXT,
        plataforma TEXT,
        created_at TEXT
    )""")

    # Table: Clicks (Tracking)
    cur.execute("""CREATE TABLE IF NOT EXISTS clicks (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        link_id INTEGER,
        ip TEXT,
        user_agent TEXT,
        referrer TEXT,
        timestamp TEXT,
        FOREIGN KEY(link_id) REFERENCES links(id)
    )""")

    # Table: History (Sent messages)
    cur.execute("""CREATE TABLE IF NOT EXISTS historial_mensajes (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        cliente_nombre TEXT,
        mensaje TEXT,
        etapa TEXT,
        tono TEXT,
        usuario TEXT,
        created_at TEXT,
        feedback TEXT
    )""")
    
    # Table: Feedback
    cur.execute("""CREATE TABLE IF NOT EXISTS feedback (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        historial_id INTEGER,
        tipo TEXT, -- 'funciono', 'no_funciono', 'mas_info'
        nota TEXT,
        created_at TEXT,
        FOREIGN KEY(historial_id) REFERENCES historial_mensajes(id)
    )""")

    # Table: Client Profiles (AI Generated)
    cur.execute("""CREATE TABLE IF NOT EXISTS perfiles (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        cliente_nombre TEXT,
        urgencia TEXT,
        sensibilidad_precio TEXT,
        objetivo_compra TEXT,
        objeciones_probables TEXT,
        created_at TEXT
    )""")

    conn.commit()
    conn.close()

# Initialize DB on module load
init_db()

app = FastAPI(title="Bubbala API", description="Backend for Bubbala Sales Ecosystem")

# CORS (Allow Streamlit to connect)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Pydantic Models
class GenerateLinkReq(BaseModel):
    cliente_nombre: str
    telefono: str
    mensaje: str
    plataforma: str = "whatsapp"

class ConfirmSentReq(BaseModel):
    cliente_nombre: str
    mensaje: str
    etapa: str
    tono: str
    usuario: str = "Tomas"

class FeedbackReq(BaseModel):
    historial_id: int
    tipo: str
    nota: Optional[str] = None

# --- Endpoints ---

@app.post("/api/generate_link")
def generate_link(payload: GenerateLinkReq):
    u = str(uuid.uuid4())[:8]
    now = datetime.datetime.utcnow().isoformat()
    
    conn = sqlite3.connect(DB_NAME)
    cur = conn.cursor()
    cur.execute(
        "INSERT INTO links (uuid, cliente_nombre, telefono, mensaje, plataforma, created_at) VALUES (?, ?, ?, ?, ?, ?)",
        (u, payload.cliente_nombre, payload.telefono, payload.mensaje, payload.plataforma, now)
    )
    conn.commit()
    conn.close()
    
    # Construct local URL for redirection (in production this would be your domain)
    # For local dev, we assume localhost:8000
    short_url = f"http://localhost:8000/r/{u}"
    return {"short_uuid": u, "short_url": short_url}

@app.get("/r/{u}")
def redirect_and_log(u: str, request: Request):
    conn = sqlite3.connect(DB_NAME)
    cur = conn.cursor()
    cur.execute("SELECT id, telefono, mensaje FROM links WHERE uuid = ?", (u,))
    row = cur.fetchone()
    
    if not row:
        conn.close()
        raise HTTPException(status_code=404, detail="Link no encontrado")
    
    link_id, telefono, mensaje = row
    
    # Log click
    ip = request.client.host if request.client else "unknown"
    ua = request.headers.get("user-agent", "unknown")
    ref = request.headers.get("referer", "unknown")
    ts = datetime.datetime.utcnow().isoformat()
    
    cur.execute(
        "INSERT INTO clicks (link_id, ip, user_agent, referrer, timestamp) VALUES (?, ?, ?, ?, ?)",
        (link_id, ip, ua, ref, ts)
    )
    conn.commit()
    conn.close()
    
    # Redirect to WhatsApp
    encoded_msg = urllib.parse.quote(mensaje)
    wa_link = f"https://wa.me/{telefono}?text={encoded_msg}"
    return RedirectResponse(wa_link)

@app.post("/api/confirm_sent")
def confirm_sent(payload: ConfirmSentReq):
    now = datetime.datetime.utcnow().isoformat()
    conn = sqlite3.connect(DB_NAME)
    cur = conn.cursor()
    cur.execute(
        "INSERT INTO historial_mensajes (cliente_nombre, mensaje, etapa, tono, usuario, created_at) VALUES (?, ?, ?, ?, ?, ?)",
        (payload.cliente_nombre, payload.mensaje, payload.etapa, payload.tono, payload.usuario, now)
    )
    msg_id = cur.lastrowid
    conn.commit()
    conn.close()
    return {"status": "ok", "id": msg_id}

@app.post("/api/feedback")
def submit_feedback(payload: FeedbackReq):
    now = datetime.datetime.utcnow().isoformat()
    conn = sqlite3.connect(DB_NAME)
    cur = conn.cursor()
    cur.execute(
        "INSERT INTO feedback (historial_id, tipo, nota, created_at) VALUES (?, ?, ?, ?)",
        (payload.historial_id, payload.tipo, payload.nota, now)
    )
    conn.commit()
    conn.close()
    return {"status": "received"}

@app.get("/api/stats")
def get_stats():
    conn = sqlite3.connect(DB_NAME)
    cur = conn.cursor()
    
    # Total messages sent (confirmed)
    cur.execute("SELECT COUNT(*) FROM historial_mensajes")
    total_sent = cur.fetchone()[0]
    
    # Total links generated
    cur.execute("SELECT COUNT(*) FROM links")
    total_links = cur.fetchone()[0]
    
    # Total clicks
    cur.execute("SELECT COUNT(*) FROM clicks")
    total_clicks = cur.fetchone()[0]
    
    # Recent activity
    cur.execute("SELECT cliente_nombre, etapa, created_at FROM historial_mensajes ORDER BY id DESC LIMIT 5")
    recent_messages = [{"cliente": r[0], "etapa": r[1], "fecha": r[2]} for r in cur.fetchall()]
    
    conn.close()
    
    return {
        "total_sent": total_sent,
        "total_links": total_links,
        "total_clicks": total_clicks,
        "recent_messages": recent_messages
    }

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
