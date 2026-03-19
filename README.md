<div align="center">

# 📊 Polymarket Dashboard

**Real-time prediction market monitoring dashboard**

A lightweight, modern dashboard for tracking live [Polymarket](https://polymarket.com) markets with prices, volume, and liquidity data.

[![Python 3.10+](https://img.shields.io/badge/python-3.10+-blue.svg)](https://python.org)
[![License: MIT](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)

</div>

---

## ⚡ Features

- **Live market prices** — YES/NO prices with visual indicators
- **Volume & liquidity** — Real-time trading metrics
- **Category filtering** — Browse by politics, crypto, sports, etc.
- **Search** — Instant search across all active markets
- **Auto-refresh** — Updates every 30 seconds
- **Dark mode** — Modern glassmorphism design
- **Responsive** — Works on desktop and mobile

---

## 🚀 Quick Start

```bash
git clone https://github.com/michealimuse777/polymarket-dashboard.git
cd polymarket-dashboard
pip install -r requirements.txt
uvicorn backend.api:app --port 8001 --reload
```

Open [http://localhost:8001](http://localhost:8001) in your browser.

---

## 🏗️ Architecture

```
polymarket-dashboard/
├── backend/
│   ├── api.py              # FastAPI endpoints
│   └── market_fetcher.py   # Gamma + CLOB API wrapper
├── frontend/
│   ├── index.html          # Dashboard UI
│   ├── styles.css          # Dark-mode glassmorphism CSS
│   └── dashboard.js        # Live data rendering
└── requirements.txt
```

### API Endpoints

| Endpoint | Description |
|---|---|
| `GET /markets?limit=30` | Active markets sorted by liquidity |
| `GET /market/{id}` | Single market details |
| `GET /orderbook?token_id=X` | CLOB orderbook data |
| `GET /stats` | Aggregate statistics |
| `GET /docs` | Interactive Swagger docs |

---

## 🔌 Data Sources

| API | Purpose |
|---|---|
| **Gamma API** | Market metadata, prices, volume |
| **CLOB API** | Orderbook depth, token data |

No authentication required for read-only data.

---

## 📄 License

MIT
