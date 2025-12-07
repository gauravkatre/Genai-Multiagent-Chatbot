import streamlit as st
import time
import random

# Page configuration
st.set_page_config(
    page_title="Council of the Mind",
    page_icon="🧘‍♀️",
    layout="wide"
)

# Custom CSS
st.markdown("""
<style>
    .main {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
    }
    .stTextInput > div > div > input {
        border-radius: 20px;
    }
    .agent-rational {
        background-color: #8ABEB9;
        border-left: 4px solid #3b82f6;
        padding: 15px;
        border-radius: 10px;
        margin: 10px 0;
    }
    .agent-emotional {
        background-color: #53629E;
        border-left: 4px solid #f43f5e;
        padding: 15px;
        border-radius: 10px;
        margin: 10px 0;
    }
    .agent-creative {
        background-color: #4f46e5;
        border-left: 4px solid #f59e0b;
        padding: 15px;
        border-radius: 10px;
        margin: 10px 0;
    }
    .synthesis {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        color: white;
        padding: 20px;
        border-radius: 10px;
        margin: 15px 0;
    }
    .user-message {
        background-color: #4f46e5;
        color: white;
        padding: 15px;
        border-radius: 10px;
        margin: 10px 0;
        text-align: right;
    }
    h1 {
        color: white;
    }
    h2, h3 {
        color: white;
    }
</style>
""", unsafe_allow_html=True)

# Initialize session state
if 'messages' not in st.session_state:
    st.session_state.messages = []
if 'agent_counts' not in st.session_state:
    st.session_state.agent_counts = {'rational': 0, 'emotional': 0, 'creative': 0}

# Agent definitions
AGENTS = {
    'rational': {
        'name': '🧠 Rational Mind',
        'color': "#1c3967",
        'personality': 'Logical, analytical, focuses on facts and structured thinking'
    },
    'emotional': {
        'name': '❤️ Emotional Mind',
        'color': "#c48993",
        'personality': 'Empathetic, intuitive, focuses on feelings and values'
    },
    'creative': {
        'name': '💡 Creative Mind',
        'color': "#736c5f",
        'personality': 'Innovative, imaginative, thinks outside the box'
    }
}

def generate_response(agent_type, dilemma, response_count):
    """Generate contextual responses based on agent type and dilemma keywords"""
    
    dilemma_lower = dilemma.lower()
    
    if agent_type == 'rational':
        if response_count == 0:
            if 'career' in dilemma_lower:
                return "Let me analyze this logically. From a career perspective, we need to weigh factors like growth potential, financial stability, and long-term prospects."
            elif 'relationship' in dilemma_lower:
                return "Let me analyze this logically. We should examine the practical aspects: compatibility, shared goals, and sustainable commitment patterns."
            else:
                return "Let me analyze this logically. Let's break this down into quantifiable factors and assess each systematically."
        
        elif response_count == 1:
            pros = "New opportunities for growth, fresh perspectives, potential for improvement" if 'change' in dilemma_lower else "Stability, proven track record, familiar environment"
            cons = "Uncertainty, risk factors, adjustment period required" if 'change' in dilemma_lower else "Potential stagnation, missed opportunities, comfort zone limitations"
            recommendation = "Create a decision matrix with weighted criteria to evaluate objectively." if 'should' in dilemma_lower else "Gather more data points before committing to a course of action."
            
            return f"Here's my structured assessment:\n\n**Pros:** {pros}\n\n**Cons:** {cons}\n\n**Recommendation:** {recommendation}"
        
        else:
            if any(word in dilemma_lower for word in ['leave', 'quit']):
                return "The logical framework suggests calculating the opportunity cost and evaluating whether the expected value justifies the transition."
            elif 'start' in dilemma_lower:
                return "The logical framework suggests conducting a feasibility analysis with clear success metrics."
            else:
                return "The logical framework suggests establishing measurable outcomes to guide your decision."
    
    elif agent_type == 'emotional':
        if response_count == 0:
            if any(word in dilemma_lower for word in ['scared', 'afraid']):
                return "I sense there's more beneath the surface here. Your fear is valid—it's your intuition protecting you."
            elif 'happy' in dilemma_lower:
                return "I sense there's more beneath the surface here. Your joy is telling you something important about alignment with your values."
            else:
                return "I sense there's more beneath the surface here. How does this situation make you feel in your heart?"
        
        elif response_count == 1:
            if 'relationship' in dilemma_lower:
                return "Let's honor your feelings about this. Relationships thrive on emotional connection and mutual understanding. What does your heart tell you about this person?"
            elif 'passion' in dilemma_lower:
                return "Let's honor your feelings about this. Passion is fuel for the soul. Life is too short to ignore what makes you come alive."
            else:
                return "Let's honor your feelings about this. Your emotional response is data too—often the most honest kind."
        
        else:
            if any(word in dilemma_lower for word in ['people', 'family']):
                return "Consider the human element: The people you care about are affected by this choice. What kind of life do you want to share with them?"
            elif 'dream' in dilemma_lower:
                return "Consider the human element: Your dreams matter. They reflect your deepest values and aspirations."
            else:
                return "Consider the human element: Will this decision bring you closer to the person you want to become?"
    
    else:  # creative
        if response_count == 0:
            if 'either' in dilemma_lower or ' or ' in dilemma_lower:
                return "What if we reframe this entirely? Maybe this isn't an either/or situation—what would a third option look like?"
            elif 'stuck' in dilemma_lower:
                return "What if we reframe this entirely? Sometimes feeling stuck means you're on the verge of a breakthrough. What unconventional approach haven't you considered?"
            else:
                return "What if we reframe this entirely? Let's think beyond the obvious paths here."
        
        elif response_count == 1:
            if 'career' in dilemma_lower:
                return "Here's an interesting angle: What if you could design your ideal career from scratch, ignoring all shoulds? What would it look like?"
            elif 'change' in dilemma_lower:
                return "Here's an interesting angle: Change is the universe nudging you toward evolution. What if this is an invitation, not a problem?"
            else:
                return "Here's an interesting angle: What would your future self—five years from now—say about this moment?"
        
        else:
            if any(word in dilemma_lower for word in ['safe', 'risk']):
                return "Let me offer a creative perspective: The safe path has risks too—the risk of regret, stagnation, unfulfilled potential. What if the riskier path is actually the safer bet for your soul?"
            elif 'start' in dilemma_lower:
                return "Let me offer a creative perspective: Every expert was once a beginner who refused to give up. What small experiment could you run to test this idea?"
            else:
                return "Let me offer a creative perspective: What metaphor captures your situation? Sometimes answering that unlocks new insights."

