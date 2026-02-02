import streamlit as st
import google.generativeai as genai
from dotenv import load_dotenv
import os
from personalities import PERSONALITIES

# Load environment variables
load_dotenv()

# Configure Gemini API
genai.configure(api_key=os.getenv("GEMINI_API_KEY"))

# Page configuration
st.set_page_config(
    page_title="Prompt Playground",
    page_icon="🎮",
    layout="wide"
)

# Title and description
st.title("🎮 Prompt Playground")
st.markdown("Experiment with Gemini AI - adjust temperature, tokens, and personality!")

# Sidebar controls
st.sidebar.header("⚙️ Controls")

# Personality selector
personality = st.sidebar.selectbox(
    "AI Personality",
    options=list(PERSONALITIES.keys()),
    help="Choose how the AI should respond"
)
st.sidebar.caption(f"*{PERSONALITIES[personality]['description']}*")

# Temperature slider
temperature = st.sidebar.slider(
    "Temperature",
    min_value=0.0,
    max_value=2.0,
    value=1.0,
    step=0.1,
    help="Controls randomness. Lower = focused, Higher = creative"
)

# Max tokens slider
max_tokens = st.sidebar.slider(
    "Max Output Tokens",
    min_value=50,
    max_value=2048,
    value=500,
    step=50,
    help="Maximum length of the response"
)

# Top-p slider (optional but useful)
top_p = st.sidebar.slider(
    "Top P",
    min_value=0.0,
    max_value=1.0,
    value=0.95,
    step=0.05,
    help="Nucleus sampling - considers tokens with top_p probability mass"
)

# Display current settings
st.sidebar.divider()
st.sidebar.subheader("Current Settings")
st.sidebar.code(f"""
Personality: {personality}
Temperature: {temperature}
Max Tokens: {max_tokens}
Top P: {top_p}
""")

# Initialize chat history in session state
if "messages" not in st.session_state:
    st.session_state.messages = []

# Display chat history
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# Chat input
if prompt := st.chat_input("Type your message here..."):
    # Add user message to chat history
    st.session_state.messages.append({"role": "user", "content": prompt})
    
    # Display user message
    with st.chat_message("user"):
        st.markdown(prompt)
    
    # Generate AI response
    with st.chat_message("assistant"):
        with st.spinner("Thinking..."):
            try:
                # Configure model with current settings
                generation_config = genai.GenerationConfig(
                    temperature=temperature,
                    max_output_tokens=max_tokens,
                    top_p=top_p
                )
                
                # Create model with personality
                model = genai.GenerativeModel(
                    model_name="gemini-2.5-flash-lite",
                    generation_config=generation_config,
                    system_instruction=PERSONALITIES[personality]["system_instruction"]
                )
                
                # Generate response
                response = model.generate_content(prompt)
                response_text = response.text
                
                # Display response
                st.markdown(response_text)
                
                # Add to chat history
                st.session_state.messages.append({
                    "role": "assistant",
                    "content": response_text
                })
                
            except Exception as e:
                st.error(f"Error: {str(e)}")
                st.info("Make sure your API key is valid and you have internet connection.")

# Clear chat button
if st.sidebar.button("🗑️ Clear Chat"):
    st.session_state.messages = []
    st.rerun()

# Info section
with st.sidebar.expander("ℹ️ About"):
    st.markdown("""
    **How to use:**
    1. Select a personality
    2. Adjust temperature & tokens
    3. Type your message
    4. See how settings affect responses!
    
    **Tips:**
    - Low temperature (0.1-0.5): Focused, consistent
    - High temperature (1.0-2.0): Creative, varied
    - Try same prompt with different settings!
    """)