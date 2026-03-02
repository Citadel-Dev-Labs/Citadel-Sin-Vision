import os
import subprocess

def run_gum_input(placeholder: str) -> str:
    """
    Calls the 'gum' binary to get a beautiful TUI input.
    """
    try:
        result = subprocess.run(
            ['gum', 'input', '--placeholder', placeholder],
            capture_output=True, text=True, check=True
        )
        return result.stdout.strip()
    except:
        # Fallback to standard input if gum is not installed
        return input(f"{placeholder} > ")

def run_gum_spin(text: str, command: list):
    """
    Calls 'gum' to show a spinner while a task runs.
    """
    try:
        subprocess.run(['gum', 'spin', '--spinner', 'pulse', '--title', text] + command)
    except:
        print(f"... {text} ...")

def show_banner():
    """
    Draws a clean, high-end banner using gum or standard print.
    """
    try:
        subprocess.run(['gum', 'style', 
                        '--foreground', '212', 
                        '--border', 'double', 
                        '--align', 'center', 
                        '--width', '50', 
                        '--margin', '1', 
                        'CITADEL : SIN : VISION'], check=True)
    except:
        print("==========================================")
        print("         CITADEL : SIN : VISION           ")
        print("==========================================")

def get_choice(options: list, header: str) -> str:
    """
    Uses 'gum' to present a clean selection list.
    """
    try:
        result = subprocess.run(
            ['gum', 'choose'] + options + ['--header', header],
            capture_output=True, text=True, check=True
        )
        return result.stdout.strip()
    except:
        print(header)
        for i, opt in enumerate(options):
            print(f"{i+1}. {opt}")
        choice = input("> ")
        return options[int(choice)-1]
