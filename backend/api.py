"""
Polymarket Dashboard API — FastAPI backend for live market monitoring.

Endpoints:
    GET /markets     — Active markets with prices and volume
    GET /market/{id} — Single market details
    GET /orderbook   — Orderbook for a token
    GET /stats       — Dashboard statistics

Usage:
    uvicorn backend.api:app --port 8001 --reload
"""

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse
from backend.market_fetcher import MarketFetcher
import os

app = FastAPI(
    title="Polymarket Dashboard",
    description="Real-time prediction market monitoring",
    version="1.0.0",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

fetcher = MarketFetcher()

# Serve frontend
FRONTEND_DIR = os.path.join(os.path.dirname(os.path.dirname(__file__)), "frontend")
if os.path.exists(FRONTEND_DIR):
    app.mount("/static", StaticFiles(directory=FRONTEND_DIR), name="static")


@app.get("/")
async def root():
    index = os.path.join(FRONTEND_DIR, "index.html")
    if os.path.exists(index):
        return FileResponse(index)
    return {"message": "Polymarket Dashboard API", "docs": "/docs"}


@app.get("/markets")
async def get_markets(limit: int = 30, category: str = None):
    """Get active markets sorted by liquidity."""
    markets = fetcher.get_markets(limit=limit)
    if category:
        markets = [m for m in markets if category.lower() in (m.get("category", "") or "").lower()]
    return markets


@app.get("/market/{market_id}")
async def get_market(market_id: str):
    """Get details for a specific market."""
    market = fetcher.get_market(market_id)
    if not market:
        raise HTTPException(404, "Market not found")
    return market


@app.get("/orderbook")
async def get_orderbook(token_id: str):
    """Get orderbook for a CLOB token."""
    ob = fetcher.get_orderbook(token_id)
    return ob


@app.get("/stats")
async def get_stats():
    """Get dashboard statistics."""
    markets = fetcher.get_markets(limit=100)
    total_volume = sum(m.get("volume", 0) for m in markets)
    total_liquidity = sum(m.get("liquidity", 0) for m in markets)
    categories = {}
    for m in markets:
        cat = m.get("category", "Other") or "Other"
        categories[cat] = categories.get(cat, 0) + 1

    return {
        "total_markets": len(markets),
        "total_volume": round(total_volume, 2),
        "total_liquidity": round(total_liquidity, 2),
        "categories": categories,
    }
