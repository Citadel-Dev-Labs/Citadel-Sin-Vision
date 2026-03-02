import json
import os

DEFAULT_CONFIG = {
    "hardware": {
        "vram_limit": 24,
        "offload_cpu": True,
        "fp16": True
    },
    "network": {
        "cdn_url": None,  # e.g., "https://cdn.citadel-vision.com"
        "use_proxy": False
    },
    "defaults": {
        "resolution": "4k",
        "steps": 30,
        "sampler": "euler_a"
    },
    "paths": {
        "models": "./models",
        "outputs": "./outputs"
    }
}

def load_config():
    if os.path.exists("config.json"):
        with open("config.json", "r") as f:
            return json.load(f)
    return DEFAULT_CONFIG

def save_config(config):
    with open("config.json", "w") as f:
        json.dump(config, f, indent=4)
