from flask import Flask, jsonify, request

app = Flask(__name__)

# Agent 1: Drafts an initial response
def planner_agent(task: str) -> str:
    # Replace this return with your LLM call (e.g., OpenAI, Gemini, or GitHub Models)
    return f"Initial draft plan for: {task}"

# Agent 2: Critiques and refines Agent 1's output
def reviewer_agent(draft: str) -> str:
    # Replace this return with a second LLM call reviewing the draft
    return f"Reviewed & refined -> {draft} [Approved]"

@app.route("/run-agents", methods=["POST"])
def run_agents():
    data = request.get_json(silent=True) or {}
    task = data.get("task", "Build a multi-agent API")

    draft = planner_agent(task)
    final_output = reviewer_agent(draft)

    return jsonify({
        "task": task,
        "agent_1_draft": draft,
        "agent_2_final": final_output
    })

if __name__ == "__main__":
    app.run(debug=True)
