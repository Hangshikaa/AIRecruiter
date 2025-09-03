import streamlit as st
import PyPDF2
from google import genai  # or whichever Gemini/OpenAI client you used
import os

# Load API key (set this in Streamlit Cloud or Replit Secrets, not in code)
API_KEY = os.getenv("GEMINI_API_KEY")

# Initialize Gemini/OpenAI client
client = genai.Client(api_key=API_KEY)

# ================== Helper Functions ==================
def analyze_resume(file):
    """Extract text from PDF and analyze using Gemini/AI model."""
    pdf_reader = PyPDF2.PdfReader(file)
    text = ""
    for page in pdf_reader.pages:
        text += page.extract_text() or ""
    
    # Send to AI model
    response = client.generate_text(
        model="gemini-pro",
        prompt=f"Analyze this resume and provide strengths, weaknesses, and suggestions:\n\n{text}"
    )
    return response.text

def chatbot_response(query):
    """Generate chatbot response using Gemini/AI model."""
    response = client.generate_text(
        model="gemini-pro",
        prompt=f"You are a helpful recruitment assistant. User asked: {query}"
    )
    return response.text

# ================== Streamlit UI ==================
st.title("🤖 AI-Powered Chatbot & Resume Scanner")

# Sidebar
st.sidebar.title("Navigation")
choice = st.sidebar.radio("Choose a mode:", ["Chatbot", "Resume Analysis"])

if choice == "Chatbot":
    st.header("💬 Chat with AI Recruiter")
    user_input = st.text_input("Ask me anything about jobs, interviews, or resumes:")
    if st.button("Send") and user_input:
        answer = chatbot_response(user_input)
        st.success(answer)

elif choice == "Resume Analysis":
    st.header("📄 Upload Resume for AI Analysis")
    uploaded_file = st.file_uploader("Upload your resume (PDF only)", type=["pdf"])
    if uploaded_file is not None:
        with st.spinner("Analyzing your resume..."):
            result = analyze_resume(uploaded_file)
            st.subheader("🔍 AI Analysis")
            st.write(result)
