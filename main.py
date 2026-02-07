# main.py - ENHANCED VERSION
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
import time
import json
from database import db

# Create FastAPI app
app = FastAPI(
    title="Arabic Vocabulary API",
    version="1.0.0",
    docs_url="/docs",
    redoc_url="/redoc"
)

# ⭐⭐ IMPROVED CORS SETTINGS ⭐⭐
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Allows all origins
    allow_credentials=True,
    allow_methods=["GET", "POST", "PUT", "DELETE", "OPTIONS"],  # Explicit methods
    allow_headers=["*"],
    expose_headers=["*"],
    max_age=3600,
)

# Add request timing middleware
@app.middleware("http")
async def add_process_time_header(request, call_next):
    start_time = time.time()
    response = await call_next(request)
    process_time = time.time() - start_time
    response.headers["X-Process-Time"] = str(process_time)
    return response

@app.get("/", include_in_schema=False)
def root():
    return JSONResponse(
        content={
            "message": "🎯 Arabic Vocabulary API",
            "status": "online",
            "endpoints": {
                "categories": "GET /categories",
                "words_by_category": "GET /categories/{id}/words",
                "docs": "GET /docs",
                "health": "GET /health"
            },
            "timestamp": time.time()
        },
        status_code=200
    )

@app.get("/categories")
def get_categories():
    """Get all vocabulary categories"""
    try:
        print("📋 Fetching categories from database...")
        categories = db.get_categories()
        
        if not categories:
            return JSONResponse(
                content={"error": "No categories found", "data": []},
                status_code=200
            )
        
        print(f"✅ Returning {len(categories)} categories")
        return JSONResponse(
            content={
                "success": True,
                "count": len(categories),
                "data": categories,
                "timestamp": time.time()
            },
            status_code=200
        )
        
    except Exception as e:
        print(f"❌ Error: {e}")
        return JSONResponse(
            content={"error": str(e), "success": False},
            status_code=500
        )

@app.get("/categories/{category_id}/words")
def get_words_by_category(category_id: int):
    """Get all words in a specific category"""
    try:
        print(f"📋 Fetching words for category {category_id}...")
        words = db.get_words_by_category(category_id)
        
        if not words:
            return JSONResponse(
                content={
                    "error": f"No words found for category {category_id}",
                    "data": [],
                    "success": True
                },
                status_code=200
            )
        
        print(f"✅ Returning {len(words)} words")
        return JSONResponse(
            content={
                "success": True,
                "count": len(words),
                "category_id": category_id,
                "data": words,
                "timestamp": time.time()
            },
            status_code=200
        )
        
    except Exception as e:
        print(f"❌ Error: {e}")
        return JSONResponse(
            content={"error": str(e), "success": False},
            status_code=500
        )

@app.get("/health")
def health_check():
    """Health check endpoint"""
    try:
        # Test database connection
        test = db.get_categories()
        return {
            "status": "healthy",
            "database": "connected",
            "categories_count": len(test),
            "timestamp": time.time()
        }
    except Exception as e:
        return {
            "status": "unhealthy",
            "database": "disconnected",
            "error": str(e),
            "timestamp": time.time()
        }

# Simple echo endpoint for testing
@app.get("/test")
def test_endpoint():
    return {"message": "API is working!", "timestamp": time.time()}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)