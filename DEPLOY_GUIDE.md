# Citadel-Sin-Vision Deployment Protocol

## 1. Environment Setup (On the VPS)

Ensure you have **Python 3.10+** and **CUDA 12.1+** installed.

```bash
# Update System
sudo apt update && sudo apt install -y git python3-venv python3-pip ffmpeg

# Clone/Copy your repository
git clone <your-repo-url> citadel-core
cd citadel-core

# Create Virtual Environment (Critical for isolation)
python3 -m venv venv
source venv/bin/activate

# Install Dependencies
pip install --upgrade pip
pip install -r requirements.txt
```

## 2. The "Genesis" Download

Download the 13-model swarm. This will fetch ~85GB of data.
*Ensure you are in a `screen` or `tmux` session so it doesn't fail if SSH disconnects.*

```bash
python main.py download-models --all
```

## 3. The "System Upgrade" (Optimization)

**Crucial Step for your 98GB VRAM:**
Compile the models to TensorRT. This takes ~1 hour but makes generation instant.

```bash
python main.py optimize --level high
```

## 4. Launch The Citadel

You have three modes:

**Option A: Interactive Command Center (TUI)**
```bash
python main.py interactive
```

**Option B: Headless API Server (For your website)**
```bash
python src/server/api.py
```
*Server runs on port 8000.*

**Option C: Direct CLI Generation**
```bash
python main.py generate --prompt "A perfect storm" --optimize-gpu
```
