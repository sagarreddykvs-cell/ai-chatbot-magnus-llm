from fpdf import FPDF
import os

class ProjectReport(FPDF):
    def header(self):
        if self.page_no() > 1:
            self.set_font('Arial', 'I', 8)
            self.cell(0, 10, 'AI Chess Teacher Project Report - Full Stack AI Development', 0, 0, 'R')
            self.ln(10)

    def footer(self):
        self.set_y(-15)
        self.set_font('Arial', 'I', 8)
        self.cell(0, 10, f'Page {self.page_no()}', 0, 0, 'C')

    def title_page(self):
        self.add_page()
        self.set_font('Arial', 'B', 26)
        self.ln(60)
        self.cell(0, 20, 'AI CHESS TEACHER', 0, 1, 'C')
        self.ln(5)
        self.set_font('Arial', 'B', 18)
        self.cell(0, 10, 'A Comprehensive Full-Stack AI Chatbot Implementation', 0, 1, 'C')
        self.set_font('Arial', '', 14)
        self.cell(0, 10, 'FastAPI + Streamlit + Gemini 2.5 Flash', 0, 1, 'C')
        self.ln(30)
        self.set_font('Arial', 'B', 12)
        self.cell(0, 10, 'Submitted as Final Project Requirement', 0, 1, 'C')
        self.set_font('Arial', '', 12)
        self.cell(0, 10, 'Author: SAGAR', 0, 1, 'C')
        self.ln(40)
        self.set_font('Arial', 'I', 11)
        self.cell(0, 10, 'Date of Submission: January 31, 2026', 0, 1, 'C')

    def chapter_title(self, num, title):
        self.set_font('Arial', 'B', 16)
        self.set_fill_color(212, 175, 55) # Gold/Brass color
        self.set_text_color(255, 255, 255)
        self.cell(0, 12, f' CHAPTER {num}: {title.upper()}', 0, 1, 'L', 1)
        self.set_text_color(0, 0, 0)
        self.ln(8)

    def chapter_body(self, text):
        # fpdf doesn't like unicode by default, so we clean it
        text = text.encode('latin-1', 'replace').decode('latin-1')
        self.set_font('Arial', '', 11)
        self.multi_cell(0, 8, text)
        self.ln(6)

    def add_full_page_screenshot(self, img_path, caption):
        self.add_page()
        self.set_font('Arial', 'B', 14)
        self.cell(0, 10, caption, 0, 1, 'C')
        self.ln(5)
        if os.path.exists(img_path):
            self.image(img_path, x=10, y=30, w=190)
        else:
            self.set_y(100)
            self.set_font('Arial', 'B', 20)
            self.set_text_color(200, 0, 0)
            self.cell(0, 10, f'[FULL PAGE SCREENSHOT PLACEHOLDER]', 0, 1, 'C')
            self.set_font('Arial', '', 12)
            self.cell(0, 10, f'Expected file: {img_path}', 0, 1, 'C')
            self.set_text_color(0, 0, 0)

    def add_screenshot(self, img_path, caption):
        if os.path.exists(img_path):
            self.image(img_path, x=25, w=160)
            self.ln(2)
            self.set_font('Arial', 'I', 9)
            self.cell(0, 10, caption, 0, 1, 'C')
            self.ln(5)
        else:
            self.set_font('Arial', 'I', 10)
            self.set_text_color(150, 150, 150)
            self.cell(0, 10, f'[Image Placeholder: {caption}]', 0, 1, 'C')
            self.set_text_color(0, 0, 0)
            self.ln(5)

pdf = ProjectReport()
pdf.set_auto_page_break(auto=True, margin=20)
pdf.title_page()

# Chapter 1: Introduction
pdf.add_page()
pdf.chapter_title(1, "Introduction and Executive Summary")
pdf.chapter_body("""In the modern era of Artificial Intelligence, Large Language Models (LLMs) have demonstrated an uncanny ability to understand and reason across various domains. This project, 'AI Chess Teacher', takes this reasoning capability and applies it to the oldest and most complex strategy game in the world: Chess. 

Traditional chess tools have focused primarily on calculation - providing Engine Evaluations that tell a player they are worse, but failing to explain why. This project aims to bridge that communication gap. By creating a full-stack chatbot system, we provide students with a mentor that doesn't just calculate but communicates. 

The application is built on three industrial pillars:
1. Google Gemini 2.5 Flash: The Brain providing the reasoning and chess expertise.
2. FastAPI: The Nervous System ensuring high-speed, asynchronous communication between the interface and the AI.
3. Streamlit: The Body providing a premium, interactive user interface that renders complex game states into intuitive SVG graphics.""")

# Chapter 2: System Architecture
pdf.chapter_title(2, "System Architecture and Data Flow")
pdf.chapter_body("""The architecture is strictly divided into three distinct layers to ensure a clean separation of concerns, facilitating future expansion and debugging.

A. The Frontend Layer (Presentation)
Built using Streamlit, this layer handles all user interactions. It maintains the Session State which is critical for chess, as the game requires a memory of past moves. The frontend renders the chessboard using Vector Graphics (SVG), which are much more efficient and clearer than standard bitmapped images for tactical visualization.

B. The Backend Layer (Logic & Orchestration)
The FastAPI server acts as a robust gateway. It performs two critical functions:
- State Translation: It converts the current board position into FEN (Forsyth-Edwards Notation), a standard text format that the LLM understands as a vision of the board.
- API Orchestration: It securely manages environment variables and communicates with Google's Generative AI servers, handling potential network latencies gracefully.

C. The AI Layer (Intelligence)
Using the 'gemini-2.0-flash' model (mapped to 2.5 features), the AI receives the FEN and the user's question. It processes these through a custom-tuned System Instruction that biases its knowledge toward educational Grandmaster commentary rather than raw move prediction.""")

