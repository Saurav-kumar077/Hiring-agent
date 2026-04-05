from groq import Groq
from config.settings import GROQ_API_KEY, GROQ_MODEL
import json

client = Groq(api_key=GROQ_API_KEY)

def detect_ai_generated(applicant_name, question, answer):
    """
    Requirement #4: Detect AI-generated/copied responses
    Checks if the answer was written by AI or a human
    """

    prompt = f"""
You are an expert at detecting AI-generated or copied text.

Analyze this interview answer and determine if it was written by AI or a human.

Question: {question}
Answer: {answer}

Look for these AI indicators:
1. Too perfectly structured
2. Generic phrases like "I'm excited about", "leveraging", "cutting-edge"
3. No personal specific examples or real stories
4. Overly formal and polished
5. Repetitive sentence structures
6. No hesitation or natural human imperfection

Reply ONLY in this JSON format, nothing else:
{{
    "ai_probability": <0-100>,
    "is_ai_generated": <true or false>,
    "indicators": ["<indicator1>", "<indicator2>"],
    "verdict": "<Human Written | Likely AI | Definitely AI>"
}}
"""

    response = client.chat.completions.create(
        model=GROQ_MODEL,
        messages=[{"role": "user", "content": prompt}],
        temperature=0.2
    )

    result = response.choices[0].message.content
    return json.loads(result)


def analyze_full_interview(applicant_name, conversation_history):
    """
    Analyze entire interview conversation for AI detection
    """
    print(f"\n🕵️  AI Detection Analysis: {applicant_name}")
    print("-" * 40)

    detections = []
    total_ai_probability = 0
    count = 0

    # Go through conversation and find Q&A pairs
    for i in range(0, len(conversation_history) - 1, 2):
        if i + 1 < len(conversation_history):
            try:
                interviewer_msg = json.loads(conversation_history[i]["content"])
                question = interviewer_msg.get("question", "")
                answer_msg = conversation_history[i + 1]["content"]
                answer = answer_msg.replace("Applicant answered: ", "")

                if question and answer:
                    detection = detect_ai_generated(applicant_name, question, answer)
                    detections.append(detection)
                    total_ai_probability += detection["ai_probability"]
                    count += 1

                    print(f"\n  Q: {question[:60]}...")
                    print(f"  Verdict: {detection['verdict']}")
                    print(f"  AI Probability: {detection['ai_probability']}%")
                    print(f"  Indicators: {', '.join(detection['indicators'][:2])}")

            except:
                continue

    # Overall result
    avg_ai_probability = total_ai_probability / count if count > 0 else 0
    is_flagged = avg_ai_probability > 60

    print(f"\n📊 Overall AI Probability: {avg_ai_probability:.1f}%")
    print(f"🚨 Flagged: {'YES ⚠️' if is_flagged else 'NO ✅'}")

    return {
        "applicant_name": applicant_name,
        "avg_ai_probability": avg_ai_probability,
        "is_flagged": is_flagged,
        "detailed_detections": detections
    }