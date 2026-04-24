from pathlib import Path
from typing import Dict, Any
import os
import json

from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles
import httpx

from database import init_db, get_board, update_board

ROOT = Path(__file__).resolve().parent

app = FastAPI(title="Kanban Studio Backend")

# Initialize database on startup
@app.on_event("startup")
def startup_event():
    init_db()


@app.get("/api/ping")
def ping() -> dict:
    return {"status": "ok", "message": "pong"}


@app.get("/api/board")
def read_board() -> Dict[str, Any]:
    board = get_board()
    if not board:
        raise HTTPException(status_code=404, detail="Board not found")
    return board


@app.patch("/api/board")
def update_board_data(board: Dict[str, Any]) -> dict:
    if not update_board(1, board):
        raise HTTPException(status_code=404, detail="Board not found")
    return {"status": "ok"}


@app.post("/api/ai/check")
def ai_check(data: Dict[str, str]) -> dict:
    prompt = data.get("prompt", "")
    if not prompt:
        raise HTTPException(status_code=400, detail="Prompt required")
    
    api_key = os.getenv("OPENROUTER_API_KEY")
    if not api_key:
        raise HTTPException(status_code=500, detail="AI service not configured")
    
    try:
        response = httpx.post(
            "https://openrouter.ai/api/v1/chat/completions",
            headers={
                "Authorization": f"Bearer {api_key}",
                "Content-Type": "application/json",
            },
            json={
                "model": "openai/gpt-4o-mini",
                "messages": [{"role": "user", "content": prompt}],
            },
            timeout=30.0,
        )
        response.raise_for_status()
        data = response.json()
        return {"response": data["choices"][0]["message"]["content"]}
    except httpx.HTTPError as e:
        raise HTTPException(status_code=500, detail=f"AI request failed: {str(e)}")


@app.post("/api/ai/chat")
def ai_chat(data: Dict[str, Any]) -> dict:
    prompt = data.get("prompt", "")
    board = data.get("board")
    if not prompt:
        raise HTTPException(status_code=400, detail="Prompt required")
    
    api_key = os.getenv("OPENROUTER_API_KEY")
    if not api_key:
        raise HTTPException(status_code=500, detail="AI service not configured")
    
    # Build context
    context = f"Current Kanban board state:\n{board}\n\nUser question: {prompt}\n\nRespond with a JSON object containing 'response' (your answer) and optionally 'board_updates' (a partial board object to merge)."
    
    try:
        response = httpx.post(
            "https://openrouter.ai/api/v1/chat/completions",
            headers={
                "Authorization": f"Bearer {api_key}",
                "Content-Type": "application/json",
            },
            json={
                "model": "openai/gpt-4o-mini",
                "messages": [{"role": "user", "content": context}],
                "response_format": {"type": "json_object"},
            },
            timeout=30.0,
        )
        response.raise_for_status()
        data = response.json()
        content = data["choices"][0]["message"]["content"]
        
        # Parse JSON response
        try:
            parsed = json.loads(content)
            response_text = parsed.get("response", "")
            board_updates = parsed.get("board_updates")
            
            # If there are board updates, apply them
            if board_updates:
                current_board = get_board()
                if current_board:
                    # Merge updates
                    updated_board = {**current_board, **board_updates}
                    update_board(1, updated_board)
            
            return {"response": response_text, "board_updated": bool(board_updates)}
        except json.JSONDecodeError:
            # Fallback if not JSON
            return {"response": content, "board_updated": False}
    except httpx.HTTPError as e:
        raise HTTPException(status_code=500, detail=f"AI request failed: {str(e)}")


# Mount static files AFTER API routes so API routes take precedence
app.mount("/", StaticFiles(directory=ROOT / "static", html=True), name="static")


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
