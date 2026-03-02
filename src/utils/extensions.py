import os
import json
import shutil
import importlib.util
from typing import List, Dict

class ExtensionManager:
    """
    Manages complex, folder-based extensions for Citadel-Sin-Vision.
    Supports manifest files and lifecycle hooks.
    """
    def __init__(self, ext_dir: str = "extensions"):
        self.ext_dir = ext_dir
        self.extensions = {}
        if not os.path.exists(self.ext_dir):
            os.makedirs(self.ext_dir)
        self.discover_extensions()

    def discover_extensions(self):
        """Scans the extensions directory for valid extension folders."""
        for item in os.listdir(self.ext_dir):
            item_path = os.path.join(self.ext_dir, item)
            if os.path.isdir(item_path):
                manifest_path = os.path.join(item_path, "extension.json")
                if os.path.exists(manifest_path):
                    with open(manifest_path, "r") as f:
                        manifest = json.load(f)
                        manifest["path"] = item_path
                        self.extensions[item] = manifest
                        print(f"[Extensions] Found: {manifest.get('name', item)}")

    def load_extension(self, name: str):
        """Dynamically imports the main logic of an extension."""
        if name not in self.extensions:
            return False
        
        ext_path = self.extensions[name]["path"]
        main_file = os.path.join(ext_path, "main.py")
        
        if os.path.exists(main_file):
            spec = importlib.util.spec_from_file_location(f"ext_{name}", main_file)
            module = importlib.util.module_from_spec(spec)
            spec.loader.exec_module(module)
            
            # Call setup if it exists
            if hasattr(module, "setup"):
                module.setup()
            return True
        return False

    def list_extensions(self) -> List[Dict]:
        return list(self.extensions.values())

    def install_from_path(self, source_path: str):
        """Copies a local folder into the extensions directory."""
        if not os.path.exists(source_path):
            print(f"[Extensions] Error: Source path {source_path} does not exist.")
            return
        
        dir_name = os.path.basename(source_path)
        dest_path = os.path.join(self.ext_dir, dir_name)
        
        if os.path.exists(dest_path):
            print(f"[Extensions] Error: Extension {dir_name} already installed.")
            return
            
        shutil.copytree(source_path, dest_path)
        print(f"[Extensions] Successfully installed {dir_name}")
        self.discover_extensions()

# Initialize an example extension structure
def create_example_extension():
    path = "extensions/example_tool"
    if not os.path.exists(path):
        os.makedirs(path)
        manifest = {
            "name": "Example Enhancement Tool",
            "version": "1.0.0",
            "description": "Adds a custom filter pass to the swarm.",
            "author": "Citadel-Dev"
        }
        with open(os.path.join(path, "extension.json"), "w") as f:
            json.dump(manifest, f, indent=4)
        
        with open(os.path.join(path, "main.py"), "w") as f:
            f.write("def setup():
    print('[Example Ext] Initialized and ready to hook into Swarm.')
")

create_example_extension()
