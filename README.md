# AI-Powered HR Assistant

An AI-powered HR chatbot that answers employee questions by calling the right tools automatically. Built with LangGraph, Groq (LLaMA 3.3), and Gradio.

---

## Features

- **Employee details** — retrieve name, department, and role by employee ID
- **Leave balance** — check remaining annual, sick, and personal leave days
- **Interview questions** — generate role-specific interview questions
- **Multi-turn memory** — remembers the full conversation context
- **Tool calling** — the LLM decides which tool to call based on the user's question

---

## Project Structure

```
AI_Powered_HR_Assistant/
├── tools.py        # Mock HR data functions
├── assistant.py    # LangGraph agent with tool calling
├── app.py          # Gradio web UI
├── .env            # API keys (not committed)
└── README.md
```

---

## How It Works

The assistant uses a **LangGraph state graph** to manage the conversation flow:

```
User message
     ↓
 [chatbot node]  →  LLM decides: answer directly or call a tool?
     ↓
 [tools_condition]  →  tool call? → [tool node] → back to chatbot
     ↓
 Final answer returned to user
```

The LLM (LLaMA 3.3 70B via Groq) reads each tool's docstring to decide when and how to call it. After a tool runs, the result is fed back to the LLM to generate the final natural-language response.

---

## Tools

| Tool | Input | Returns |
|---|---|---|
| `get_employee_details` | `employee_id` | name, department, role |
| `check_leave_balance` | `employee_id` | annual, sick, personal days remaining |
| `generate_interview_questions` | `job_role` | list of interview questions |

**Available employee IDs for testing:** `E12345`, `E67890`, `E11111`, `E22222`, `E33333`

---

## Setup

### 1. Clone the repository

```bash
git clone <repo-url>
cd AI_Powered_HR_Assistant
```

### 2. Create and activate a virtual environment

```bash
python -m venv venv

# Windows
venv\Scripts\activate

# macOS / Linux
source venv/bin/activate
```

### 3. Install dependencies

```bash
pip install langchain langchain-groq langgraph langsmith gradio python-dotenv
```

### 4. Configure environment variables

Create a `.env` file in the project root:

```
GROQ_API_KEY=your_groq_api_key_here
LANGCHAIN_API_KEY=your_langsmith_api_key_here
LANGCHAIN_TRACING_V2=true
LANGCHAIN_PROJECT=hr-assistant
```

- Get a **Groq API key** at [console.groq.com/keys](https://console.groq.com/keys) (free)
- Get a **LangSmith API key** at [smith.langchain.com](https://smith.langchain.com) (optional, for tracing)

---

## Running the App

### Web UI (Gradio)

```bash
python app.py
```

Open [http://127.0.0.1:7860](http://127.0.0.1:7860) in your browser.

### Terminal mode

```bash
python assistant.py
```

---

## Example Conversations

**Leave balance:**
```
User:      What is my leave balance? My ID is E12345.
Assistant: You have 12 annual leave days, 5 sick days, and 2 personal days remaining.
```

**Employee details:**
```
User:      Can you get details for employee E33333?
Assistant: Eva Martinez works in the Engineering department as a Data Scientist.
```

**Interview questions:**
```
User:      Generate interview questions for a Software Engineer.
Assistant: Here are some questions:
           1. Explain the difference between object-oriented and functional programming.
           2. What is the difference between REST and GraphQL?
           ...
```

---

## Tech Stack

| Component | Technology |
|---|---|
| LLM | LLaMA 3.3 70B via Groq |
| Agent framework | LangGraph |
| LLM integration | LangChain |
| Observability | LangSmith |
| Web UI | Gradio 6 |
