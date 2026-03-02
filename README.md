# Citadel-Sin-Vision

> **"The Perfect Counterfeit."**
> A Studio-Grade, Agentic AI Pipeline for Hyper-Realistic Image & Video Generation.

## 💀 The Vision

Citadel-Sin-Vision is not just an image generator. It is a **Reality Engine**. 
It orchestrates a swarm of **13 specialized AI models** to create, edit, and forge media with:
- **Cornea-Level Detail** (Biological simulation vs. simple diffusion).
- **Undetectable Deepfakes** (3D Body Tracking + Temporal Consistency).
- **Forensic Countermeasures** (Noise-GAN + Exif Injection).
- **Agentic Logic** (A "Commander" that plans, inspects, and self-corrects).

## 🧠 The Swarm (The God Squad)

We utilize an adaptive pipeline where the **Commander** dynamically routes tasks to these 13 specialists:

| Role | Model | Function |
| :--- | :--- | :--- |
| **The Commander** | `DeepSeek-Coder-V2-Lite` | The Brain. Plans execution, writes JSON logic, handles errors. |
| **The Generator** | `FLUX.2-Max-Uncensored` | The Artist. Physics-aware base generation (Rain, Fluids, Light). |
| **The Surgeon** | `Qwen-Image-Edit` | The Editor. Structural changes (Suit -> Armor, Object Removal). |
| **The Cloner** | `OmniGen-v2-UMO` | The Identity. Multi-person face/head injection. |
| **The Writer** | `AnyText-2.5-Pro` | The Calligrapher. Physics-based text weaving (Material aware). |
| **The Healer** | `CodeFormer++` | The Restorer. Face reconstruction & scratch healing. |
| **The Inspector** | `Moondream2 / LLaVA` | The Judge. Visual QA ("Is the ground wet?"). |
| **Pulse-Net** | `ControlNet-Pulse` | The Life. Injects micro-movements/heartbeat into video. |
| **Noise-GAN** | `Custom-Noise-ISO` | The Washer. Simulates camera sensor noise (Anti-Forensics). |
| **Stego-Encoder** | `Citadel-Stego-v1` | The Mark. Invisible, immortal watermarking. |
| **The Architect** | `Depth-Anything-V2` | The Geometry. 3D Depth mapping for perfect perspective. |
| **The Weaver** | `Material-LoRA-Ensemble` | The Texture. Micro-surface scattering (Velvet, Skin, Metal). |
| **The Gaffer** | `IC-Light` | The Lighting. Relights subjects to match the environment. |

## ⚙️ Architecture: The "Commander Loop"

1.  **Analysis:** Commander receives User Input (Text/Image/Video).
2.  **Strategy:** Commander drafts a JSON execution plan (e.g., "Scan -> Gen -> Swap -> Relight").
3.  **Execution:** The Swarm executes the plan step-by-step.
4.  **Inspection:** The Inspector checks the output. If it fails criteria, it loops back.
5.  **The Gate:** **YOU (The User)** approve the draft.
6.  **The Sin:** Final Polish (Upscale, Noise, Watermark).

## 🛠️ Installation

```bash
# Clone the repository
git clone https://github.com/citadel-sin-vision/core.git
cd core

# Install dependencies (Requires CUDA 12+)
pip install -r requirements.txt

# Run the CLI
python main.py
```

## ⚠️ Warning

This engine utilizes **Uncensored** models. There are no safety guardrails.
The generated content is indistinguishable from reality. Use responsibly.