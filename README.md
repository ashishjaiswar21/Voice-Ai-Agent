# 🎙️ Voice-Controlled Local AI Agent

An end-to-end voice-based AI system that listens to user commands, converts speech to text, understands intent using LLMs, and performs real-world actions like file creation, code generation, and summarization — all through a clean UI.

---

## 🧠 Project Overview

This project demonstrates a complete **GenAI pipeline**:

🎤 Voice Input → 🔤 Speech-to-Text → 🧠 Intent Detection → ⚙️ Action → 🖥️ UI Output

---

## ⚙️ Features

- 🎤 Accepts microphone input or audio file upload
- 🔤 Converts speech to text using Whisper
- 🧠 Detects intent using LLM (Ollama / Groq / OpenAI)
- ⚙️ Executes actions:
  - Create files
  - Write code
  - Summarize text
  - General chat
- 🖥️ Displays everything in UI

---

## 🏗️ System Architecture

```
User Voice
   ↓
Speech-to-Text (Whisper)
   ↓
LLM (Intent Classification)
   ↓
Backend Logic (Python)
   ↓
File / Code Execution
   ↓
Streamlit / Gradio UI
```

---

## 🎯 Supported Intents

- 📝 Create File  
- 💻 Write Code  
- 📊 Summarize Text  
- 💬 General Chat  

---

## 🛠️ Tech Stack

### 🔙 Backend
- Python
- Whisper (Speech-to-Text)
- Ollama / Groq API (LLM)
- OS & File Handling

### 🎨 Frontend
- Streamlit / Gradio

---

## 🛡️ Safety Constraints

- All files are saved inside `output/` folder only
- Prevents overwriting system files
- Uses safe file handling methods

---

## 🚀 Setup Instructions

### 1. Clone Repository
```bash
git clone <your-repo-link>
cd voice_ai_agent
```

---

### 2. Create Virtual Environment
```bash
python -m venv venv
```

Activate:

Windows:
```bash
venv\Scripts\activate
```

Mac/Linux:
```bash
source venv/bin/activate
```

---

### 3. Install Dependencies
```bash
pip install -r requirements.txt
```

---

### 4. Add API Key (if using Groq/OpenAI)

Create `.env` file:

```env
GROQ_API_KEY=your_api_key_here
```

---

### 5. Run Project
```bash
python app.py
```

Open browser:
```
http://127.0.0.1:7860
```

---

## 📂 Project Structure

```
voice_ai_agent/
│
├── app.py
├── requirements.txt
├── .env
│
├── backend/
│   ├── stt.py
│   ├── intent_agent.py
│   ├── tools.py
│
└── output/
```

---

## 🎥 Deliverables

- ✅ GitHub Repository
- ✅ Technical Article (Medium / Dev.to)

---

## 💡 Bonus Features (Optional)

- Multiple commands in one input
- Confirmation before file creation
- Chat history memory
- Error handling

---

## 💼 Interview Explanation

“I built a voice-controlled AI agent that converts speech to text using Whisper, classifies user intent using an LLM, and executes local actions like file creation and code generation, all integrated into a Streamlit UI.”

---

## 🙌 Author

Ashish Kumar