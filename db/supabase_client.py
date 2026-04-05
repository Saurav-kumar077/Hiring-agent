from supabase import create_client
from config.settings import SUPABASE_URL, SUPABASE_ANON_KEY

supabase = create_client(SUPABASE_URL, SUPABASE_ANON_KEY)

def save_applicant(applicant, score, rank):
    """Save applicant with score to Supabase"""
    data = {
        "id": applicant["id"],
        "name": applicant["name"],
        "email": applicant["email"],
        "skills": applicant["skills"],
        "experience_years": applicant["experience_years"],
        "education": applicant["education"],
        "score": score,
        "rank": rank,
        "status": "pending"
    }
    supabase.table("applicants").upsert(data).execute()
    print(f"  💾 Saved {applicant['name']} to Supabase")


def save_interview(result, detection):
    """Save interview result + AI detection to Supabase"""
    data = {
        "applicant_id": result["applicant_id"],
        "applicant_name": result["applicant_name"],
        "round_scores": result["round_scores"],
        "final_score": result["final_score"],
        "ai_probability": detection["avg_ai_probability"],
        "is_flagged": detection["is_flagged"],
        "verdict": "Rejected" if detection["is_flagged"] else "Proceeding"
    }
    supabase.table("interviews").insert(data).execute()
    print(f"  💾 Saved interview for {result['applicant_name']} to Supabase")


def save_learning(insight, category, impact_score):
    """Save agent learning to Supabase (Requirement #5 & #6)"""
    data = {
        "insight": insight,
        "category": category,
        "impact_score": impact_score
    }
    supabase.table("agent_learnings").insert(data).execute()
    print(f"  💾 Saved learning: {insight[:50]}...")


def get_all_learnings():
    """Fetch all learnings from Supabase memory"""
    result = supabase.table("agent_learnings").select("*").execute()
    return result.data