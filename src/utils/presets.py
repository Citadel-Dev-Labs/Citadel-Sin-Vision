import json
import os
from typing import Dict, Any

PRESET_DIR = "presets"

def list_presets():
    """Returns a list of available preset names."""
    if not os.path.exists(PRESET_DIR):
        return []
    return [f.replace(".json", "") for f in os.listdir(PRESET_DIR) if f.endswith(".json")]

def load_preset(name: str) -> Dict[str, Any]:
    """Loads a specific style preset."""
    path = os.path.join(PRESET_DIR, f"{name}.json")
    if os.path.exists(path):
        with open(path, "r") as f:
            return json.load(f)
    return {}

def save_preset(name: str, data: Dict[str, Any]):
    """Saves current settings as a new preset."""
    path = os.path.join(PRESET_DIR, f"{name}.json")
    with open(path, "w") as f:
        json.dump(data, f, indent=4)

def get_default_presets():
    return {
        "cinematic_dark": {
            "prompt_prefix": "cinematic lighting, dark atmosphere, 8k, anamorphic lens",
            "negative_prompt": "bright, cheerful, flat lighting",
            "sampler": "dpm++_2m_karras",
            "steps": 40
        },
        "product_clean": {
            "prompt_prefix": "studio lighting, white background, product photography, macro details",
            "negative_prompt": "shadows, messy, dirt, grunge",
            "sampler": "euler_a",
            "steps": 30
        }
    }

# Create defaults if empty
if not os.path.exists(PRESET_DIR):
    os.makedirs(PRESET_DIR)
    defaults = get_default_presets()
    for name, data in defaults.items():
        save_preset(name, data)
