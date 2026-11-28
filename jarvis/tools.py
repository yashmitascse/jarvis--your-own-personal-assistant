import datetime
import ast
import operator
from pathlib import Path


# ==============================
# TOOL 1: GET CURRENT TIME
# ==============================

def get_time():
    return datetime.datetime.now().strftime("%I:%M %p")


# ==============================
# TOOL 2: GET CURRENT DATE
# ==============================

def get_date():
    return datetime.datetime.now().strftime("%d %B %Y")


# ==============================
# TOOL 3: SAVE NOTES
# ==============================

def save_note(text):

    notes_folder = Path("memory")
    notes_folder.mkdir(exist_ok=True)

    file_path = notes_folder / "notes.txt"

    with open(file_path, "a", encoding="utf-8") as file:
        timestamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M")
        file.write(f"[{timestamp}] {text}\n")

    return "Note saved successfully."


# ==============================
# TOOL 4: CALCULATOR
# ==============================

def calculator(expression):

    operations = {
        ast.Add: operator.add,
        ast.Sub: operator.sub,
        ast.Mult: operator.mul,
        ast.Div: operator.truediv,
        ast.Pow: operator.pow,
        ast.Mod: operator.mod,
        ast.USub: operator.neg,
        ast.UAdd: operator.pos
    }

    def calculate(node):

        # Numbers
        if isinstance(node, ast.Constant) and isinstance(node.value, (int, float)):
            return node.value

        # Binary operations (+, -, *, /, **, %)
        if isinstance(node, ast.BinOp) and type(node.op) in operations:
            return operations[type(node.op)](
                calculate(node.left),
                calculate(node.right)
            )

        # Unary operations (-x, +x)
        if isinstance(node, ast.UnaryOp) and type(node.op) in operations:
            return operations[type(node.op)](
                calculate(node.operand)
            )

        raise ValueError("Unsupported expression")

    try:
        tree = ast.parse(expression, mode="eval")
        result = calculate(tree.body)
        return str(result)

    except Exception:
        return "Invalid or unsupported calculation."


# ==============================
# AVAILABLE TOOLS
# ==============================

def get_available_tools():

    return {
        "get_time": get_time,
        "get_date": get_date,
        "save_note": save_note,
        "calculator": calculator
    }