from fastapi import FastAPI
from routers import tryon
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI(title="Gen AI Home Interior Designer API")

# Allow frontend to connect
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # or ["http://localhost:5173"] if needed
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include your API router
app.include_router(tryon.router, prefix="/api")

# ✅ Add this simple test route
@app.get("/")
def root():
    return {"message": "✅ Backend is running successfully!"}
