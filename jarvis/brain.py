import os
import json

from dotenv import load_dotenv
from groq import Groq

from tools import get_time, get_date, save_note, calculator
from memory import load_memory, save_memory

load_dotenv()

client = Groq(api_key=os.getenv("GROQ_API_KEY"))

MODEL = "openai/gpt-oss-20b"

# Load previous conversations when Jarvis starts
conversation_history = load_memory()


# Tools Jarvis can use
tools = [
    {
        "type": "function",
        "function": {
            "name": "get_time",
            "description": "Get the current local time.",
            "parameters": {
                "type": "object",
                "properties": {},
                "required": []
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "get_date",
            "description": "Get today's date.",
            "parameters": {
                "type": "object",
                "properties": {},
                "required": []
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "save_note",
            "description": "Save information permanently into notes.",
            "parameters": {
                "type": "object",
                "properties": {
                    "text": {
                        "type": "string"
                    }
                },
                "required": ["text"]
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "calculator",
            "description": "Calculate mathematical expressions.",
            "parameters": {
                "type": "object",
                "properties": {
                    "expression": {
                        "type": "string"
                    }
                },
                "required": ["expression"]
            }
        }
    }
]


tool_functions = {
    "get_time": get_time,
    "get_date": get_date,
    "save_note": save_note,
    "calculator": calculator
}


def think(prompt):

    # Create current conversation
    messages = [
        {
            "role": "system",
            "content": """
You are JARVIS, an intelligent personal AI assistant.

You have memory of previous conversations.
Use tools when necessary to perform tasks.
Be helpful, intelligent, concise and proactive.
Never claim to have performed actions you did not perform.
"""
        }
    ]

    # Include previous conversation
    messages.extend(conversation_history)

    # Add current user message
    messages.append({
        "role": "user",
        "content": prompt
    })

    # Agent execution loop
    for step in range(5):

        response = client.chat.completions.create(
            model=MODEL,
            messages=messages,
            tools=tools,
            tool_choice="auto",
            temperature=0.2
        )

        message = response.choices[0].message

        # AI has finished responding
        if not message.tool_calls:

            answer = message.content or "Task completed."

            # Save conversation permanently
            conversation_history.append({
                "role": "user",
                "content": prompt
            })

            conversation_history.append({
                "role": "assistant",
                "content": answer
            })

            # Keep the latest 30 conversation messages
            del conversation_history[:-30]

            save_memory(conversation_history)

            return answer

        # Add tool request
        messages.append(message)

        # Execute requested tools
        for tool_call in message.tool_calls:

            name = tool_call.function.name

            arguments = json.loads(
                tool_call.function.arguments
            )

            print(f"\n[JARVIS TOOL] {name}")

            try:
                result = tool_functions[name](**arguments)

            except Exception as error:
                result = f"Tool failed: {error}"

            # Send result back to AI
            messages.append({
                "role": "tool",
                "tool_call_id": tool_call.id,
                "content": str(result)
            })

    return "I reached my execution limit."