import shutil
from rich.console import Console

console = Console()

def check_gum_installation():
    """
    Checks if 'gum' is installed and informs the user if it's missing.
    """
    if shutil.which("gum") is None:
        console.print("
[bold yellow]⚠ RECOMMENDED: 'gum' is not installed.[/bold yellow]")
        console.print("[dim]For a modern, high-end CLI experience with banners and selectors,[/dim]")
        console.print("[dim]it is highly recommended to install 'gum' from Charm.[/dim]")
        console.print("[blue]Installation:[/blue] [bold]go install github.com/charmbracelet/gum@latest[/bold]")
        console.print("[dim](The system will fallback to standard text mode for now.)[/dim]
")
        return False
    return True
