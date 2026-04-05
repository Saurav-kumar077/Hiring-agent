from groq import Groq
from config.settings import GROQ_API_KEY, GROQ_MODEL
from db.supabase_client import save_learning, get_all_learnings
import json

client = Groq(api_key=GROQ_API_KEY)

def learn_from_results(ranked_applicants, interview_results, detection_results):
    """
    Requirement #5: Learn from outcomes & improve over time
    Analyzes results and saves insights to Supabase memory
    """
    print("\n🧠 Agent Learning from Results...")
    print("-" * 40)

    # Prepare summary for AI to analyze
    summary = []
    for i, result in enumerate(interview_results):
        detection = detection_results[i]
        summary.append({
            "name": result["applicant_name"],
            "interview_score": result["final_score"],
            "ai_probability": detection["avg_ai_probability"],
            "is_flagged": detection["is_flagged"],
            "round_scores": result["round_scores"]
        })

    # Fetch previous learnings from Supabase memory
    previous_learnings = get_all_learnings()
    prev_insights = [l["insight"] for l in previous_learnings] if previous_learnings else []

    prompt = f"""
You are an AI hiring agent that learns from each hiring round to improve future decisions.

This round's results:
{json.dumps(summary, indent=2)}

Previous learnings from memory:
{json.dumps(prev_insights, indent=2) if prev_insights else "No previous learnings yet"}

Based on these results, generate 3 new insights to improve future hiring.
Focus on: scoring patterns, interview quality, AI detection accuracy.

Reply ONLY in this JSON format, nothing else:
{{
    "learnings": [
        {{
            "insight": "<specific actionable insight>",
            "category": "<scoring | interview | detection>",
            "impact_score": <1-10>
        }},
        {{
            "insight": "<specific actionable insight>",
            "category": "<scoring | interview | detection>",
            "impact_score": <1-10>
        }},
        {{
            "insight": "<specific actionable insight>",
            "category": "<scoring | interview | detection>",
            "impact_score": <1-10>
        }}
    ]
}}
"""

    response = client.chat.completions.create(
        model=GROQ_MODEL,
        messages=[{"role": "user", "content": prompt}],
        temperature=0.4
    )

    result = json.loads(response.choices[0].message.content)

    # Save each learning to Supabase memory
    for learning in result["learnings"]:
        save_learning(
            insight=learning["insight"],
            category=learning["category"],
            impact_score=learning["impact_score"]
        )
        print(f"\n  📌 [{learning['category'].upper()}] {learning['insight']}")
        print(f"     Impact Score: {learning['impact_score']}/10")

    print(f"\n✅ {len(result['learnings'])} learnings saved to Supabase memory!")
    return result["learnings"]