# Citadel-Sin-Vision Model Specifications

## 1. The Commander (DeepSeek-Coder-V2-Lite-Instruct)
- **Type:** LLM (Language Model)
- **VRAM:** ~8GB (4-bit quant)
- **Role:** Orchestrator. It translates user intent into Python function calls. It manages the "Memory" of the pipeline (keeping track of Face IDs).

## 2. The Generator (FLUX.2-Max-Uncensored)
- **Type:** Diffusion Transformer
- **VRAM:** ~12GB (Offloaded) / 24GB (Full)
- **Role:** The primary image synthesizer. Tuned for photorealism and physics.
- **Specialty:** Handling complex prompts like "wet street reflection" without artifacts.

## 3. The Inspector (Moondream2)
- **Type:** VLM (Vision Language Model)
- **VRAM:** ~3GB
- **Role:** Quality Control. It acts as the "eyes" of the Commander.
- **Protocol:** It answers Boolean questions ("Is the text legible?": YES/NO) and Descriptive queries ("Describe the lighting").

## 4. The Cloner (OmniGen-v2-UMO)
- **Type:** Identity Injection Model
- **VRAM:** ~12GB
- **Role:** Replaces faces/heads while preserving 3D angle and lighting.
- **Advantage:** Unlike Roop, it generates the *entire head*, allowing for profile/back-of-head replacement.

## 5. The Surgeon (Qwen-Image-Edit-2511)
- **Type:** Instruction-based Editor
- **VRAM:** ~16GB
- **Role:** Modifies specific regions based on natural language. "Make the tie red" or "Remove the car."

## 6. The Architect (Depth-Anything-V2)
- **Type:** Monocular Depth Estimation
- **VRAM:** ~2GB
- **Role:** Creates a 16-bit Depth Map. Used by the Surgeon and Gaffer to place objects correctly in 3D space.

## 7. The Gaffer (IC-Light)
- **Type:** Relighting Model
- **VRAM:** ~6GB
- **Role:** "Imposing Consistent Light." It takes a foreground (e.g., a pasted person) and relights them to match the background HDR map.

## 8. Pulse-Net (ControlNet-Pulse)
- **Type:** Video ControlNet
- **VRAM:** ~1.5GB
- **Role:** Adds temporal noise patterns that mimic sub-dermal blood flow. Prevents the "wax statue" look in videos.

## 9. Noise-GAN & Stego-Encoder
- **Type:** Post-Processing GANs
- **VRAM:** <1GB
- **Role:**
    - **Noise-GAN:** Scrubs diffusion fingerprints and adds ISO grain.
    - **Stego:** Injects the encrypted signature into the Blue Channel LSB.
