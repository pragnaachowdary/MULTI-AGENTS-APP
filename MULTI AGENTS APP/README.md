# ⚡ ContentForge — Multi-Agent Content Generation Pipeline

> **5 AI Agents | 100% Free | Runs Locally | No paid APIs**

---

## 🏗 Project Structure

```
content-pipeline/
├── backend/
│   ├── agents.py          ← All 5 agent logic
│   ├── server.py          ← Flask REST API
│   └── requirements.txt   ← Python deps
├── frontend/
│   └── index.html         ← Full UI (open in browser)
├── .vscode/
│   └── launch.json        ← VS Code run config
└── README.md
```

---

## 🤖 The 5 Agents

| # | Agent | Role |
|---|-------|------|
| 1 | **Research Agent** | Extracts key facts, target audience, angles & trending subtopics |
| 2 | **Outline Agent** | Builds a structured content architecture from research |
| 3 | **Writer Agent** | Drafts a full 500–700 word article from the outline |
| 4 | **Editor Agent** | Fixes grammar, improves clarity, removes redundancy |
| 5 | **SEO Optimizer** | Generates meta title, description, keywords & SEO score |

---

## 🚀 Step-by-Step Setup in VS Code

### STEP 1 — Get a FREE Groq API Key

1. Go to **https://console.groq.com**
2. Sign up for free (no credit card needed)
3. Navigate to **API Keys** → click **Create API Key**
4. Copy the key (starts with `gsk_...`)

---

### STEP 2 — Open Project in VS Code

1. Open VS Code
2. Press `Ctrl+Shift+P` → type **"Open Folder"** → select `content-pipeline/`
3. VS Code opens the project

---

### STEP 3 — Create a Python Virtual Environment

Open the **VS Code Terminal** (`Ctrl+\``) and run:

```bash
# Navigate to backend folder
cd backend

# Create virtual environment
python -m venv venv

# Activate it:
# Windows:
venv\Scripts\activate
# Mac/Linux:
source venv/bin/activate
```

You'll see `(venv)` in the terminal prompt.

---

### STEP 4 — Install Dependencies

```bash
pip install -r requirements.txt
```

This installs:
- `groq` — Groq SDK (free LLM API)
- `flask` — lightweight web server
- `flask-cors` — allows browser to talk to server

---

### STEP 5 — Set Your API Key

**Option A: Terminal (recommended)**
```bash
# Windows:
set GROQ_API_KEY=gsk_your_key_here

# Mac/Linux:
export GROQ_API_KEY=gsk_your_key_here
```

**Option B: Edit `.vscode/launch.json`**
Replace `"your_groq_api_key_here"` with your actual key.

---

### STEP 6 — Start the Flask Server

**Option A: Terminal**
```bash
python server.py
```

**Option B: VS Code Debugger**
1. Press `F5` or click the **Run** button
2. Select **"Run Flask Server"**

You should see:
```
🚀 Server running on http://localhost:5000
```

---

### STEP 7 — Open the Frontend

1. In VS Code, install the **"Live Server"** extension (optional) OR
2. Simply open `frontend/index.html` in your browser:
   - **File → Open File → index.html**
   - Or drag the file into Chrome/Firefox

---

### STEP 8 — Run the Pipeline!

1. Type any topic in the search box
2. Click **▶ Run Pipeline**
3. Watch all 5 agents activate and generate your content!

---

## 🔧 Troubleshooting

| Problem | Solution |
|---------|----------|
| `GROQ_API_KEY not set` | Run `export GROQ_API_KEY=gsk_...` in terminal |
| `Connection refused` | Make sure Flask server is running (`python server.py`) |
| `CORS error` | flask-cors is installed — restart the server |
| `ModuleNotFoundError` | Activate venv and run `pip install -r requirements.txt` |
| Slow responses | Free Groq tier has rate limits — wait a few seconds and retry |

---

## 🛠 Customize

- **Change model**: Edit `MODEL = "llama3-8b-8192"` in `agents.py`
  - Free Groq models: `llama3-8b-8192`, `llama3-70b-8192`, `mixtral-8x7b-32768`
- **Add more agents**: Add new functions in `agents.py` and call them in `run_pipeline()`
- **Change port**: Set `PORT=3000 python server.py`

---

## 📦 Free Resources Used

| Resource | Purpose | Cost |
|----------|---------|------|
| [Groq](https://console.groq.com) | LLM API (Llama 3) | FREE |
| Flask | Python web server | FREE |
| Plain HTML/CSS/JS | Frontend | FREE |

---

## 📄 API Endpoints

```
GET  /                    → Health check
POST /api/generate        → Run full 5-agent pipeline
POST /api/agent/research  → Run Research Agent only
POST /api/agent/outline   → Run Outline Agent only
POST /api/agent/writer    → Run Writer Agent only
POST /api/agent/editor    → Run Editor Agent only
POST /api/agent/seo       → Run SEO Agent only
```

Example curl:
```bash
curl -X POST http://localhost:5000/api/generate \
  -H "Content-Type: application/json" \
  -d '{"topic": "artificial intelligence in healthcare"}'
```