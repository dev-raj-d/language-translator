# 🌐 AI Language Translator

An experimental AI-powered language translation app that uses **Google Gemini 2.5 Flash** via **LangChain** to translate text between any two languages. Built as a personal exploration project to get hands-on with LLM APIs, prompt engineering, and different deployment patterns — all in one place.

---

## ✨ Features

- Translate text between any two languages (e.g., English → German, French → Japanese, etc.)
- Three interfaces to interact with the same AI engine:
  - **Terminal** — classic CLI input/output
  - **Streamlit** — interactive web UI
  - **FastAPI** — REST API endpoint (for integration or testing via Swagger)

---

## 🧠 How It Works

At the core is a LangChain pipeline that chains a ChatPromptTemplate with Google's gemini-2.5-flash model. The prompt instructs the model to act as a translator, taking the source language, target language, and user text as input.

```
User Input → Prompt Template → Gemini 2.5 Flash → Translated Output
```

---

## 🗂️ Project Structure

```
translator.py          # Terminal + FastAPI (commented) translation logic
translator_st.py       # Streamlit web UI
test_streamlit.py      # Quick sanity check for Streamlit setup
requirements.txt       # Python dependencies
.env                   # API keys (not committed)
README.md              # You are here
```

---

## 🚀 Getting Started

### Prerequisites

- Python 3.10+
- A [Google Gemini API key](https://aistudio.google.com/app/apikey)

### Installation

```bash
git clone https://github.com/your-username/language-translator.git
cd language-translator

python -m venv myvenv

# Windows
myvenv\Scripts\activate

# macOS / Linux
source myvenv/bin/activate

pip install -r requirements.txt
```

### Environment Setup

Create a .env file in the project root:

```env
GEMINI_API_KEY=your_gemini_api_key_here
```

---

## 🎮 Usage

### Option 1 — Terminal

Run the CLI version for a quick interactive translation:

```bash
py translator.py
# Enter your input language: English
# Enter desired output language: German
# Enter the text you want to translate: I like programming
# Ich mag Programmieren
```

### Option 2 — Streamlit (Web UI)

Launch the user-friendly web interface:

```bash
streamlit run translator_st.py
```

This opens a browser window where you can set the source/target languages, enter text, and click **Translate** to see the result.

### Option 3 — FastAPI (REST API)

The FastAPI endpoint is available but currently commented out in translator.py. To use it:

1. Uncomment the FastAPI-related blocks in translator.py (lines 82–138).
2. Start the server:

```bash
uvicorn translator:app --reload
```

3. Open http://127.0.0.1:8000/docs in your browser to test the /translate endpoint via Swagger UI.

**Request format:**

```json
{
  "input_language": "English",
  "output_language": "German",
  "text_input": "I like programming"
}
```

**Response:**

```json
{
  "translated text": "Ich mag Programmieren"
}
```

---

## 🛠️ Tech Stack

| Tool | Purpose |
|---|---|
| [LangChain](https://www.langchain.com/) | LLM orchestration and prompt templating |
| [Google Gemini 2.5 Flash](https://ai.google.dev/) | Translation engine |
| [Streamlit](https://streamlit.io/) | Web UI framework |
| [FastAPI](https://fastapi.tiangolo.com/) | REST API framework |
| [python-dotenv](https://github.com/theskumar/python-dotenv) | Environment variable management |

---

## 💬 A Note From the Builder

This project started as a way to explore how LLMs can be used for practical tasks beyond just chatting. It's intentionally kept simple — no databases, no auth, no microservices — because the goal was to understand the core mechanics of prompt engineering and LangChain chains before layering on complexity.


## 🧪 P.S. — Get Creative With It

Yay, you made it to the end of this readme!
This thing isn't limited to textbook languages. Try throwing something unexpected at it:

- **Melayu Kelate** ("Apa kabo?" → ...?)
- **Klingon** (tlhIngan Hol — because why not)
- **Dothraki** or **High Valyrian** (for when you need to negotiate with a dragon)
- **Elvish** (Sindarin or Quenya — impress your LOTR friends)

The model will do its best. Results may vary, but the fun is in finding out. Go crazy!

---
