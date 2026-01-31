from fpdf import FPDF

class PDF(FPDF):
    def header(self):
        self.set_font('Arial', 'B', 15)
        self.cell(0, 10, 'Project Report: AI Chess Teacher Chatbot', 0, 1, 'C')
        self.ln(10)

    def chapter_title(self, title):
        self.set_font('Arial', 'B', 12)
        self.cell(0, 10, title, 0, 1, 'L')
        self.ln(4)

    def chapter_body(self, body):
        self.set_font('Arial', '', 11)
        self.multi_cell(0, 8, body)
        self.ln()

pdf = PDF()
pdf.add_page()

content = [
    ("1. Executive Summary", "The 'AI Chess Teacher' is a sophisticated digital tutor designed to bridge the gap between casual play and professional strategy. By combining the conversational power of Large Language Models (LLMs) with the precision of chess engines/logic, it provides a unique learning environment for players of all levels. This project satisfies all requirements for a full-stack AI application including a robust backend, interactive frontend, and advanced AI integration."),
    ("2. System Architecture", "The application follows a modular client-server architecture:\n\n- Frontend (Streamlit): A responsive web interface that manages the UI state, renders the chessboard using SVG, and handles user inputs for moves and chat messages.\n- Backend (FastAPI): A high-performance REST API developed in Python. It maintains the chess board state using the 'python-chess' library and manages communication with the LLM.\n- LLM Layer (Gemini 2.5 Flash): The core intelligence engine. It receives the current board state (FEN) and user queries to provide strategic advice, tactial analysis, and educational feedback."),
    ("3. Design Decisions", "- FastAPI vs Flask/Django: FastAPI was chosen for its native asynchronous support, which is critical for handling LLM streaming/waiting periods without blocking.\n- Streamlit: Selected for its powerful 'session_state' management, allowing for a persistent chess game across multiple chat interactions.\n- Google Gemini 2.5 Flash: This specific model was chosen for its low latency and superior performance in specialized reasoning tasks like chess analysis.\n- Custom CSS Injection: To provide a 'Premium' feel, vanilla CSS was used to implement a deep charcoal and gold 'Grandmaster' theme, enhancing the user experience."),
    ("4. Screenshots & UI Description", "The application features a dual-layout design:\n- Left Pane: Interactive Chess Board with move validation.\n- Right Pane: A real-time chat window with 'GM Magnus'.\n- Sidebar: Game controls and manual move entry.\n\n[Instruction: To include actual screenshots in this report, please place 'app_screenshot.png' in the root directory and regenerate this PDF.]"),
    ("5. Steps to Run the Project", "1. Prerequisites: Install Python 3.9+ and pip.\n2. Clone/Download the repository.\n3. Environment Setup: Create a '.env' file in the root with your GOOGLE_API_KEY.\n4. Install Dependencies: Run 'pip install -r backend/requirements.txt -r frontend/requirements.txt'\n5. Run Backend: Navigate to 'backend/' and run 'python main.py' (Server starts on port 8001).\n6. Run Frontend: Navigate to 'frontend/' and run 'streamlit run app.py' (Server starts on 8502-850x)."),
    ("6. Conclusion", "The AI Chess Teacher successfully integrates complex game logic with modern LLMs. It demonstrates how AI can be more than a simple chatbot—it can be a specialized tool that understands context, logic, and human learning patterns.")
]

for title, body in content:
    pdf.chapter_title(title)
    pdf.chapter_body(body)

pdf.output("Project_Report.pdf")
print("PDF generated successfully: Project_Report.pdf")
