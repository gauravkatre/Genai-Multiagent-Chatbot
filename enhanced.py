import streamlit as st
import google.generativeai as genai
import os
from dotenv import load_dotenv

# -----------------------------
# Load API Key
# -----------------------------
load_dotenv()
genai.configure(api_key=os.getenv("GOOGLE_API_KEY"))

# -----------------------------
# Page Configuration
# -----------------------------
st.set_page_config(page_title="Council of the Mind", page_icon="🧠", layout="centered")

# -----------------------------
# Custom CSS Styling
# -----------------------------
st.markdown("""
<style>
body {
    background: radial-gradient(circle at top left, #e8f0ff, #fdfdfd);
    font-family: 'Inter', sans-serif;
}
h1 {
    text-align: center;
    color: #1e293b;
    margin-bottom: 0.5rem;
}
p, textarea, div {
    font-size: 16px !important;
}
textarea {
    border-radius: 10px !important;
}
div.stButton > button:first-child {
    background-color: #3b82f6;
    color: white;
    border-radius: 10px;
    font-weight: 600;
    padding: 0.6rem 1.2rem;
    transition: all 0.3s ease;
}
div.stButton > button:first-child:hover {
    background-color: #2563eb;
    transform: scale(1.05);
}
div.stSpinner > div {
    color: #2563eb !important;
    font-weight: 600 !important;
}
.response-card {
    background-color: #ffffffdd;
    border-radius: 20px;
    box-shadow: 0px 6px 20px rgba(0,0,0,0.08);
    padding: 1.2rem;
    margin-bottom: 1rem;
    line-height: 1.5;
}
.response-card:hover {
    box-shadow: 0px 6px 25px rgba(0,0,0,0.12);
    transform: scale(1.01);
}
hr {
    border: none;
    border-top: 1px solid #dbeafe;
    margin: 2rem 0;
}
.footer {
    text-align: center;
    color: #555;
    font-size: 0.9rem;
    margin-top: 2.5rem;
    padding-top: 1rem;
    border-top: 1px solid #ddd;
}
.footer span {
    animation: glow 2s ease-in-out infinite alternate;
}
@keyframes glow {
    from { color: #3b82f6; }
    to { color: #60a5fa; }
}
</style>
""", unsafe_allow_html=True)

# -----------------------------
# App Header
# -----------------------------
st.title("🧠 Council of the Mind")
st.markdown("""
Welcome to your **inner council**.  
Enter a situation, problem, or question —  
and let your **Rational**, **Emotional**, and **Creative** minds discuss it.  
Finally, the **Integrator** will unite their voices into one balanced reflection.
""")

# -----------------------------
# Agent Setup
# -----------------------------
AGENTS = {
    "Rational": {
        "role": "You are the Rational Mind — logical, calm, and analytical. You value truth, evidence, and structure.",
        "emoji": "🧩"
    },
    "Emotional": {
        "role": "You are the Emotional Mind — compassionate, intuitive, and deeply attuned to feelings and human connection.",
        "emoji": "💖"
    },
    "Creative": {
        "role": "You are the Creative Mind — imaginative, playful, and open to new perspectives and metaphors.",
        "emoji": "🎨"
    }
}

# -----------------------------
# Gemini Response Functions
# -----------------------------
def generate_agent_response(agent_type, user_input):
    prompt = f"""
    Role: {AGENTS[agent_type]['role']}
    Situation: The user is facing the following dilemma — "{user_input}"
    Respond as this inner voice, offering perspective and insight in a warm, reflective tone.
    Keep the response under 120 words.
    """
    model = genai.GenerativeModel("models/gemini-2.5-flash-lite")
    try:
        response = model.generate_content(prompt)
        return response.text.strip() if response.text else "I'm thinking deeply about this..."
    except Exception as e:
        return f"⚠️ (API Error: {e})"


def generate_synthesis_response(user_input, rational_text, emotional_text, creative_text):
    prompt = f"""
    You are the Integrator — a calm, wise inner voice who listens to the Rational, Emotional, and Creative minds.
    The user asked: "{user_input}"

    Rational Mind said: {rational_text}
    Emotional Mind said: {emotional_text}
    Creative Mind said: {creative_text}

    Now, synthesize their insights into one cohesive reflection (max 150 words).
    """
    model = genai.GenerativeModel("models/gemini-pro-latest")
    try:
        response = model.generate_content(prompt)
        return response.text.strip() if response.text else "All minds agree — balance is key."
    except Exception as e:
        return f"⚠️ (Synthesis Error: {e})"


# -----------------------------
# User Input
# -----------------------------
st.markdown("### 🗣️ What's on your mind?")
user_input = st.text_area("", placeholder="e.g. I'm not sure whether to change my career path...")

if st.button("✨ Consult the Council"):
    if not user_input.strip():
        st.warning("Please enter a situation or question.")
    else:
        with st.spinner("🤔 The Council is deep in thought..."):
            rational_text = generate_agent_response("Rational", user_input)
            emotional_text = generate_agent_response("Emotional", user_input)
            creative_text = generate_agent_response("Creative", user_input)
            synthesis_text = generate_synthesis_response(user_input, rational_text, emotional_text, creative_text)

        # -----------------------------
        # Display Results
        # -----------------------------
        st.markdown("### 🧠 Council Responses")
        for agent, data in AGENTS.items():
            with st.expander(f"{data['emoji']} **{agent} Mind**"):
                st.markdown(f"<div class='response-card'>{eval(f'{agent.lower()}_text')}</div>", unsafe_allow_html=True)

        st.markdown("---")
        st.markdown("### 🌿 Integrator's Reflection")
        st.success(synthesis_text)

# -----------------------------
# Footer
# -----------------------------
st.markdown("""
<div class="footer">
✨ Powered by <span>Gemini 2.5</span> | Crafted with ❤️ by <b>Gaurav</b>
</div>
""", unsafe_allow_html=True)
