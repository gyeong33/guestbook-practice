import os
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from supabase import create_client, Client

app = FastAPI()

# CORS 설정
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

# ★ 환경 변수에서 Supabase 주소와 키를 안전하게 불러옴
SUPABASE_URL = os.environ.get("SUPABASE_URL", "https://cctyxbfapwvafpokkoug.supabase.co")
SUPABASE_KEY = os.environ.get("SUPABASE_KEY", "")

supabase: Client = create_client(SUPABASE_URL, SUPABASE_KEY)

@app.get("/health")
def health_check():
    return {"status": "ok"}

@app.get("/api/messages")
def get_messages():
    response = supabase.table("messages").select("*").order("id").execute()
    return {"messages": response.data}

@app.post("/api/messages")
def create_message(content: str):
    response = supabase.table("messages").insert({"content": content}).execute()
    return {"message": "DB 저장 완료", "data": response.data}