from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from routes import tsp_routes, knapsack_routes, matching_routes

app = FastAPI(
    title="Combinatorial Optimization API",
    description="API for solving TSP, Knapsack, and Matching problems with various algorithms",
    version="1.0.0"
)

# Add CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000", "http://127.0.0.1:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include problem-specific routers
app.include_router(tsp_routes.router, prefix="/tsp", tags=["TSP"])
app.include_router(knapsack_routes.router, prefix="/knapsack", tags=["Knapsack"])
app.include_router(matching_routes.router, prefix="/matching", tags=["Matching"])

@app.get("/")
def home():
    return {
        "message": "Welcome to Combinatorial Optimization API",
        "version": "1.0.0",
        "endpoints": {
            "tsp": "/tsp",
            "knapsack": "/knapsack", 
            "matching": "/matching"
        }
    }

@app.get("/health")
def health_check():
    return {"status": "healthy"}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
