# 🤖 GenoTek Autonomous Hiring Agent

Built for GenoTek's AI Agent Developer Challenge

---

## 🎯 What This Does

A fully autonomous hiring agent that:
1. Fetches applicants from Internshala (API-ready, mock data for demo)
2. Scores & ranks 1000+ applicants using AI
3. Runs multi-round autonomous chat interviews
4. Detects AI-generated/copied responses
5. Learns from outcomes & improves over time
6. Saves everything to Supabase (Open Brain memory)

---

## ⚡ Tech Stack

| Tool | Purpose |
|------|---------|
| LangGraph | Agent pipeline orchestration |
| Groq (llama-3.3-70b) | AI scoring, interviewing, detection |
| Supabase | Memory & data storage |
| Python | Core language |

---

## 🏗️ Architecture
```
[Internshala API]
       ↓
[Node 1] Fetch Applicants
       ↓
[Node 2] Score & Rank (AI-powered)
       ↓
[Node 3] Multi-round Interview Agent
       ↓
[Node 4] AI Detection Module
       ↓
[Node 5] Learn & Improve (Supabase Memory)
       ↓
[Node 6] Final Report
```

---

## 📁 Project Structure
```
genotek-hiring-agent/
├── agents/
│   ├── scorer.py           # Requirement #2: Score & rank
│   ├── interviewer.py      # Requirement #3: Multi-round interviews
│   ├── detector.py         # Requirement #4: AI detection
│   └── learner.py          # Requirement #5: Learn from outcomes
├── graph/
│   └── hiring_graph.py     # LangGraph pipeline
├── db/
│   └── supabase_client.py  # Requirement #6: Supabase memory
├── mock/
│   └── applicants.py       # Mock Internshala data
├── config/
│   └── settings.py         # Configuration
├── main.py                 # Entry point
└── README.md
```

---

## 🚀 Setup & Run

### 1. Clone the repo
```bash
git clone https://github.com/yourusername/genotek-hiring-agent
cd genotek-hiring-agent
```

### 2. Create virtual environment
```bash
python -m venv venv
venv\Scripts\activate
```

### 3. Install dependencies
```bash
pip install -r requirements.txt
```

### 4. Setup environment variables
```bash
# Create .env file and add:
GROQ_API_KEY=your_groq_key
SUPABASE_URL=your_supabase_url
SUPABASE_ANON_KEY=your_supabase_anon_key
```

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

## 🔌 Internshala API Integration

Internshala does not provide a public API currently.
Mock data is used for this demo. Real integration is plug-in ready:
```python
# In mock/applicants.py
# Replace get_mock_applicants() with:

import requests

def get_real_applicants(job_id):
    response = requests.get(
        f"https://api.internshala.com/jobs/{job_id}/applicants",
        headers={"Authorization": f"Bearer {INTERNSHALA_API_KEY}"}
    )
    return response.json()["applicants"]
```

---

## 🧠 Supabase Memory Schema
```sql
-- Applicants table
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

-- Interview Results table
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

-- Agent Learnings table
CREATE TABLE agent_learnings (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    insight TEXT,
    category TEXT,
    impact_score NUMERIC,
    created_at TIMESTAMP DEFAULT NOW()
);
```

---

## 🔁 How Learning Works

Every time the agent runs:
1. It analyzes results from current round
2. Generates new insights using Groq AI
3. Saves insights to Supabase `agent_learnings` table
4. Next run fetches previous learnings and improves decisions

This is **Requirement #5 & #6** — Learn from outcomes + Supabase memory.

---

## 🕵️ AI Detection Logic

The agent detects AI-generated responses by checking:
- Too perfectly structured answers
- Generic phrases like "leveraging", "I'm excited about"
- No personal specific examples
- Overly formal and polished language
- Repetitive sentence structures

Threshold: **60% AI probability = Flagged & Rejected**

---

## 👤 Built By

**Saurav Singh**  
For GenoTek AI Agent Developer Challenge  
Contact: singhsaurav3k@gmail.com