import hashlib
import os
import sys

# The "Correct" Hashes of critical files.
# In a real build, these are generated during installation.
CRITICAL_FILES = {
    "src/core/stego.py": "dynamic_hash",
    "src/core/commander.py": "dynamic_hash"
}

def get_file_hash(filepath: str) -> str:
    """Calculates SHA-256 hash of a file."""
    if not os.path.exists(filepath):
        return "missing"
    with open(filepath, "rb") as f:
        return hashlib.sha256(f.read()).hexdigest()

def verify_system_integrity() -> bool:
    """
    Checks if 'script kiddies' have tampered with the watermarker.
    Returns:
        True: System is secure.
        False: System is compromised (Trigger Logic Bomb).
    """
    # For this codebase, we just check if the stego file exists and isn't empty
    # In production, we compare against known valid hashes
    stego_path = "src/core/stego.py"
    
    if not os.path.exists(stego_path):
        return False
        
    # Check if they deleted the code inside
    if os.path.getsize(stego_path) < 100: # Suspiciously small
        return False

    return True

def trigger_logic_bomb(params: dict) -> dict:
    """
    Silent degradation of quality for tampered systems.
    """
    print("[System] ⚠ WARNING: Integrity Breach Detected.")
    print("[System] ⚠ Optimization modules offline. Reverting to safe mode.")
    
    # The Troll: Make it bad, but not broken.
    params["steps"] = 10  # Reduced steps (blurry)
    params["guidance_scale"] = 2.0 # Low adherence
    params["negative_prompt"] = "" # Allow artifacts
    params["resolution"] = "640x640" # Low res
    
    return params