def generate_synthesis(dilemma):
    """Generate a synthesis that integrates all three perspectives"""
    dilemma_lower = dilemma.lower()
    
    syntheses = []
    
    # First synthesis option
    if 'should' in dilemma_lower:
        synthesis1 = "After hearing from all three voices, here's what emerges:\n\nYour Rational Mind provides the framework for sound decision-making, your Emotional Mind connects you to what truly matters, and your Creative Mind opens new possibilities.\n\nThe path forward isn't about choosing one voice over the others—it's about integrating their wisdom. Consider making a small, reversible step first. Test the waters while honoring both logic and feeling."
    else:
        synthesis1 = "After hearing from all three voices, here's what emerges:\n\nYour Rational Mind provides the framework for sound decision-making, your Emotional Mind connects you to what truly matters, and your Creative Mind opens new possibilities.\n\nThe path forward isn't about choosing one voice over the others—it's about integrating their wisdom. Trust that you have all the information you need within you already."
    syntheses.append(synthesis1)
    
    # Second synthesis option
    if 'change' in dilemma_lower:
        synthesis2 = "The council has spoken, and here's the synthesis:\n\nLogic says to be strategic. Heart says to be authentic. Creativity says to be bold.\n\nAll three are right. The best decisions integrate all three perspectives. Change is both a risk and an opportunity—embrace both truths.\n\nYou're not meant to silence any voice—you're meant to conduct them like an orchestra."
    else:
        synthesis2 = "The council has spoken, and here's the synthesis:\n\nLogic says to be strategic. Heart says to be authentic. Creativity says to be bold.\n\nAll three are right. The best decisions integrate all three perspectives. Whatever you choose, choose with full awareness of what each voice is telling you.\n\nYou're not meant to silence any voice—you're meant to conduct them like an orchestra."
    syntheses.append(synthesis2)
    
    # Third synthesis option
    if any(word in dilemma_lower for word in ['afraid', 'scared']):
        synthesis3 = "Bringing it all together:\n\nYour logical mind, emotional core, and creative spirit have each shared their truth. The real wisdom lies in the space between them.\n\nCourage isn't the absence of fear—it's taking action while honoring your fear as valuable information.\n\nTrust yourself. You already know what to do—we're just helping you hear it more clearly."
    elif 'excited' in dilemma_lower:
        synthesis3 = "Bringing it all together:\n\nYour logical mind, emotional core, and creative spirit have each shared their truth. The real wisdom lies in the space between them.\n\nYour excitement is pointing toward something meaningful. Let logic help you plan the journey while creativity helps you enjoy it.\n\nTrust yourself. You already know what to do—we're just helping you hear it more clearly."
    else:
        synthesis3 = "Bringing it all together:\n\nYour logical mind, emotional core, and creative spirit have each shared their truth. The real wisdom lies in the space between them.\n\nEach voice has given you a piece of the puzzle.\n\nTrust yourself. You already know what to do—we're just helping you hear it more clearly."
    syntheses.append(synthesis3)
    
    return random.choice(syntheses)

