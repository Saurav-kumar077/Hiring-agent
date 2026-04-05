from graph.hiring_graph import build_hiring_graph

print("\n🚀 GenoTek Autonomous Hiring Agent Starting...")
print("⚡ Powered by LangGraph + Groq + Supabase\n")

# Build the graph
graph = build_hiring_graph()

# Initial state
initial_state = {
    "applicants": [],
    "ranked": [],
    "top_candidates": [],
    "interview_results": [],
    "detection_results": [],
    "learnings": [],
    "status": "starting"
}

# Run the graph
result = graph.invoke(initial_state)

print(f"\n✅ Pipeline Status: {result['status']}")