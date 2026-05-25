# AI Document Assistant

Agentic Document Assistant is a Python-based project that automates low-value document processing tasks such as text summarization using an agent-based workflow.  
Instead of relying on a single prompt-style interaction, this project demonstrates how an AI agent can plan steps, execute processing logic, and produce structured output.

---

## 🚀 Features

- Agent-based workflow for document processing
- Automated text summarization
- Clear separation of agent logic and processing logic
- Script-based execution (easy to run from terminal)
- Clean and interview-ready project structure

---

## 🧠 Concept Overview

Traditional AI usage focuses on single prompt → single response.

This project follows an **agentic approach**:
- The agent decides *how* to process the document
- Executes multiple steps (planning, summarizing, combining)
- Produces a final refined output

This mirrors real-world agentic AI systems used to automate repetitive and low-value tasks.

---

## 📁 Project Structure

```
Agentic-Document-Assistant/
│
├── openai_summarize/
│   ├── __init__.py
│   ├── agent.py              # Agent decision-making logic
│   └── openai_summarize.py   # Core summarization logic
│
├── test_summary.py           # Entry point to run the agent
├── README.md
├── setup.py
├── pyproject.toml
└── .gitignore
```

---

## ⚙️ Installation

Clone the repository:

```
git clone https://github.com/Adityaraj2066/Agentic-Document-Assistant.git
cd Agentic-Document-Assistant
```

Create and activate virtual environment (recommended):

```
python -m venv venv
venv\Scripts\activate
```

Install dependencies:

```
pip install -r requirements.txt
```

---

## ▶️ Usage

Run the agent from terminal:

```
python test_summary.py
```

Flow:
1. Input text is provided
2. Agent plans the processing steps
3. Document is summarized
4. Final output is printed

---

## 🧪 Sample Output

```
--- AGENT OUTPUT ---

Agentic AI systems go beyond simple prompt-based interactions by planning tasks,
invoking tools, and iterating on results. These systems are useful for automating
repetitive and low-value work.
```

---

## 🎯 Why This Project Is Useful

This project demonstrates:
- Understanding of agent-based AI concepts
- Automation-focused problem solving
- Clean Python project structuring
- Real-world engineering mindset beyond prompt usage

This project is intended as a learning and demonstration project
for understanding agent-based AI workflows in real-world systems.


---

## 🔮 Future Enhancements

- Multi-document processing
- Support for PDF and DOCX files
- Tool calling and memory integration
- Web-based interface

---

## 👤 Author

Aditya Raj  
Aspiring Software Engineer | AI Automation & Backend Development  
GitHub: https://github.com/Adityaraj2066

---

⭐ If you find this repository useful, consider giving it a star.