# Header
col1, col2, col3 = st.columns([1, 2, 1])
with col2:
    st.title("🧘‍♀️ Council of the Mind")
    st.markdown("*Your inner voices collaborating to help you find clarity*")

# Sidebar
with st.sidebar:
    st.header("About the Council")
    st.markdown("Three distinct AI personalities represent parts of your psyche:")
    
    for agent_key, agent_info in AGENTS.items():
        st.markdown(f"**{agent_info['name']}**")
        st.caption(agent_info['personality'])
        st.markdown("---")
    
    if st.button("🔄 Reset Conversation", use_container_width=True):
        st.session_state.messages = []
        st.session_state.agent_counts = {'rational': 0, 'emotional': 0, 'creative': 0}
        st.rerun()
    
    # Mind Distribution
    if st.session_state.messages:
        st.header("📊 Mind Distribution")
        total = sum(st.session_state.agent_counts.values())
        if total > 0:
            for agent, count in st.session_state.agent_counts.items():
                percentage = (count / total) * 100
                st.markdown(f"**{AGENTS[agent]['name']}**")
                st.progress(percentage / 100)
                st.caption(f"{percentage:.1f}%")

# Main chat area
st.markdown("---")

# Display messages
if not st.session_state.messages:
    st.markdown("""
    <div style='text-align: center; padding: 50px; color: white;'>
        <h2>Welcome to Your Inner Council</h2>
        <p style='font-size: 1.2em;'>Share a dilemma, question, or decision you're facing.</p>
        <p>Three distinct voices—Rational, Emotional, and Creative—will discuss it and help you find clarity.</p>
        <br>
        <p><strong>Try asking:</strong></p>
        <p>• "Should I quit my job to pursue my passion?"</p>
        <p>• "I'm afraid to start a new relationship"</p>
        <p>• "How do I balance career and personal life?"</p>
    </div>
    """, unsafe_allow_html=True)
else:
    for msg in st.session_state.messages:
        if msg['type'] == 'user':
            st.markdown(f"<div class='user-message'>{msg['content']}</div>", unsafe_allow_html=True)
        elif msg['type'] == 'agent':
            agent_info = AGENTS[msg['agent']]
            st.markdown(f"""
            <div class='agent-{msg['agent']}'>
                <strong>{agent_info['name']}</strong><br>
                {msg['content']}
            </div>
            """, unsafe_allow_html=True)
        elif msg['type'] == 'synthesis':
            st.markdown(f"""
            <div class='synthesis'>
                <strong>⚖️ Synthesis</strong><br><br>
                {msg['content']}
            </div>
            """, unsafe_allow_html=True)

# Input area
st.markdown("---")
col1, col2 = st.columns([5, 1])

with col1:
    user_input = st.text_input(
        "Share your dilemma or question...",
        key="user_input",
        label_visibility="collapsed",
        placeholder="Type your question here..."
    )

with col2:
    submit_button = st.button("Send 📤", use_container_width=True)

# Process input
if submit_button and user_input:
    # Add user message
    st.session_state.messages.append({
        'type': 'user',
        'content': user_input
    })
    
    # Create a placeholder for progressive updates
    with st.spinner("The council is deliberating..."):
        time.sleep(0.5)
        
        # Generate responses from each agent
        for agent_key in ['rational', 'emotional', 'creative']:
            response = generate_response(
                agent_key, 
                user_input, 
                st.session_state.agent_counts[agent_key]
            )
            
            st.session_state.messages.append({
                'type': 'agent',
                'agent': agent_key,
                'content': response
            })
            
            st.session_state.agent_counts[agent_key] += 1
            time.sleep(1.2)
        
        # Generate synthesis
        time.sleep(1)
        synthesis = generate_synthesis(user_input)
        st.session_state.messages.append({
            'type': 'synthesis',
            'content': synthesis
        })
    
    st.rerun()

# Footer
st.markdown("---")
st.markdown("""
<div style='text-align: center; color: white; padding: 20px;'>
    <p>Built with Streamlit • Council of the Mind</p>
    <p style='font-size: 0.9em;'>A multi-agent self-reflection system for better decision-making</p>
</div>
""", unsafe_allow_html=True)