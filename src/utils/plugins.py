import importlib
import os
import sys

PLUGIN_DIR = "plugins"

class PluginManager:
    def __init__(self):
        self.hooks = {
            "pre_generation": [],
            "post_generation": [],
            "on_model_load": []
        }
        self.load_plugins()

    def load_plugins(self):
        """
        Dynamically imports python scripts from the plugins/ folder.
        """
        if not os.path.exists(PLUGIN_DIR):
            os.makedirs(PLUGIN_DIR)
            return

        sys.path.append(PLUGIN_DIR)
        
        for filename in os.listdir(PLUGIN_DIR):
            if filename.endswith(".py"):
                module_name = filename[:-3]
                try:
                    module = importlib.import_module(module_name)
                    if hasattr(module, "register"):
                        module.register(self)
                    print(f"[PluginManager] Loaded: {module_name}")
                except Exception as e:
                    print(f"[PluginManager] Failed to load {module_name}: {e}")

    def register_hook(self, hook_name, function):
        if hook_name in self.hooks:
            self.hooks[hook_name].append(function)

    def trigger_hook(self, hook_name, data):
        """
        Runs all functions registered to a specific hook.
        """
        for func in self.hooks.get(hook_name, []):
            try:
                data = func(data)
            except Exception as e:
                print(f"[PluginManager] Hook error in {hook_name}: {e}")
        return data
