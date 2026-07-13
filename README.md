# ✈️ Airfairy — AI-Powered Airfare Deal Finder

> Airfairy is an agentic AI application that finds you the best flight deals by combining the reasoning power of Claude (Anthropic) with live flight data from Google Flights — all through a simple conversational interface.

---

## 🪄 What It Does

Just type a plain-English query like:

```
Find the cheapest flights from LAX to JFK on August 10th 2026
```

Airfairy will:
1. Use Claude AI to understand your intent and extract travel details
2. Search live Google Flights data via SerpApi
3. Compare and rank results by price and travel time
4. Return a clean, readable summary of the top deals

No forms to fill. No dropdowns to navigate. Just ask.

---

## 🎬 Demo

```
✈  Airfairy — AI Airfare Deal Finder

Your query: Find cheapest flights from LAX to JFK on August 10th 2026

Searching... please wait.

✈  Top Flight Deals for: Find cheapest flights from LAX to JFK on August 10th 2026
==================================================

#1  Delta Air Lines — $189
    Duration: 5h 20m | Nonstop

#2  American Airlines — $204
    Duration: 5h 35m | Nonstop

#3  JetBlue — $217
    Duration: 5h 45m | Nonstop

#4  United Airlines — $231
    Duration: 8h 10m | 1 stop(s)

#5  Spirit Airlines — $148
    Duration: 11h 25m | 1 stop(s)
```

---

## 🏗️ Architecture

```
User Query (CLI)
      │
      ▼
┌─────────────────────────────┐
│   Orchestrator              │
│   (orchestrator.py)         │
│                             │
│  Claude AI (claude-sonnet)  │◄──► Tool: search_flights
│  • Parses natural language  │         (SerpApi / Google Flights)
│  • Decides which tools      │
│    to call                  │
│  • Runs agentic loop        │
└─────────────────────────────┘
      │
      ▼
┌─────────────────────────────┐
│   Price Comparator          │
│   (tools.py)                │
│   Sorts by price + duration │
└─────────────────────────────┘
      │
      ▼
┌─────────────────────────────┐
│   Formatter                 │
│   (formatter.py)            │
│   Human-readable output     │
└─────────────────────────────┘
```

---

## 🛠️ Technology Stack

| Component | Technology | Purpose |
|---|---|---|
| AI Orchestrator | Anthropic Claude API (`claude-sonnet-4-6`) | Natural language understanding, tool-use / agentic reasoning |
| Flight Data | SerpApi (Google Flights engine) | Live airfare search |
| Web Scraping | BeautifulSoup + Requests | Fallback data retrieval |
| Secret Management | python-dotenv | Secure API key handling |
| Parallelism | ThreadPoolExecutor | Concurrent flight searches |
| Language | Python 3.11+ | Core application |
| Hosting | Railway.app | Cloud deployment |

---

## 📁 Project Structure

```
airfairy/
├── .env                  # API keys (never committed to Git)
├── .gitignore            # Excludes .env, venv, __pycache__
├── requirements.txt      # Python dependencies
├── main.py               # Entry point — run this to start
└── agent/
    ├── __init__.py
    ├── orchestrator.py   # Agentic loop — Claude + tool calls
    ├── tools.py          # search_flights, compare_and_rank
    └── formatter.py      # Human-readable output formatting
```

---

## ⚡ Quick Start

### 1. Clone the repository

```bash
git clone https://github.com/YOUR_USERNAME/airfairy.git
cd airfairy
```

### 2. Create and activate a virtual environment

```bash
python -m venv venv

# Windows
venv\Scripts\activate

# Mac / Linux
source venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Set up your API keys

Create a `.env` file in the root folder:

```
ANTHROPIC_API_KEY=sk-ant-your-key-here
SERPAPI_KEY=your-serpapi-key-here
```

> **Get your keys:**
> - Anthropic API key → [console.anthropic.com](https://console.anthropic.com)
> - SerpApi key → [serpapi.com](https://serpapi.com)

### 5. Run the agent

```bash
python main.py
```

---

## 💬 Example Queries

```
Find the cheapest nonstop flights from SFO to ORD on July 20th 2026
What are the best round-trip deals from BOS to MIA in August?
Cheapest flights from JFK to LHR next month
Find me flights under $200 from LAX to SEA on September 5th 2026
```

---

## 🔑 Key Concepts Demonstrated

This project showcases several real-world AI engineering skills:

- **Agentic AI loop** — Claude autonomously decides which tools to call, observes results, and iterates
- **Tool use / Function calling** — structured tool definitions with JSON schema that Claude invokes at runtime
- **Prompt engineering** — system prompt that reliably extracts IATA codes and date formats from free-text
- **Parallel API calls** — `ThreadPoolExecutor` runs multiple flight searches concurrently for faster results
- **Secure secret management** — API keys stored in `.env`, excluded from version control via `.gitignore`
- **Error handling** — SerpApi errors surfaced visibly; one-way vs round-trip trip type handled correctly

---

## 💰 Running Cost

| Service | Free Tier | Typical Monthly Cost |
|---|---|---|
| Anthropic Claude API | $5 credit (new accounts) | ~$5–10 |
| SerpApi | 100 searches/month free | $0 (free tier) |
| Railway.app (hosting) | Free trial | ~$5 |
| **Total** | | **~$10–15/month** |

---

## 🚀 Deployment (Railway.app)

1. Push this repo to GitHub
2. Go to [railway.app](https://railway.app) → New Project → Deploy from GitHub
3. Select this repository
4. Add environment variables: `ANTHROPIC_API_KEY` and `SERPAPI_KEY`
5. Railway auto-detects Python and deploys

---

## 🔭 Roadmap

- [ ] Price alert emails when fares drop below a target (SendGrid)
- [ ] Web UI with Streamlit
- [ ] Multi-turn conversation memory ("make it nonstop", "try a week later")
- [ ] Amadeus API integration for official airline data
- [ ] AWS Lambda deployment for serverless execution
- [ ] Result caching with SQLite to reduce API calls

---

## 🤝 Contributing

Pull requests are welcome. For major changes, please open an issue first to discuss what you'd like to change.

---

## 📄 License

[MIT](LICENSE)

---

## 👤 Author

Built as a portfolio project to demonstrate hands-on agentic AI development skills.

- AWS AI Practitioner Certified
- Built with Anthropic Claude API, SerpApi, Python
