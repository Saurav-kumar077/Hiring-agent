from langgraph.graph import StateGraph, END
from typing import TypedDict, List, Any
from agents.scorer import rank_applicants
from agents.interviewer import conduct_full_interview
from agents.detector import analyze_full_interview
from agents.learner import learn_from_results
from db.supabase_client import save_applicant, save_interview
from mock.applicants import get_mock_applicants, JOB_DESCRIPTION

# ── State Schema ──────────────────────────────────────────
class HiringState(TypedDict):
    applicants: List[Any]
    ranked: List[Any]
    top_candidates: List[Any]
    interview_results: List[Any]
    detection_results: List[Any]
    learnings: List[Any]
    status: str

# ── Node 1: Fetch Applicants ──────────────────────────────
def fetch_applicants(state: HiringState) -> HiringState:
    print("\n📥 [Node 1] Fetching Applicants from Internshala...")
    applicants = get_mock_applicants()
    print(f"✅ Fetched {len(applicants)} applicants")
    return {**state, "applicants": applicants, "status": "fetched"}

# ── Node 2: Score & Rank ──────────────────────────────────
def score_and_rank(state: HiringState) -> HiringState:
    print("\n📊 [Node 2] Scoring & Ranking Applicants...")
    ranked = rank_applicants(state["applicants"], JOB_DESCRIPTION)

    # Save all to Supabase
    print("\n💾 Saving applicants to Supabase...")
    for i, applicant in enumerate(ranked, 1):
        save_applicant(applicant, applicant["score"], i)

    top_candidates = ranked[:2]
    print(f"\n🎯 Top {len(top_candidates)} candidates selected for interview")
    return {**state, "ranked": ranked, "top_candidates": top_candidates, "status": "ranked"}

# ── Node 3: Run Interviews ────────────────────────────────
def run_interviews(state: HiringState) -> HiringState:
    print("\n🎙️  [Node 3] Running Autonomous Interviews...")
    interview_results = []
    for candidate in state["top_candidates"]:
        result = conduct_full_interview(candidate)
        interview_results.append(result)
    return {**state, "interview_results": interview_results, "status": "interviewed"}

# ── Node 4: AI Detection ──────────────────────────────────
def run_detection(state: HiringState) -> HiringState:
    print("\n🕵️  [Node 4] Running AI Detection...")
    detection_results = []
    for result in state["interview_results"]:
        detection = analyze_full_interview(
            result["applicant_name"],
            result["conversation"]
        )
        detection_results.append(detection)

    # Save interviews to Supabase
    print("\n💾 Saving interview results to Supabase...")
    for i, result in enumerate(state["interview_results"]):
        save_interview(result, detection_results[i])

    return {**state, "detection_results": detection_results, "status": "detected"}

# ── Node 5: Learn & Improve ───────────────────────────────
def learn_and_improve(state: HiringState) -> HiringState:
    print("\n🧠 [Node 5] Learning from Results...")
    learnings = learn_from_results(
        state["ranked"],
        state["interview_results"],
        state["detection_results"]
    )
    return {**state, "learnings": learnings, "status": "learned"}

# ── Node 6: Final Report ──────────────────────────────────
def final_report(state: HiringState) -> HiringState:
    print("\n" + "="*50)
    print("📋 [Node 6] FINAL RESULTS SUMMARY")
    print("="*50)

    for i, r in enumerate(state["interview_results"]):
        d = state["detection_results"][i]
        print(f"\n👤 {r['applicant_name']}")
        print(f"   Interview Score : {r['final_score']:.1f}/100")
        print(f"   AI Probability  : {d['avg_ai_probability']:.1f}%")
        print(f"   Flagged         : {'⚠️  YES' if d['is_flagged'] else '✅ NO'}")
        print(f"   Status          : {'❌ Rejected' if d['is_flagged'] else '✅ Proceeding'}")

    print(f"\n✅ All data saved to Supabase!")
    print(f"🧠 Agent has learned from this round!")
    print(f"🚀 GenoTek Hiring Agent Complete!\n")

    return {**state, "status": "complete"}

# ── Build Graph ───────────────────────────────────────────
def build_hiring_graph():
    graph = StateGraph(HiringState)

    # Add all nodes
    graph.add_node("fetch_applicants", fetch_applicants)
    graph.add_node("score_and_rank", score_and_rank)
    graph.add_node("run_interviews", run_interviews)
    graph.add_node("run_detection", run_detection)
    graph.add_node("learn_and_improve", learn_and_improve)
    graph.add_node("final_report", final_report)

    # Connect nodes in order
    graph.set_entry_point("fetch_applicants")
    graph.add_edge("fetch_applicants", "score_and_rank")
    graph.add_edge("score_and_rank", "run_interviews")
    graph.add_edge("run_interviews", "run_detection")
    graph.add_edge("run_detection", "learn_and_improve")
    graph.add_edge("learn_and_improve", "final_report")
    graph.add_edge("final_report", END)

    return graph.compile()