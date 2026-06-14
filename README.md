# ⚡ Prompt Craft Studio Pro
 
An advanced AI-powered prompt engineering playground built with Streamlit and Google Gemini. It lets you transform raw text or concepts into polished outputs using pre-engineered system prompts — with full control over model temperature and a live session history.
 
---
 
## 🚀 Features
 
- **Three Transformation Modes** — choose how the AI should reconstruct your input:
  - 🧒 **Explain Like I'm 5 (ELI5)** — breaks down complex topics into simple, intuitive analogies
  - 💼 **Professional Rewrite** — upgrades tone and vocabulary to corporate-communication standards
  - 📚 **Study Plan Generator** — creates a structured, milestone-based learning strategy
- **Temperature Control** — a sidebar slider (0.0 → 1.0) lets you tune model creativity vs. factual precision before each run
- **Prompt Inspector Tab** — reveals the exact engineered prompt string sent to Gemini, making the system's mechanics fully transparent
- **Session History** — every run is logged in the sidebar with its mode, temperature, and a preview of the input; the full history can be cleared at any time
- **Character & Token Counter** — live metadata display in the input workspace
---
 
## 🛠️ Tech Stack
 
| Layer | Technology |
|---|---|
| Frontend / UI | [Streamlit](https://streamlit.io) |
| LLM Backend | [Google Gemini 2.5 Flash](https://ai.google.dev/) via `google-generativeai` |
| Language | Python 3.9+ |
| State Management | Streamlit `session_state` |
 
---
 
## 📦 Installation
 
```bash
# 1. Clone the repository
git clone https://github.com/your-username/prompt-craft-studio-pro.git
cd prompt-craft-studio-pro
 
# 2. Create and activate a virtual environment (recommended)
python -m venv venv
source venv/bin/activate        # macOS/Linux
venv\Scripts\activate           # Windows
 
# 3. Install dependencies
pip install streamlit google-generativeai
```
 
---
 
## 🔑 API Key Setup
 
This project requires a **Google Gemini API key**.
 
1. Get your key from [Google AI Studio](https://aistudio.google.com/app/apikey)
2. Set it as an environment variable:
```bash
# macOS/Linux
export GEMINI_API_KEY="your_api_key_here"
 
# Windows (Command Prompt)
set GEMINI_API_KEY=your_api_key_here
 
# Windows (PowerShell)
$env:GEMINI_API_KEY="your_api_key_here"
```
 
> ⚠️ Never hardcode your API key directly in the source file.
 
---
 
## ▶️ Running the App
 
```bash
streamlit run app.py
```
 
The app will open automatically in your browser at `http://localhost:8501`.
