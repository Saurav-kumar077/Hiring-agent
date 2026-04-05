# 🤖 GenoTek Autonomous Hiring Agent

Built for the **GenoTek AI Agent Developer Challenge**  
By **Saurav Singh** — [singhsaurav3k@gmail.com](mailto:singhsaurav3k@gmail.com)

---

## 🎯 What This Does

A fully autonomous hiring agent that addresses all 6 challenge requirements:

1. **Fetches applicants** from Internshala (API-ready architecture; mock data used — see note below)
2. **Scores & ranks** applicants using AI (Groq llama-3.3-70b)
3. **Runs multi-round autonomous chat interviews**
4. **Detects AI-generated/copied responses** using heuristic pattern analysis
5. **Learns from outcomes** via prompt-augmented Supabase memory
6. **Stores everything** in Supabase (Open Brain memory)

---

## ⚠️ Note on Internshala API

Internshala does not currently offer a public API. This project is built with a **plug-in-ready architecture** — swapping mock data for a real API requires changing a single function in `mock/applicants.py`. The agent pipeline, scoring, interviews, detection, and memory layers are all fully functional regardless of the data source.

---

## ⚡ Tech Stack

| Tool | Purpose |
|---|---|
| LangGraph | Agent pipeline orchestration |
| Groq (llama-3.3-70b) | AI scoring, interviewing, detection |
| Supabase | Persistent memory & data storage |
| Python | Core language |

---

## 🏗️ Architecture
```
[Internshala API / Mock Data]
       ↓
[Node 1] Fetch Applicants
       ↓
[Node 2] Score & Rank (AI-powered, Groq)
       ↓
[Node 3] Multi-round Interview Agent
       ↓
[Node 4] AI Detection Module (heuristic analysis)
       ↓
[Node 5] Prompt-Augmented Learning (Supabase Memory)
       ↓
[Node 6] Final Report
```

---

## 📁 Project Structure
```
genotek-hiring-agent/
├── agents/
│   ├── scorer.py           # Req #2: AI-powered scoring & ranking
│   ├── interviewer.py      # Req #3: Multi-round interview agent
│   ├── detector.py         # Req #4: AI-generated response detection
│   └── learner.py          # Req #5: Learn from outcomes
├── graph/
│   └── hiring_graph.py     # LangGraph pipeline (all nodes wired here)
├── db/
│   └── supabase_client.py  # Req #6: Supabase memory integration
├── mock/
│   └── applicants.py       # Mock applicant data (API-swap ready)
├── config/
│   └── settings.py         # Environment config
├── main.py                 # Entry point
├── requirements.txt
└── README.md
```

---

## 🚀 Setup & Run

### 1. Clone the repo
```bash
git clone https://github.com/Saurav-kumar077/Hiring-agent
cd Hiring-agent
```

### 2. Create virtual environment
```bash
python -m venv venv
venv\Scripts\activate        # Windows
# source venv/bin/activate   # Mac/Linux
```

### 3. Install dependencies
```bash
pip install -r requirements.txt
```

### 4. Set up environment variables

Create a `.env` file in the root directory:
```env
GROQ_API_KEY=your_groq_api_key
SUPABASE_URL=your_supabase_project_url
SUPABASE_ANON_KEY=your_supabase_anon_key
```

Get your keys from:
- Groq: [console.groq.com](https://console.groq.com)
- Supabase: [supabase.com](https://supabase.com)

### 5. Run the agent
```bash
python main.py
```

---

## 📊 Sample Output
```
🚀 GenoTek Autonomous Hiring Agent Starting...
⚡ Powered by LangGraph + Groq + Supabase

📥 [Node 1] Fetching Applicants...
✅ Fetched 5 applicants

📊 [Node 2] Scoring & Ranking...
#1 Sneha Reddy    — Score: 90/100
#2 Rahul Sharma   — Score: 80/100
#3 Vikram Singh   — Score: 80/100

🎙️  [Node 3] Running Interviews...
✅ Interview Complete! Score: 46.7/100

🕵️  [Node 4] AI Detection...
📊 Overall AI Probability: 86.7%
🚨 Flagged: YES ⚠️

🧠 [Node 5] Learning from Results...
✅ 3 learnings saved to Supabase!

✅ Pipeline Status: complete
```

---

## 🔌 Swapping in the Real Internshala API

When Internshala exposes an API, the integration point is a single function in `mock/applicants.py`:
```python
# Current (mock):
def get_mock_applicants():
    return [...]  # static list

# Replace with:
import requests

def get_real_applicants(job_id):
    response = requests.get(
        f"https://api.internshala.com/jobs/{job_id}/applicants",
        headers={"Authorization": f"Bearer {INTERNSHALA_API_KEY}"}
    )
    return response.json()["applicants"]
```

No other part of the pipeline needs to change.

---

## 🧠 Supabase Memory Schema

Run these in your Supabase SQL editor to set up the tables:
```sql
-- Applicants
CREATE TABLE applicants (
    id TEXT PRIMARY KEY,
    name TEXT,
    email TEXT,
    skills TEXT[],
    experience_years INTEGER,
    education TEXT,
    score NUMERIC,
    rank INTEGER,
    status TEXT DEFAULT 'pending',
    created_at TIMESTAMP DEFAULT NOW()
);

-- Interview Results
CREATE TABLE interviews (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    applicant_id TEXT REFERENCES applicants(id),
    applicant_name TEXT,
    round_scores NUMERIC[],
    final_score NUMERIC,
    ai_probability NUMERIC,
    is_flagged BOOLEAN,
    verdict TEXT,
    created_at TIMESTAMP DEFAULT NOW()
);

-- Agent Learnings (memory layer)
CREATE TABLE agent_learnings (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    insight TEXT,
    category TEXT,
    impact_score NUMERIC,
    created_at TIMESTAMP DEFAULT NOW()
);
```

---

## 🕵️ AI Detection Logic

The detector flags responses that exhibit patterns common in AI-generated text:

- Overly structured, templated answers
- Generic phrases: "leveraging", "I'm excited about", "passionate about"
- No personal or specific examples
- Excessively formal, polished language
- Repetitive sentence structures across answers

**Threshold:** AI probability ≥ 60% → flagged and rejected

> This is a heuristic-based approach — straightforward, interpretable, and tunable without needing a separate model.

---

## 🔁 How Learning Works

This implements **prompt-augmented memory** via Supabase:

1. After each pipeline run, the agent analyzes results using Groq
2. It generates structured insights (e.g., "candidates with ML skills scored higher in round 2")
3. Insights are saved to the `agent_learnings` table in Supabase
4. On the next run, past learnings are fetched and injected into the scoring and interview prompts
5. Over time, the agent's decisions are shaped by accumulated real-world outcomes

This is **Requirement #5 & #6** — learning from outcomes + Supabase memory.

---

## 👤 Built By

**Saurav Singh**  
For the GenoTek AI Agent Developer Challenge  
📧 [singhsaurav3k@gmail.com]