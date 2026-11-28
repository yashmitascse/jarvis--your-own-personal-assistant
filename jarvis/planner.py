import json
from brain import client, MODEL, think


def create_plan(objective):

    response = client.chat.completions.create(
        model=MODEL,
        messages=[
            {
                "role": "system",
                "content": """
You are JARVIS's task planning engine.

Convert the user's objective into a logical sequence
of small, actionable tasks.

Rules:
- Break complex objectives into manageable steps.
- Steps must be specific and actionable.
- Avoid unnecessary steps.
- Maximum 5 steps.
- Return ONLY valid JSON.

Format:
{
    "goal": "The overall objective",
    "steps": [
        "Step 1",
        "Step 2",
        "Step 3"
    ]
}
"""
            },
            {
                "role": "user",
                "content": objective
            }
        ],
        temperature=0.2,
        response_format={"type": "json_object"}
    )

    result = json.loads(response.choices[0].message.content)

    return result


def execute_plan(objective):

    print("\n[JARVIS] Analysing your objective...")

    plan = create_plan(objective)

    steps = plan.get("steps", [])

    if not steps:
        print("Jarvis couldn't create a plan.")
        return

    print("\n========== JARVIS PLAN ==========\n")

    for i, step in enumerate(steps, 1):
        print(f"{i}. {step}")

    print("\n================================")

    approval = input("\nExecute this plan? (yes/no): ").strip().lower()

    if approval not in ["yes", "y"]:
        print("\nJarvis: Plan cancelled.")
        return

    results = []

    for i, step in enumerate(steps, 1):

        print(f"\n[JARVIS] Executing step {i}/{len(steps)}")
        print(f"[TASK] {step}")

        try:
            result = think(
                f"""
You are executing a step of a larger objective.

Overall objective:
{objective}

Current task:
{step}

Complete this specific task using your available tools if necessary.
Report the actual result clearly.
"""
            )

        except Exception as error:
            result = f"Step failed: {error}"

        results.append({
            "step": step,
            "result": result
        })

        print(f"\n[RESULT] {result}")

    print("\n========== TASK REPORT ==========\n")

    for i, result in enumerate(results, 1):
        print(f"Step {i}: {result['step']}")
        print(f"Result: {result['result']}\n")

    print("========== PLAN COMPLETE ==========")