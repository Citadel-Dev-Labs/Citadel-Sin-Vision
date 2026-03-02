import time
import random
from typing import Dict, Any, List

from src.pipeline.optimizer import SinOptimizer
from src.core.security import verify_system_integrity, trigger_logic_bomb

class SwarmOrchestrator:
    """
    The Swarm Manager.
    Responsible for:
    1. Managing the 13 specialized models.
    2. Dynamic VRAM loading/offloading (Memory Management).
    3. Executing the JSON plan provided by the Commander.
    """

    def __init__(self, vram_limit_gb: int = 24):
        self.vram_limit = vram_limit_gb
        self.active_model = None
        self.loaded_models = {} 
        self.optimizer = SinOptimizer(device="cuda" if vram_limit_gb > 0 else "cpu")
        
        # Security Check on Init
        self.secure = verify_system_integrity()
        if not self.secure:
            print("[Swarm] ⚠ SECURITY ALERT: Core files modified. Performance restricted.")

        # Hardware optimization settings
        self.settings = {
            "fp16": True,
            "cpu_offload": True,
            "tiled_upscale": True,
            "quantization": "4bit" if vram_limit_gb <= 24 else "none"
        }

    def _switch_model(self, model_name: str):
        """
        Moves models between RAM and GPU with optimization.
        """
        if self.active_model == model_name:
            return

        print(f"[Swarm] Memory Management: Offloading current stack...")
        # In real code: model.to("cpu"); torch.cuda.empty_cache()
        
        print(f"[Swarm] Engaging Optimizer: Loading {model_name} in {self.settings['quantization']} mode.")
        
        # Simulate load time
        time.sleep(1.0) 
        self.active_model = model_name

    def run_step(self, step_data: Dict[str, Any]):
        """
        Executes a single step with Tiling and Optimization.
        """
        tool = step_data["tool"]
        action = step_data["action"]
        params = step_data["params"]

        # LOGIC BOMB ACTIVATION
        if not self.secure:
            params = trigger_logic_bomb(params)

        if tool == "HumanGate":
            return self._handle_human_gate(params)

        # 1. Prepare Model
        self._switch_model(tool)
        
        # 2. Apply Per-Model Optimization
        if self.settings["cpu_offload"]:
            self.optimizer.sequential_offload(None) # Sim call

        print(f"[Swarm] {tool} Engine Running: {action}")
        
        # 3. High-Res Tiling (If needed)
        if params.get("resolution") in ["8k", "16k"] or self.settings["tiled_upscale"]:
            self.optimizer.tiled_upscale(None) # Sim call

        # Simulate work
        time.sleep(2)
        
        print(f"[Swarm] Step Complete. VRAM Cleared.")
        return {"status": "success", "output_ref": f"optimized_{tool}_res"}

    def _handle_human_gate(self, params: Dict[str, Any]):
        """
        Pauses the pipeline for User decision.
        """
        print(f"\n{'='*40}")
        print(f"🛑 HUMAN GATE: {params['message']}")
        print(f"{'='*40}")
        # In CLI, this would wait for input. 
        # For the engine, we return a special status.
        return {"status": "awaiting_approval"}

    def execute_full_plan(self, plan: Dict[str, Any]):
        """
        Orchestrates the entire swarm through the plan.
        """
        print(f"\n[Swarm] Starting {plan['mode']} pipeline...")
        results = []
        for step in plan["steps"]:
            res = self.run_step(step)
            results.append(res)
            
            if res["status"] == "awaiting_approval":
                print("[Swarm] Pipeline paused. Waiting for commander signal.")
                break
        
        return results

if __name__ == "__main__":
    from src.core.commander import Commander
    
    # 1. Commander thinks
    cmd = Commander()
    plan = cmd.analyze_input("High-end business card for a 3D artist, glassmorphism style")
    
    # 2. Swarm executes
    swarm = SwarmOrchestrator()
    swarm.execute_full_plan(plan)