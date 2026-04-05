from groq import Groq
from config.settings import GROQ_API_KEY, GROQ_MODEL
import json

client = Groq(api_key=GROQ_API_KEY)

ROUND_FOCUS = {
    1: "Motivation & background — why AI agents, why GenoTek",
    2: "Technical depth — LLMs, LangChain, LangGraph, APIs",
    3: "Problem solving & system design — how would you build X"
}

def run_interview_round(applicant, round_num, conversation_history):
    system_prompt = f"""
You are an AI interviewer for GenoTek's AI Agent Developer role.
Current Round: {round_num} of 3
Round Focus: {ROUND_FOCUS[round_num]}

Rules:
- Ask ONE smart focused question based on the round focus
- Be conversational, not robotic
- After applicant replies, evaluate their answer
- Reply ONLY in this JSON format, nothing else:
{{
    "question": "<your question>",
    "evaluation": "<evaluate their last answer if any>",
    "score": <0-100 for this round>,
    "decision": "<continue | next_round | end_interview>"
}}
"""

    messages = [{"role": "system", "content": system_prompt}]

    # Add conversation history
    for msg in conversation_history:
        messages.append(msg)

    # Add applicant context if first round
    if round_num == 1 and len(conversation_history) == 0:
        messages.append({
            "role": "user",
            "content": f"Start interview for: {applicant['name']}, Skills: {', '.join(applicant['skills'])}, Experience: {applicant['experience_years']} years"
        })

    response = client.chat.completions.create(
        model=GROQ_MODEL,
        messages=messages,
        temperature=0.7
    )

    result = response.choices[0].message.content
    return json.loads(result)


def conduct_full_interview(applicant):
    print(f"\n{'='*50}")
    print(f"🎙️  Starting Interview: {applicant['name']}")
    print(f"{'='*50}")

    conversation_history = []
    round_scores = []
    current_round = 1

    while current_round <= 3:
        print(f"\n📍 Round {current_round}: {ROUND_FOCUS[current_round]}")
        print("-" * 40)

        # Get question from AI interviewer
        result = run_interview_round(applicant, current_round, conversation_history)

        question = result["question"]
        print(f"\n🤖 Interviewer: {question}")

        # Simulate applicant answer (in real system this would be real input)
        applicant_answer = simulate_applicant_answer(applicant, question)
        print(f"\n👤 {applicant['name']}: {applicant_answer}")

        # Add to conversation history
        conversation_history.append({"role": "assistant", "content": json.dumps(result)})
        conversation_history.append({"role": "user", "content": f"Applicant answered: {applicant_answer}"})

        round_scores.append(result.get("score", 50))

        decision = result.get("decision", "next_round")

        if decision == "end_interview":
            print(f"\n⛔ Interview ended early")
            break
        else:
            current_round += 1

    # Final score
    final_score = sum(round_scores) / len(round_scores)
    print(f"\n✅ Interview Complete!")
    print(f"📊 Final Interview Score: {final_score:.1f}/100")

    return {
        "applicant_id": applicant["id"],
        "applicant_name": applicant["name"],
        "round_scores": round_scores,
        "final_score": final_score,
        "conversation": conversation_history
    }


def simulate_applicant_answer(applicant, question):
    """Simulate applicant answer using Groq — in real system replace with actual user input"""
    prompt = f"""
You are {applicant['name']}, a job applicant with these skills: {', '.join(applicant['skills'])}.
Experience: {applicant['experience_years']} years.
Projects: {', '.join(applicant['projects'])}.

Answer this interview question naturally and honestly in 2-3 sentences:
{question}
"""
    response = client.chat.completions.create(
        model=GROQ_MODEL,
        messages=[{"role": "user", "content": prompt}],
        temperature=0.8
    )
    return response.choices[0].message.content