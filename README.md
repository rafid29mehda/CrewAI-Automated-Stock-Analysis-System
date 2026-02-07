# Stock Analysis Crew

Multi-agent AI system that analyzes stocks using CrewAI and Groq. Four specialized AI agents work sequentially to deliver a professional investment report.

## Agents

| Agent | Role | Data Source |
|-------|------|-------------|
| Research Analyst | Current price, historical trends, volatility | yfinance |
| Financial Analyst | Fundamentals, valuation, margins, growth | yfinance |
| News Monitor | Latest news, sentiment analysis | yfinance |
| Investment Advisor | Synthesizes all data into buy/hold/sell recommendation | Agent outputs |

## Setup

### 1. Clone & Create Virtual Environment

```bash
git clone https://github.com/rafid29mehda/CrewAI-Automated-Stock-Analysis-System.git
cd CrewAI-Automated-Stock-Analysis-System
python3 -m venv .venv
source .venv/bin/activate
```

### 2. Install Dependencies

```bash
pip install -r requirements.txt
```

### 3. Get a Groq API Key (Free)

- Go to [https://console.groq.com/keys](https://console.groq.com/keys)


### 4. Run the Analysis

```bash
python main.py
```

Enter a stock ticker when prompted (e.g., `AAPL`, `MSFT`, `TSLA`, `GOOGL`).

The analysis takes 2-5 minutes. A markdown report is saved automatically.

## Project Structure

```
├── main.py              # Entry point
├── crew.py              # Crew definition (agents, tasks, LLM)
├── tools/
│   └── stock_tools.py   # 4 yfinance-based stock data tools
├── config/
│   ├── agents.yaml      # Agent definitions (role, goal, backstory)
│   └── tasks.yaml       # Task definitions with context chaining
├── requirements.txt     # Dependencies
├── .env.example         # Environment template
├── README.md
└── .gitignore
```

## Output

The system generates a professional markdown report with:

- **Executive Summary** - Rating (Strong Buy/Buy/Hold/Sell), target price
- **Investment Thesis** - Core reasoning for the recommendation
- **Financial Highlights** - Key metrics and valuation assessment
- **Catalysts** - Positive drivers for the stock
- **Risk Assessment** - Key risks and mitigating factors
- **Conclusion** - Actionable 6-12 month outlook

Reports are saved as `stock_analysis_{TICKER}_{TIMESTAMP}.md`.


## Technologies

- [CrewAI](https://crewai.com/) - Multi-agent orchestration framework
- [Groq](https://groq.com/) - Ultra-fast LLM inference (free tier)
- [yfinance](https://github.com/ranaroussi/yfinance) - Yahoo Finance data (no API key needed)
