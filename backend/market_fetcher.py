"""
Market Fetcher — wraps the Polymarket Gamma API and CLOB API.
"""

import json
import requests
import logging

logger = logging.getLogger("dashboard.fetcher")

GAMMA_API = "https://gamma-api.polymarket.com"
CLOB_API = "https://clob.polymarket.com"


class MarketFetcher:
    def __init__(self):
        self._session = requests.Session()
        self._session.headers.update({"User-Agent": "PolymarketDashboard/1.0"})

    def get_markets(self, limit=30):
        try:
            resp = self._session.get(
                f"{GAMMA_API}/markets",
                params={
                    "limit": limit,
                    "active": "true",
                    "closed": "false",
                    "order": "liquidityNum",
                    "ascending": "false",
                },
                timeout=10,
            )
            resp.raise_for_status()
            return [self._normalize(m) for m in resp.json() if m]
        except Exception as e:
            logger.error(f"Fetch error: {e}")
            return []

    def get_market(self, market_id):
        try:
            resp = self._session.get(f"{GAMMA_API}/markets/{market_id}", timeout=10)
            resp.raise_for_status()
            return self._normalize(resp.json())
        except Exception:
            return None

    def get_orderbook(self, token_id):
        try:
            resp = self._session.get(
                f"{CLOB_API}/book",
                params={"token_id": token_id},
                timeout=5,
            )
            resp.raise_for_status()
            return resp.json()
        except Exception as e:
            return {"bids": [], "asks": [], "error": str(e)}

    def _normalize(self, raw):
        try:
            outcome_prices = raw.get("outcomePrices", "[]")
            if isinstance(outcome_prices, str):
                try:
                    outcome_prices = json.loads(outcome_prices)
                except json.JSONDecodeError:
                    outcome_prices = []

            price = float(outcome_prices[0]) if outcome_prices else 0

            clob_ids = raw.get("clobTokenIds", "[]")
            if isinstance(clob_ids, str):
                try:
                    clob_ids = json.loads(clob_ids)
                except json.JSONDecodeError:
                    clob_ids = []

            return {
                "id": raw.get("id", ""),
                "question": raw.get("question", ""),
                "price": round(price, 4),
                "no_price": round(1 - price, 4) if price else 0,
                "volume": float(raw.get("volume", 0) or 0),
                "liquidity": float(raw.get("liquidity", 0) or 0),
                "category": raw.get("category", ""),
                "end_date": raw.get("endDate", ""),
                "clob_token_ids": clob_ids,
                "image": raw.get("image", ""),
            }
        except Exception:
            return None
