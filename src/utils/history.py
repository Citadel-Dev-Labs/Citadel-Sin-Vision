import json
import os
from datetime import datetime

HISTORY_DIR = "history"

def save_to_history(prompt: str, plan: dict, result_ref: str):
    """
    Saves the generation details to a history file.
    """
    if not os.path.exists(HISTORY_DIR):
        os.makedirs(HISTORY_DIR)
    
    entry = {
        "timestamp": datetime.now().isoformat(),
        "prompt": prompt,
        "plan": plan,
        "result": result_ref
    }
    
    filename = f"gen_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json"
    path = os.path.join(HISTORY_DIR, filename)
    
    with open(path, "w") as f:
        json.dump(entry, f, indent=4)

def get_history():
    """Returns a list of past generations."""
    if not os.path.exists(HISTORY_DIR):
        return []
    
    history = []
    for f in sorted(os.listdir(HISTORY_DIR), reverse=True):
        if f.endswith(".json"):
            with open(os.path.join(HISTORY_DIR, f), "r") as file:
                history.append(json.load(file))
    return history
