# ⚖️ LegalEase: AI Legal Assistant

LegalEase is a modern, responsive web application that serves as an AI-powered legal assistant. It helps users understand legal concepts, summarizes complex legal documents, provides a searchable database of common statutes, and features voice-to-text capabilities. 

The project uses a vanilla HTML/CSS/JavaScript frontend communicating with a lightweight Python/Flask backend that securely proxies requests to the **Google Gemini API**.

---

## ✨ Features

* **💬 Legal Chat:** An interactive chat interface powered by Gemini 2.5 Flash. Ask questions about civil rights, contract laws, or court processes and get plain-language explanations.
* **📄 Document Summarizer:** Upload legal documents (PDF, TXT, DOC, DOCX) or paste text directly to generate clear, structured summaries highlighting key points and critical clauses.
* **📚 Statute Browser:** A built-in, searchable library of common legal statutes (Constitutional, Criminal, Civil, Contract, etc.) with the ability to ask the AI for practical examples.
* **🎙️ Voice Input:** Integrated browser speech recognition allows users to ask legal questions hands-free.
* **⚙️ Secure API Configuration:** Users can input and save their API key directly in the browser (`localStorage`), keeping credentials out of the source code.

---

## 🛠️ Tech Stack

**Frontend:**
* HTML5, CSS3 (Custom variables, animations, dark-mode aesthetic)
* Vanilla JavaScript (ES6+)
* Web Speech API (SpeechRecognition for voice-to-text)

**Backend:**
* Python 3.x
* Flask (Web framework)
* Flask-CORS (Cross-Origin Resource Sharing)
* Google GenAI SDK (`google-genai`)

---

## 🚀 Getting Started

Follow these instructions to get a copy of the project up and running on your local machine.

### Prerequisites
You will need Python installed on your computer and an active API key from Google AI Studio. 
*Note: The frontend UI currently labels the settings input as "Anthropic API Key", but the backend is explicitly configured to use the Google Gemini (`gemini-2.5-flash`) model.*

### Installation & Setup

**1. Clone or Download the Project**
Save the HTML code as `index.html` and the Python code as `app.py` in the same project directory.

**2. Install Backend Dependencies**
Open your terminal, navigate to your project folder, and install the required Python packages:
```bash
pip install flask flask-cors google-genai
