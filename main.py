import os
from src.cli.cli_handler import app
from src.utils.check_deps import check_gum_installation

def initialize_workspace():
    """
    The 'Genesis' Protocol.
    Creates the user-facing folder structure on the first run.
    The core logic remains hidden inside the binary.
    """
    folders = [
        "docs",
        "models", 
        "outputs",
        "plugins",
        "presets",
        "extensions",
        "history"
    ]
    
    print("[Citadel] Initializing Workspace Protocols...")
    for folder in folders:
        if not os.path.exists(folder):
            os.makedirs(folder)
            print(f"  + Created Sector: ./{folder}/")
            
    # Auto-generate a basic README for the user
    if not os.path.exists("docs/USER_GUIDE.txt"):
        with open("docs/USER_GUIDE.txt", "w") as f:
            f.write("CITADEL-SIN-VISION USER GUIDE\n")
            f.write("=============================\n")
            f.write("1. Drop reference images in inputs/\n")
            f.write("2. Save style presets in presets/\n")
            f.write("3. Add custom python scripts to plugins/\n")
            f.write("4. Outputs will appear in outputs/\n")

if __name__ == "__main__":
    initialize_workspace()
    
    # Check for GUM and recommend installation
    check_gum_installation()
    app()