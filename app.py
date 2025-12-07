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
# App Title and Description
# -----------------------------
st.set_page_config(page_title="Council of the Mind", page_icon="🧠")
st.title("🧠 Council of the Mind")
st.markdown("""
Enter a situation, problem, or question.  
Three inner voices — **Rational**, **Emotional**, and **Creative** — will discuss it.  
Then the **Integrator** will synthesize their insights into one balanced reflection.
""")

# -----------------------------
# Agent Definitions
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
# Gemini Response Generation
# -----------------------------
def generate_agent_response(agent_type, user_input):
    prompt = f"""
    Role: {AGENTS[agent_type]['role']}
    Situation: The user is facing the following dilemma — "{user_input}"
    Respond as this inner voice, offering perspective and insight in a warm, reflective tone.
    Keep the response under 120 words.
    """

    # ✅ Use model available in your account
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

    # ✅ Use thoughtful model for synthesis
    model = genai.GenerativeModel("models/gemini-pro-latest")
    try:
        response = model.generate_content(prompt)
        return response.text.strip() if response.text else "All minds agree — balance is key."
    except Exception as e:
        return f"⚠️ (Synthesis Error: {e})"


# -----------------------------
# User Input
# -----------------------------
user_input = st.text_area("🗣️ What's on your mind?", placeholder="e.g. I'm not sure whether to change my career path...")

if st.button("Consult the Council"):
    if not user_input.strip():
        st.warning("Please enter a situation or question.")
    else:
        with st.spinner("Consulting your inner council..."):
            rational_text = generate_agent_response("Rational", user_input)
            emotional_text = generate_agent_response("Emotional", user_input)
            creative_text = generate_agent_response("Creative", user_input)
            synthesis_text = generate_synthesis_response(user_input, rational_text, emotional_text, creative_text)

        # -----------------------------
        # Display Responses
        # -----------------------------
        st.subheader("🧠 Council Responses")
        cols = st.columns(3)
        for i, (agent, data) in enumerate(AGENTS.items()):
            with cols[i]:
                st.markdown(f"### {data['emoji']} {agent} Mind")
                st.write(eval(f"{agent.lower()}_text"))

        st.markdown("---")
        st.subheader("🌿 Integrator's Reflection")
        st.success(synthesis_text)

# -----------------------------
# Footer
# -----------------------------
st.markdown("<br><hr><center>✨ Powered by Gemini 2.5 | Created by Gaurav ✨</center>", unsafe_allow_html=True)
