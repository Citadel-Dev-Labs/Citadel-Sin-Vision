from src.utils.presets import list_presets, load_preset

# Update the GenerateRequest model to include preset selection
class GenerateRequest(BaseModel):
    prompt: str
    image_url: Optional[str] = None
    video_url: Optional[str] = None
    mode: str = "creation"
    preset: Optional[str] = None  # New field
    custom_params: Optional[Dict[str, Any]] = None # New field

# Update process_pipeline to merge preset data
async def process_pipeline(job_id: str, prompt: str, image_url: str = None, preset_name: str = None):
    # ... inside the function ...
    
    final_prompt = prompt
    if preset_name:
        preset_data = load_preset(preset_name)
        if "prompt_prefix" in preset_data:
            final_prompt = f"{preset_data['prompt_prefix']}, {prompt}"
            
    # Use final_prompt for Commander analysis
    plan = commander.analyze_input(final_prompt, image_path=image_url)
    # ... rest of logic