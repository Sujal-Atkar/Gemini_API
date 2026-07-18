# Gemini API Introduction

A beginner-friendly Python project demonstrating how to integrate Google's Gemini AI using the official Google GenAI SDK.

This project was built to understand the fundamentals of working with Large Language Models (LLMs), API authentication, environment variables, and AI application development using Python.

---

## Features

- Integrates Google's Gemini AI using the official Google GenAI SDK
- Secure API key management using `.env`
- Uses Python virtual environments for dependency isolation
- Generates AI responses from user prompts
- Clean and beginner-friendly project structure

---

## Project Structure

```text
Gemini_API/
│
├── app.py              # Main application
├── .env                # API key (ignored by Git)
├── .gitignore          # Git ignore rules
├── requirements.txt    # Project dependencies
├── README.md           # Project documentation
└── venv/               # Virtual environment (ignored by Git)
```

---

## Technologies Used

- Python 3
- Google GenAI SDK
- python-dotenv
- Git
- GitHub

---

## Installation

### 1. Clone the repository

```bash
git clone https://github.com/<your-username>/Gemini_API.git
```

### 2. Navigate to the project directory

```bash
cd Gemini_API
```

### 3. Create a virtual environment

```bash
python -m venv venv
```

### 4. Activate the virtual environment

**Windows (PowerShell)**

```powershell
.\venv\Scripts\Activate.ps1
```

### 5. Install dependencies

```bash
pip install -r requirements.txt
```

### 6. Create a `.env` file

```env
GEMINI_API_KEY=YOUR_API_KEY
```

### 7. Run the project

```bash
python app.py
```

---

## Learning Objectives

This project helped me understand:

- Working with AI APIs
- Using the Google GenAI SDK
- Managing API keys securely with `.env`
- Creating and using Python virtual environments
- Managing project dependencies with `requirements.txt`
- Building a clean Git and GitHub workflow

---

## Future Improvements

- Interactive terminal chatbot
- Conversation history
- Streaming AI responses
- Multiple Gemini model support
- PDF Question Answering
- Retrieval-Augmented Generation (RAG)
- Vector Database integration

---

## Author

**Sujal Atkar**

GitHub: https://github.com/Sujal-Atkar