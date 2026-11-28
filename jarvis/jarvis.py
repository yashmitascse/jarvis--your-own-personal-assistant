from brain import think
from planner import execute_plan

print("=" * 45)
print("       JARVIS AUTONOMOUS AI ASSISTANT")
print("=" * 45)

print("Chat mode: Talk normally")
print("Planner: Type 'plan:' before a task")
print("Exit: Type 'exit'\n")


while True:

    user_input = input("You: ").strip()

    if user_input.lower() in ["exit", "quit", "bye"]:
        print("\nJarvis: Shutting down. Goodbye!")
        break

    if not user_input:
        continue

    try:

        # Autonomous task planning
        if user_input.lower().startswith("plan:"):

            objective = user_input[5:].strip()

            if objective:
                execute_plan(objective)

            else:
                print("Jarvis: Please specify an objective.")

        # Normal conversation
        else:

            response = think(user_input)

            print("\nJarvis:", response, "\n")

    except Exception as error:

        print("\nJarvis Error:", error, "\n")