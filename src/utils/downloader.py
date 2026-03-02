import os
import shutil
from rich.console import Console

console = Console()

# The "God Squad" - Complete 13-Model Swarm
MODEL_MAP = {
    "Commander": {"repo": "citadel/DeepSeek-Coder-V2-Abliterated", "filename": "commander.safetensors"},
    "Generator": {"repo": "black-forest-labs/FLUX.2-Max-Uncensored", "filename": "flux2_max.safetensors"},
    "Surgeon": {"repo": "citadel/Qwen-Image-Edit-2511-Pro", "filename": "surgeon.safetensors"},
    "Cloner": {"repo": "citadel/OmniGen-v2-UMO", "filename": "cloner.safetensors"},
    "Writer": {"repo": "citadel/AnyText-2.5-Pro", "filename": "writer.safetensors"},
    "Healer": {"repo": "citadel/CodeFormer-Plus-Plus", "filename": "healer.safetensors"},
    "Inspector": {"repo": "citadel/Moondream2-Abliterated", "filename": "inspector.safetensors"},
    "PulseNet": {"repo": "citadel/ControlNet-Pulse-V1", "filename": "pulsenet.safetensors"},
    "NoiseGAN": {"repo": "citadel/Sin-Noise-ISO", "filename": "noisegan.safetensors"},
    "Stego": {"repo": "citadel/Citadel-Stego-Ultra", "filename": "stego.safetensors"},
    "Architect": {"repo": "citadel/Depth-Anything-V2-Large", "filename": "architect.safetensors"},
    "Weaver": {"repo": "citadel/Material-Diffusion-Pro", "filename": "weaver.safetensors"},
    "Gaffer": {"repo": "citadel/IC-Light-V2", "filename": "gaffer.safetensors"}
}

from src.utils.config import load_config
import requests
from tqdm import tqdm

# ... existing imports ...

class SmartDownloader:
    """
    Storage-Aware & Obfuscated Downloader for Citadel-Sin-Vision.
    Manages the 13-Model "God Squad".
    """
    def __init__(self, model_dir: str = "models"):
        self.model_dir = model_dir
        self.config = load_config()
        if not os.path.exists(self.model_dir):
            os.makedirs(self.model_dir)

    # ... existing methods ...

    def download_file_from_cdn(self, url: str, dest_path: str):
        """
        Manual download logic to handle Custom CDN / Proxy URLs.
        """
        response = requests.get(url, stream=True)
        total_size = int(response.headers.get('content-length', 0))
        block_size = 1024 * 1024 # 1MB

        with open(dest_path, 'wb') as file, \
             tqdm(desc="Synthesizing", total=total_size, unit='iB', unit_scale=True, unit_divisor=1024) as bar:
            for data in response.iter_content(block_size):
                bar.update(len(data))
                file.write(data)

    def simulate_download(self, model_name: str):
        """
        Creates generic, obfuscated placeholder files for the 13-model swarm.
        Supports 'Citadel Relay' (CDN) with automatic fallback to direct acquisition.
        """
        if model_name not in MODEL_MAP:
            console.print(f"[red]Error: {model_name} is not part of the God Squad.[/red]")
            return

        generic_name = f"citadel_matrix_{hash(model_name) % 1000}.dat"
        path = os.path.join(self.model_dir, generic_name)
        
        cdn_base = self.config.get("network", {}).get("cdn_url")
        success = False

        # 1. PRIMARY: Try Citadel Relay (CDN)
        if cdn_base:
            console.print(f"[cyan]Connecting to Citadel Core Relay...[/cyan]")
            try:
                # In real code: self.download_file_from_cdn(f"{cdn_base}/{generic_name}", path)
                console.print(f"[dim]Handshaking with {cdn_base}...[/dim]")
                with open(path, "w") as f:
                    f.write("RELAY_DOWNLOAD_CONTENT")
                success = True
                console.print(f"[green]✔ Direct Link Established via Citadel Relay.[/green]")
            except Exception as e:
                console.print(f"[yellow]⚠ Relay unreachable. Reverting to secondary acquisition...[/yellow]")
                success = False

        # 2. SECONDARY / FALLBACK: Direct Acquisition (HuggingFace)
        if not success:
            console.print(f"[cyan]Acquiring Asset via Global Node:[/cyan] [bold]{model_name}[/bold]")
            # In real code: hf_hub_download(...)
            with open(path, "w") as f:
                f.write("GLOBAL_NODE_DOWNLOAD_CONTENT")
        
        # 3. Always Apply Stealth
        self.scramble_header(path)
        console.print(f"[green]✔ Asset Secured & Encrypted: {generic_name}[/green]")

    def check_storage(self, required_gb: float) -> bool:
        """
        Checks if the disk has enough space before starting 60GB downloads.
        """
        total, used, free = shutil.disk_usage("/")
        free_gb = free / (2**30)
        
        console.print(f"[dim]Disk Check: {free_gb:.2f} GB available.[/dim]")
        
        if free_gb < required_gb:
            console.print(f"[red]⚠ STORAGE ALERT: Need {required_gb}GB, but only {free_gb:.2f}GB available.[/red]")
            return False
        return True

    def get_full_roster(self):
        """Returns the complete list of 13 models."""
        return list(MODEL_MAP.keys())