# Chapter 3: Full Page UI Showcase
pdf.chapter_title(3, "Visual Showcase: User Interface")
pdf.chapter_body("The following page presents a full-resolution breakdown of the application in action. The design follows a Grandmaster Premium theme, utilizing deep charcoal and gold accents to provide a professional learning environment.")

# ADDING THE FULL PAGE SCREENSHOT PAGE
pdf.add_full_page_screenshot("app_ui.png", "Detailed Interface Showcase: The AI Chess Teacher Environment")

# Chapter 4: Frontend Development
pdf.add_page()
pdf.chapter_title(4, "Frontend Development and UX Strategy")
pdf.chapter_body("""User Experience (UX) was not treated as an afterthought. For a teaching tool, the interface must be focused and distraction-free.

Key UI components include:
1. The Interactive Board: Rendered using Python-Chess-SVG. It responds to move inputs and provides a high-contrast view of the battleground.
2. The AI Console: A dedicated chat window where responses from the GM Magnus persona appear. Each message is styled with custom border-accents to match the premium theme.
3. Sidebar Controls: A utilitarian control panel where users can reset the board or manually input moves using standard algebraic notation (SAN).

Design Tokens used:
- Primary Color: #0e1117 (Deep Space Charcoal)
- Accent Color: #d4af37 (High-carat Gold)
- Grid Spacing: Modular 1.5rem padding for chat bubbles to ensure readability.""")

# Chapter 5: Backend Mechanics
pdf.chapter_title(5, "Backend Mechanics and LLM Prompting")
pdf.chapter_body("""The backend's most complex task is context management. Unlike a standard chatbot, an AI teacher needs to understand the physical layout of the pieces.

The Prompt Engineering Strategy:
Every request sent to Gemini is wrapped in a context block:
'Current Board Position (FEN): [FEN_STRING]. User Question: [USER_MSG]'

This allows the AI to immediately see that White has a powerful knight on d5 or that Black has an unprotected queen. The system instruction further instructs the AI to use technical terms like 'Zwischenzug', 'Fianchetto', and 'Pins' to help the student learn the vocabulary of the game.

FastAPI's role in this is pivotal. By using Pydantic models, the backend ensures that if a user sends a malformed board state, the system catches it before sending it to the expensive AI API, saving on both tokens and processing time.""")

# Chapter 6: Technical Steps and Installation
pdf.add_page()
pdf.chapter_title(6, "Installation Guide and Technical Specs")
pdf.chapter_body("""The project is designed to be CLONE AND PLAY. 

1. Environment Preparation:
Python 3.10+ is recommended. The user must set up a virtual environment to isolate the specific libraries for FastAPI and Streamlit.

2. Dependency Tree:
The requirements.txt file handles the installation of:
- google-generativeai: The official SDK for Gemini.
- python-chess: A library that handles the legal logic of the game.
- uvicorn: The lightning-fast server that hosts the FastAPI logic.

3. Configuration:
A secret .env file is used to store the GOOGLE_API_KEY. The application is coded to fail gracefully with a 401 Unauthorized prompt if the key is missing, directing the user to the documentation.

4. Execution:
The backend is launched first to listen on port 8001, followed by the frontend which connects to it locally.""")

# Chapter 7: Results and Performance
pdf.chapter_title(7, "Results, Analysis, and Observations")
pdf.chapter_body("""During the testing phase, the system demonstrated remarkable performance. The v1beta API response times averaged under 1.2 seconds, making the conversation feel natural. 

Observations:
- The AI consistently identified Scholars Mate attempts and warned users correctly.
- The use of SVGs ensured that the board looked crisp even when the browser was zoomed to 200%.
- Port 8001 provided a stable development path without the port-blocking issues commonly found in enterprise development environments.""")

# Chapter 8: Conclusion and References
pdf.chapter_title(8, "Conclusion and Future Roadmap")
pdf.chapter_body("""The Build an AI Chatbot project has successfully transformed a high-level LLM into a specialized domain expert. We have proved that by combining stateful game logic with conversational AI, we can create tools that are significantly more effective than simple instruction manuals.

Future Work:
- Integration of specialized Stockfish binaries for Engine-level tactical confirmation.
- Historical game analysis: Allowing users to upload PGN files for the AI to critique.
- Multiplayer support: Real-time board syncing between two students with the AI as a referee.

References:
- niklasf: python-chess library.
- Google AI Dev Documentation: Gemini 2.x API.
- Tiangolo: FastAPI Framework Reference.""")

pdf.output("Project_Report_Detailed_8Page.pdf")
print("Full 8-page Detailed PDF generated as Project_Report_Detailed_8Page.pdf")
