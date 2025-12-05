# main.py

from fastapi import FastAPI, Request, HTTPException
from fastapi.responses import HTMLResponse, JSONResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from fastapi.middleware.cors import CORSMiddleware
import uvicorn
import os
import json
from dotenv import load_dotenv
from app.chat_engine import ChatEngine
import logging


# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


# Load environment variables
load_dotenv()


# Initialize app
app = FastAPI(title="Real Estate Chatbot")

# Add CORS middleware to allow requests from Canva websites
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "*",  # Allow all origins (for development)
        # In production, replace with specific domains:
        # "https://your-canva-site.com",
        # "https://*.canva.com",
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# Mount static files
app.mount("/static", StaticFiles(directory="static"), name="static")


# Setup templates
templates = Jinja2Templates(directory="templates")


# Initialize chat engine
chat_engine = ChatEngine()


@app.get("/", response_class=HTMLResponse)
async def home(request: Request):
    """Serve the main chat interface"""
    return templates.TemplateResponse("chat.html", {"request": request})


@app.post("/api/chat")
async def chat_endpoint(request: Request):
    """Handle chat messages with better error handling"""
    try:
        data = await request.json()
        message = data.get("message", "").strip()
        session_id = data.get("session_id", "default")
        
        logger.info(f"Received message from {session_id}: {message[:50]}...")
        
        if not message:
            return JSONResponse({
                "response": "Please enter a message.",
                "success": False
            })
        
        # Ensure message isn't too long
        if len(message) > 500:
            return JSONResponse({
                "response": "Message is too long. Please keep it under 500 characters.",
                "success": False
            })
        
        # Get response from chat engine
        response = await chat_engine.process_message(
            message=message,
            session_id=session_id
        )
        
        logger.info(f"Response generated for {session_id}")
        
        return JSONResponse({
            "response": response,
            "session_id": session_id,
            "success": True
        })
        
    except json.JSONDecodeError:
        logger.error("Invalid JSON received")
        return JSONResponse({
            "error": "Invalid JSON format",
            "success": False
        }, status_code=400)
        
    except Exception as e:
        logger.error(f"Server error: {e}", exc_info=True)
        return JSONResponse({
            "response": f"I'm having trouble processing your request: {str(e)[:100]}",
            "success": False
        }, status_code=500)


@app.get("/api/clear/{session_id}")
async def clear_chat(session_id: str):
    """Clear chat history for a session"""
    try:
        chat_engine.clear_conversation(session_id)
        return JSONResponse({
            "message": "Chat cleared",
            "success": True
        })
    except Exception as e:
        return JSONResponse({
            "error": str(e),
            "success": False
        }, status_code=500)


if __name__ == "__main__":
    # For production, use PORT from environment variable (Railway, Render, etc.)
    port = int(os.getenv("PORT", 8001))
    uvicorn.run("main:app", host="0.0.0.0", port=port)

