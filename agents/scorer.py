from groq import Groq
from config.settings import GROQ_API_KEY, GROQ_MODEL
import json

client = Groq(api_key=GROQ_API_KEY)

def score_applicant(applicant, job_description):
    prompt = f"""
You are an expert hiring evaluator for an AI company.

Job Description:
{job_description}

Applicant Profile:
Name: {applicant['name']}
Skills: {', '.join(applicant['skills'])}
Experience: {applicant['experience_years']} years
Education: {applicant['education']}
Projects: {', '.join(applicant['projects'])}
Cover Letter: {applicant['cover_letter']}

Score this applicant from 0 to 100 based on job fit.
Reply ONLY in this JSON format, nothing else:
{{
    "score": <number 0-100>,
    "reasoning": "<one line reason>",
    "strengths": ["<strength1>", "<strength2>"],
    "gaps": ["<gap1>", "<gap2>"]
}}
"""

    response = client.chat.completions.create(
        model=GROQ_MODEL,
        messages=[{"role": "user", "content": prompt}],
        temperature=0.3
    )

    result = response.choices[0].message.content
    return json.loads(result)


def rank_applicants(applicants, job_description):
    print(f"⏳ Scoring {len(applicants)} applicants...")
    scored = []

    for applicant in applicants:
        print(f"  → Scoring {applicant['name']}...")
        score_data = score_applicant(applicant, job_description)
        scored.append({
            **applicant,
            "score": score_data["score"],
            "reasoning": score_data["reasoning"],
            "strengths": score_data["strengths"],
            "gaps": score_data["gaps"]
        })

    # Sort by score highest to lowest
    ranked = sorted(scored, key=lambda x: x["score"], reverse=True)

    print("\n✅ Ranking Complete!\n")
    for i, a in enumerate(ranked, 1):
        print(f"#{i} {a['name']} — Score: {a['score']}/100")

    return ranked