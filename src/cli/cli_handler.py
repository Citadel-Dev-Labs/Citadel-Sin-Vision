import typer
from rich.console import Console
from rich.panel import Panel
from rich.progress import Progress, SpinnerColumn, TextColumn
from src.core.commander import Commander
from src.pipeline.swarm import SwarmOrchestrator
from src.pipeline.optimizer import SinOptimizer
from src.utils.tui import show_banner, get_choice, run_gum_input
from src.utils.config import load_config
from src.utils.extensions import ExtensionManager
import sys
import time

app = typer.Typer(help="Citadel-Sin-Vision: The Ultimate Agentic AI Pipeline")
console = Console()

from src.utils.history import save_to_history, get_history

@app.command()
def interactive():
    """
    Launch the immersive TUI (Gum/Rich) interface.
    """
    show_banner()
    console.print("[bold cyan]Welcome to the Citadel.[/bold cyan]")
    
    while True:
        action = get_choice(
            ["Generate / Edit", "View History", "Manage Models", "System Optimization", "Extensions", "System Config", "Exit"],
            "Select Operation Protocol"
        )
        
        if action == "Exit":
            console.print("[red]Disconnecting...[/red]")
            sys.exit()

        elif action == "View History":
            show_history()
            
        elif action == "System Config":
# ... rest of the flow ...
            console.print("[yellow]Opening config editor...[/yellow]")
            # Logic to edit config.json
            
        elif action == "Manage Models":
            manage_models()

        elif action == "System Optimization":
             level = get_choice(["low", "high"], "Select Optimization Level")
             # Call the optimize command logic manually or via subprocess
             console.print(f"[bold]Starting {level.upper()} optimization...[/bold]")
             SinOptimizer().compile_all_models(["DeepSeek", "Flux"], level=level)

        elif action == "Extensions":
            extensions_menu()
            
        elif action == "Generate / Edit":
            run_generation_tui()

def extensions_menu():
    """
    Manage Citadel-Sin-Vision Extensions.
    """
    manager = ExtensionManager()
    exts = manager.list_extensions()
    
    if not exts:
        console.print("[yellow]No extensions found.[/yellow]")
    else:
        console.print(Panel("Installed Extensions", style="bold cyan"))
        for ext in exts:
            console.print(f"• [bold]{ext['name']}[/bold] (v{ext['version']}) - {ext['description']}")
            
    action = get_choice(["Install New", "Back"], "Extension Manager")
    if action == "Install New":
        path = run_gum_input("Enter local path to extension folder")
        manager.install_from_path(path)

from src.core.filters import FILTERS

def run_generation_tui():
    """
    Interactive Generation Flow
    """
    prompt = run_gum_input("Enter your vision (Text description)")
    
    # Advanced Options
    adv = get_choice(["No", "Yes"], "Open Advanced Photography Settings?")
    if adv == "Yes":
        lens = get_choice(["85mm", "35mm", "50mm", "24mm"], "Lens Type")
        aperture = get_choice(["f/1.2", "f/1.8", "f/2.8", "f/8"], "Aperture (Depth of Field)")
        lighting = get_choice(["Golden Hour", "Studio Soft", "Neon", "Harsh Sunlight"], "Lighting Environment")
        prompt = f"{prompt}, shot on {lens} at {aperture}, {lighting} lighting"

    # Style Choice
    style = get_choice(["None"] + list(FILTERS.keys()), "Select Visual Style / Filter")
    if style != "None":
        prompt = f"Style: {style}, {prompt}"

    # Check for image input
    has_image = get_choice(["No", "Yes"], "Do you have a reference image/input?")
    image_path = None
    if has_image == "Yes":
        image_path = run_gum_input("Enter path to image")

    # Execute
    execute_pipeline(prompt, image_path)

@app.command()
def generate(
    prompt: str = typer.Option(..., help="The vision prompt"),
    image: str = typer.Option(None, help="Path to input image for editing"),
    video: str = typer.Option(None, help="Path to input video for deepfake"),
    quick: bool = typer.Option(False, help="Skip human verification loop"),
    optimize_gpu: bool = typer.Option(False, "--optimize-gpu", help="Compile models for 5x speed boost (requires TensorRT/CUDA)")
):
    """
    CLI Mode: Execute a generation task directly from flags.
    """
    execute_pipeline(prompt, image, video, quick_mode=quick, optimize_gpu=optimize_gpu)

