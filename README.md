# AI Chess Teacher: Build an AI Chatbot Using LLMs

An intelligent, full-stack chess tutoring application powered by Gemini AI, FastAPI, and Streamlit.

## ♟️ Project Overview
This project provides a personalized chess coaching experience. Users can play moves on a digital board and chat with "Grandmaster Magnus," an AI persona designed to teach strategic principles, analyze positions, and explain the theory behind chess moves.

## 🚀 Features
- **Grandmaster AI Persona**: Deep chess knowledge integrated via Google Gemini LLM.
- **Interactive Board**: Visualize moves in real-time using `python-chess`.
- **Strategic Analysis**: The AI analyzes the board state (FEN) to provide context-aware advice.
- **Premium UI**: Elegant dark-themed interface built with Streamlit and custom CSS.
- **Robust Backend**: Fast and scalable API built with FastAPI.

## 🛠️ Technology Stack
- **Frontend**: Streamlit
- **Backend**: FastAPI
- **LLM**: Google Gemini 2.5 Flash
- **Logic**: Python-Chess
- **Language**: Python 3.9+

## 📦 Installation & Setup

### 1. Clone the Repository
```bash
git clone <your-repo-url>
cd chess-teacher-bot
```

### 2. Set Up Environment Variables
Create a `.env` file in the root directory:
```env
GOOGLE_API_KEY=your_gemini_api_key_here
```

### 3. Run the Backend
```bash
# From the project root
pip install -r backend/requirements.txt
python backend/main.py
```

### 4. Run the Frontend
Open a new terminal:
```bash
# From the project root
pip install -r frontend/requirements.txt
python -m streamlit run frontend/app.py
```

## 📜 Repository Structure
- `backend/`: FastAPI application and LLM logic.
- `frontend/`: Streamlit UI and board rendering.
- `Project_Report.pdf`: Official Detailed Project Report.
- `Project_Report.md`: Source documentation for the report.
