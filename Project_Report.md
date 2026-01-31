# Project Report: AI Chess Teacher Chatbot
**Course/Objective:** Design and implement a full-stack AI chatbot application.

---

## 1. Executive Summary
The "AI Chess Teacher" is a sophisticated digital tutor designed to bridge the gap between casual play and professional strategy. By combining the conversational power of Large Language Models (LLMs) with the precision of chess engines/logic, it provides a unique learning environment for players of all levels.

## 2. System Architecture
The application follows a classic client-server architecture:

- **Frontend (Streamlit)**: Serves as the user interface. It handles board visualization, user move input, and chat interaction. It communicates with the backend via RESTful API calls.
- **Backend (FastAPI)**: The central hub that processes requests. It manages the board state using `python-chess` and interfaces with the Google Gemini API.
- **LLM Layer (Gemini 1.5 Flash)**: Acts as the reasoning engine. It processes the game state (FEN) and user queries to generate educational responses.

### Data Flow:
1. User enters a move or question in the Streamlit UI.
2. Streamlit sends the message + current FEN to the FastAPI `/chat` endpoint.
3. FastAPI constructs a prompt for Gemini, including the board context.
4. Gemini returns a natural language response.
5. FastAPI sends this back to Streamlit, which updates the UI.

## 3. Design Decisions
- **FastAPI**: Chosen for its high performance, asynchronous support, and automatic documentation (Swagger UI).
- **Streamlit**: Selected for its ability to quickly create data-centric web applications with native support for state management.
- **Gemini 1.5 Flash**: Used for its speed and context window, allowing for fast chat interactions without high latency.
- **Dark Mode Aesthetics**: A "Grandmaster" theme was implemented using custom CSS to provide a premium, focused user experience.

## 4. Implementation Details
### 4.1 Backend
The backend utilizes Pydantic for data validation and `google-generativeai` for LLM orchestration. A specialized `SYSTEM_PROMPT` enforces the AI's identity as a professional coach.

### 4.2 Frontend
The board is rendered using SVG vectors converted to base64 for embedding in the Streamlit page. This ensures the board remains crisp at any resolution.

## 5. Steps to Run 
1. **Install Python 3.9+**
2. **Install Dependencies**: `pip install -r backend/requirements.txt frontend/requirements.txt`
3. **Configure API Key**: Set your `GOOGLE_API_KEY` in a `.env` file.
4. **Start Backend**: `uvicorn main:app --reload` from the backend folder.
5. **Start Frontend**: `streamlit run app.py` from the frontend folder.

## 6. Conclusion
The AI Chess Teacher demonstrates how modern LLMs can be specialized into niche domain experts. By integrating stateful game logic with conversational AI, we create a tool that is significantly more useful than a generic chatbot.
