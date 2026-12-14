import httpx
from fastapi import FastAPI
from pydantic import BaseModel
import logging
from typing import Literal
from fastapi.openapi.docs import get_swagger_ui_html
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates

# Create the application
app = FastAPI(title="PA-Agent")

# First endpoint
@app.get("/")
def home():
    return {
        "message": "Welcome to your PA-Agent!",
        "status": "online"
    }

# Health check
@app.get("/health")
def health_check():
    return {
        "status": "healthy"
    }

# Define the structure of a chat message
class ChatRequest(BaseModel):
    message: str


# Chat endpoint
@app.post("/chat")
async def chat(request: ChatRequest):        
    user_message =request.message

    async with httpx.AsyncClient(timeout=300.0) as client:
        payload = {
            "model": "qwen2:7b",
            "messages": [
                {
                    "role": "user",
                    "content": user_message,
                }
            ],
            "stream": False 
        }
        response = await client.post(
        "http://localhost:11434/api/chat",
            json=payload
    )
        response.raise_for_status()  # Raise an error for bad responses

    data = response.json()
        
    return {
        "user_message": user_message,
        "response": data["message"]["content"],
        "status": "success"
    }

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

@app.post("/chat")
async def chat(request: ChatRequest):
    user_message = request.message

    try:
        async with httpx.AsyncClient(timeout=300.0) as client:
            payload = {
                "model": "qwen2:7b",
                "messages": [
                    {
                        "role": "user",
                        "content": user_message,
                    }
                ],
                "stream": False
            }
            response = await client.post(
                "http://localhost:11434/api/chat",
                json=payload
            )
            response.raise_for_status()  # Raise an error for bad responses
    except Exception as e:
        logger.error(f"Error occurred during chat request: {e}")
        return {"status": "error", "message": "An error occurred during processing."}

# Define the templates directory
templates = Jinja2Templates(directory="templates")

# Define the Swagger UI endpoint
@app.get("/docs", include_in_schema=False)
async def get_swagger_ui_html():
    openapi_json = open("openapi.json").read()
    return get_swagger_ui_html(openapi_json=openapi_json, title="API Documentation")

# Define the Swagger UI directory
app.mount("/docs", StaticFiles(directory="docs"), name="docs")

# Define the API version
app.openapi_version = "1.0.0"
app.title = "PA-Agent API"
app.version = "1.0.0"

# Define the OpenAPI schema
openapi_schema = {
    "openapi": "3.0.0",
    "info": {
        "title": "PA-Agent API",
        "version": "1.0.0",
    },
    "paths": {
        "/": {
            "get": {
                "description": "Welcome message.",
                "responses": {
                    "200": {
                        "description": "Success",
                        "content": {
                            "application/json": {
                                "schema": {
                                    "type": "object",
                                    "properties": {
                                        "message": {"type": "string"},
                                        "status": {"type": "string"},
                                    }
                                }
                            }
                        }
                    }
                }
            }
        },
        "/health": {
            "get": {
                "description": "Health check.",
                "responses": {
                    "200": {
                        "description": "Healthy",
                        "content": {
                            "application/json": {
                                "schema": {
                                    "type": "object",
                                    "properties": {
                                        "status": {"type": "string"},
                                    }
                                }
                            }
                        }
                    }
                }
            }
        },
        "/chat": {
            "post": {
                "description": "Receive chat requests.",
                "request_body": {
                    "content": {
                        "application/json": {
                            "schema": {
                                "$ref": "#/components/schemas/ChatRequest"
                            }
                        }
                    },
                    "required": True,
                },
                "responses": {
                    "200": {
                        "description": "Success",
                        "content": {
                            "application/json": {
                                "schema": {
                                    "type": "object",
                                    "properties": {
                                        "user_message": {"type": "string"},
                                        "response": {"type": "string"},
                                        "status": {"type": "string"},
                                    }
                                }
                            }
                        }
                    }
                }
            }
        },
    },
    "components": {
        "schemas": {
            "ChatRequest": {
                "type": "object",
                "required": ["message"],
                "properties": {
                    "message": {"type": "string"}
                }
            }
        }
    },
}

# Add OpenAPI schema to your app
app.openapi = openapi_schema