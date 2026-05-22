# 🔬 Multi-Agent Research System

An autonomous research pipeline built with **LangChain** and **Streamlit** that searches the web, scrapes sources, writes a report, and self-critiques it — all in one click.

---

## 🧠 How It Works

The pipeline runs 4 agents/chains in sequence:

```
🔍 Search Agent  →  📄 Reader Agent  →  ✍️ Writer Chain  →  🧠 Critic Chain
```

| Step | Agent | What it does |
|------|-------|--------------|
| 1 | **Search Agent** | Finds recent, reliable information about the topic from the web |
| 2 | **Reader Agent** | Picks the most relevant URL from search results and scrapes it for deeper content |
| 3 | **Writer Chain** | Synthesizes search results + scraped content into a structured report |
| 4 | **Critic Chain** | Evaluates the report for accuracy, completeness, and quality |

---

## 📁 Project Structure

```
MULTI-AGENT/
├── agents.py          # Defines search agent, reader agent, writer chain, critic chain
├── pipeline.py        # Orchestrates the full research pipeline
├── tools.py           # Custom tools (web search, scraping, etc.)
├── app.py             # Streamlit UI
├── requirements.txt   # Python dependencies
└── .env               # API keys (never commit this)
```

---

## ⚙️ Setup

### 1. Clone the repository
```bash
git clone https://github.com/YOUR_USERNAME/YOUR_REPO_NAME.git
cd YOUR_REPO_NAME
```

### 2. Create and activate a virtual environment
```bash
python -m venv .venv

# Windows
.venv\Scripts\activate

# macOS / Linux
source .venv/bin/activate
```

### 3. Install dependencies
```bash
pip install -r requirements.txt
```

### 4. Configure environment variables

Create a `.env` file in the project root:
```env
OPENAI_API_KEY=your_openai_api_key_here
TAVILY_API_KEY=your_tavily_api_key_here
```

> **Note:** Never commit your `.env` file. It is already listed in `.gitignore`.

---

## 🚀 Running the App

```bash
streamlit run app.py
```

Then open [http://localhost:8501](http://localhost:8501) in your browser.

To run the pipeline directly from the terminal (without UI):
```bash
python pipeline.py
```

---

## 🖥️ UI Overview

- Enter any research topic in the search bar
- Click **Run Pipeline** to start
- Watch the 4-step progress strip as each agent completes
- View outputs for each stage: search results, scraped content, full report, and critic feedback
- Download the final report as a `.txt` file

---

## 📦 Requirements

- Python 3.9+
- OpenAI API key
- Tavily API key (for web search)

Key libraries used:
- `langchain` — agent and chain orchestration
- `streamlit` — web UI
- `python-dotenv` — environment variable management

---

## 📄 License

MIT License — feel free to use and modify.
