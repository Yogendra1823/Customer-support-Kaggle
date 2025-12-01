import streamlit as st
import time
import uuid
import json
from agent_system import process_ticket

# Page Config
st.set_page_config(
    page_title="AutoFlow-CX | Enterprise Agents",
    page_icon="🤖",
    layout="wide"
)

# Custom CSS for "Enterprise" feel
st.markdown("""
<style>
    .stChatMessage {
        background-color: #f0f2f6;
        border-radius: 10px;
        padding: 10px;
    }
    .stButton button {
        background-color: #0068c9;
        color: white;
    }
    .agent-step {
        padding: 8px;
        margin: 5px 0;
        border-left: 3px solid #0068c9;
        background-color: #f9f9f9;
        font-size: 0.9em;
    }
</style>
""", unsafe_allow_html=True)

# Header
st.title("🤖 AutoFlow-CX")
st.markdown("**Enterprise Multi-Agent Customer Support System**")

# Sidebar
with st.sidebar:
    st.header("Configuration")
    user_id = st.text_input("User ID", value="customer@example.com")
    st.markdown("---")
    st.markdown("### 🧠 Agent Status")
    
    status_container = st.empty()
    
    st.markdown("---")
    st.info("Powered by Google Gemini 2 Flash")

# Session State
if "messages" not in st.session_state:
    st.session_state.messages = []

# Display Chat History
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# Chat Input
if prompt := st.chat_input("Describe your issue..."):
    # User Message
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    # Agent Processing
    with st.chat_message("assistant"):
        message_placeholder = st.empty()
        
        # 1. Prepare Ticket
        ticket_data = {
            "id": f"TICKET-{uuid.uuid4().hex[:6].upper()}",
            "from": user_id,
            "subject": "User Inquiry", # Simplified for chat UI
            "body": prompt,
            "created_at": time.strftime("%Y-%m-%dT%H:%M:%SZ")
        }
        
        # 2. Visualize Steps (Simulated delay for UX)
        steps = [
            ("📥 Intake Agent", "Sanitizing PII & Structuring Data..."),
            ("🏷️ Classification Agent", "Analyzing Intent & Urgency..."),
            ("❤️ Sentiment Agent", "Detecting Emotional Tone..."),
            ("✍️ Response Agent", "Drafting Reply with Tools..."),
            ("🛡️ QA Agent", "Reviewing Draft for Policy..."),
            ("📝 Summarizer Agent", "Finalizing & Saving...")
        ]
        
        full_log = ""
        for agent, action in steps:
            status_container.markdown(f"**{agent}**\n\n{action}")
            full_log += f"**{agent}**: {action}\n\n"
            message_placeholder.markdown(full_log + "▌")
            time.sleep(0.8) # UX Pause
            
        # 3. Actual Processing
        result = process_ticket(ticket_data)
        
        # 4. Final Output
        status_container.success("Ticket Resolved!")
        
        final_response = result['final_reply']
        
        # Show structured data in expander
        with st.expander("🔍 View Agent Internals"):
            st.json(result)
            
        message_placeholder.markdown(final_response)
        
        st.session_state.messages.append({"role": "assistant", "content": final_response})