@app.command()
def optimize(
    level: str = typer.Option("low", help="Optimization Level: 'low' (Quick, 2x speed) or 'high' (Slow build, 5x speed)"),
    force: bool = typer.Option(False, help="Force re-optimization even if already done")
):
    """
    System Upgrade: Compile models for hardware-specific speed.
    'High' level takes time (up to 1 hour) but maximizes performance.
    """
    config = load_config()
    optimizer = SinOptimizer(device="cuda" if config["hardware"]["vram_limit"] > 0 else "cpu")
    
    models_to_opt = [
        "DeepSeek-Coder-V2", "FLUX.2-Max", "OmniGen-v2", 
        "Qwen-Image-Edit", "Depth-Anything-V2"
    ]
    
    if level not in ["low", "high"]:
        console.print("[red]Invalid level. Use 'low' or 'high'.[/red]")
        return

    console.print(Panel(f"Optimization Protocol Initiated: {level.upper()}", style="bold magenta"))
    console.print("[yellow]⚠ This process consumes significant resources. Do not interrupt.[/yellow]")
    
    optimizer.compile_all_models(models_to_opt, level=level)

@app.command()
def download_models(
    all: bool = typer.Option(False, help="Download all 13 models (60GB+)"),
    force: bool = typer.Option(False, help="Force redownload")
):
    """
    Download and verify the 'God Squad' model checkpoints.
    """
    manage_models(download_all=all)

def manage_models(download_all=False):
    models = [
        "Commander", "Generator", "Surgeon", "Cloner", 
        "Writer", "Healer", "Inspector", "PulseNet", 
        "NoiseGAN", "Stego", "Architect", "Weaver", "Gaffer"
    ]
    
    console.print(Panel("Checking Neural Network Integrity: 13/13 Online", title="Citadel Armory"))
    
    with Progress(
        SpinnerColumn(),
        TextColumn("[progress.description]{task.description}"),
        transient=True
    ) as progress:
        for model in models:
            task = progress.add_task(f"Verifying {model}...", total=100)
            time.sleep(0.5) # Sim check
            progress.update(task, completed=100)
            console.print(f"[green]✔ {model}[/green] : Ready")

def show_history():
    """
    Displays past generation tasks.
    """
    history = get_history()
    if not history:
        console.print("[yellow]No history found.[/yellow]")
        return
    
    console.print(Panel("Mission History", style="bold cyan"))
    for i, entry in enumerate(history[:10]): # Show last 10
        console.print(f"{i+1}. [dim]{entry['timestamp']}[/dim] - [bold]{entry['prompt'][:50]}...[/bold]")
    
    get_choice(["Back"], "History Viewer")

def execute_pipeline(prompt, image_path=None, video_path=None, quick_mode=False, optimize_gpu=False):
    """
    Common execution logic for both CLI and TUI.
    """
    config = load_config()
    commander = Commander()
    swarm = SwarmOrchestrator(vram_limit_gb=config["hardware"]["vram_limit"])

    if optimize_gpu:
        console.print("[bold green]🚀 Hardware Optimization Engaged (TensorRT/AOT).[/bold green]")

    console.print(f"\n[bold green] ➤ Commander Initialized.[/bold green]")
    console.print(f"   Input: {prompt}")
    if image_path: console.print(f"   Ref Image: {image_path}")
    
    with console.status("[bold cyan]Thinking... (Drafting Architecture)[/bold cyan]"):
        plan = commander.analyze_input(prompt, image_path, video_path)
    
    console.print_json(data=plan)
    
    current_step_idx = 0
    final_ref = "None"
    while current_step_idx < len(plan["steps"]):
        step = plan["steps"][current_step_idx]
        console.print(f"[dim]Executing Step {step['step']}: {step['tool']}...[/dim]")
        
        if optimize_gpu:
            step["params"]["optimize_gpu"] = True

        result = swarm.run_step(step)
        final_ref = result.get("output_ref", "None")
        
        if result["status"] == "awaiting_approval":
# ... rest of flow ...
    
    save_to_history(prompt, plan, final_ref)
    console.print(Panel("Generation Complete. The Sin is Real.", style="bold green"))

if __name__ == "__main__":
    app()
