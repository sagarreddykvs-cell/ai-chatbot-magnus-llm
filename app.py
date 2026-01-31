import streamlit as st
import requests
import chess
import chess.svg
import base64
from dotenv import load_dotenv
import os

load_dotenv()

# Page Config
st.set_page_config(
    page_title="GM Magnus | AI Chess Teacher",
    page_icon="♟️",
    layout="wide"
)

# Custom CSS for Premium Look
st.markdown("""
    <style>
    .main {
        background-color: #0e1117;
        color: #ffffff;
    }
    .stChatFloatingInputContainer {
        bottom: 20px;
    }
    .chat-bubble {
        padding: 1.5rem;
        border-radius: 15px;
        margin-bottom: 1rem;
        border-left: 5px solid #d4af37;
        background: rgba(255, 255, 255, 0.05);
    }
    h1, h2, h3 {
        font-family: 'Playfair Display', serif;
        color: #d4af37 !important;
    }
    .stButton>button {
        background-color: #d4af37;
        color: black;
        border-radius: 5px;
        border: none;
        font-weight: bold;
        transition: 0.3s;
    }
    .stButton>button:hover {
        background-color: #b8962e;
        color: white;
    }
    .css-1d391kg {
        background-color: #1a1c24;
    }
    </style>
    """, unsafe_allow_html=True)

# Session State Initialization
if "messages" not in st.session_state:
    st.session_state.messages = []
if "board" not in st.session_state:
    st.session_state.board = chess.Board()

def render_svg(svg):
    """Renders the given svg string."""
    b64 = base64.b64encode(svg.encode('utf-8')).decode("utf-8")
    html = f'<img src="data:image/svg+xml;base64,{b64}" style="width: 100%; max-width: 500px; border: 5px solid #333; border-radius: 10px;"/>'
    return html

# Sidebar
with st.sidebar:
    st.title("♟️ Controls")
    if st.button("🔄 Reset Game"):
        st.session_state.board = chess.Board()
        st.session_state.messages = []
        st.rerun()
    
    st.markdown("---")
    st.subheader("Move Entry")
    move_input = st.text_input("Enter Move (e.g., e4, Nf3, e2e4):", key="move_input")
    if st.button("Make Move"):
        try:
            st.session_state.board.push_san(move_input)
            st.success(f"Move {move_input} applied!")
            st.rerun()
        except ValueError:
            st.error("Invalid move. Use SAN (e4) or UCI (e2e4).")

    st.markdown("---")
    st.info("Ask GM Magnus for advice on the current position or general chess theory.")

# Main UI
st.title("Chess Teacher AI")
st.subheader("Learn with Grandmaster Magnus")

col1, col2 = st.columns([1, 1])

with col1:
    st.markdown("### The Board")
    board_svg = chess.svg.board(st.session_state.board)
    st.markdown(render_svg(board_svg), unsafe_allow_html=True)
    st.caption(f"Current FEN: {st.session_state.board.fen()}")

with col2:
    st.markdown("### Chat with GM Magnus")
    
    # Display chat messages
    chat_container = st.container(height=500)
    for message in st.session_state.messages:
        with chat_container.chat_message(message["role"]):
            st.markdown(message["content"])

    # Chat input
    if prompt := st.chat_input("Ask a question..."):
        st.session_state.messages.append({"role": "user", "content": prompt})
        with chat_container.chat_message("user"):
            st.markdown(prompt)

        # Call Backend
        with st.spinner("GM Magnus is thinking..."):
            try:
                backend_url = "http://127.0.0.1:8001/chat"
                payload = {
                    "message": prompt,
                    "fen": st.session_state.board.fen()
                }
                response = requests.post(backend_url, json=payload)
                if response.status_code == 200:
                    ai_response = response.json()["response"]
                    st.session_state.messages.append({"role": "assistant", "content": ai_response})
                    with chat_container.chat_message("assistant"):
                        st.markdown(ai_response)
                else:
                    error_detail = response.json().get("detail", "No detail provided")
                    st.error(f"Backend Error ({response.status_code}): {error_detail}")
            except Exception as e:
                st.error(f"Error: {e}")
                print(f"DEBUG: Connection error to backend: {e}")

st.markdown("---")
st.markdown("<div style='text-align: center; color: #666;'>Built with ❤️ using FastAPI & Streamlit</div>", unsafe_allow_html=True)
