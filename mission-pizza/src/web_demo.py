import streamlit as st
import asyncio
import sys
import os

# Add src to path
# Add project root to path
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from src.agents.ordering_agent import OrderingAgent
from src.agents.scheduling_agent import SchedulingAgent

# Initialize Agents
if 'ordering_agent' not in st.session_state:
    st.session_state.ordering_agent = OrderingAgent()
if 'scheduling_agent' not in st.session_state:
    st.session_state.scheduling_agent = SchedulingAgent()
if 'messages' not in st.session_state:
    st.session_state.messages = []

st.set_page_config(page_title="Mission Pizza AI", page_icon="🍕")

st.title("🍕 Mission Pizza AI Agent")
st.markdown("Chat with the Pizza Agent to place an order!")

# Display chat history
for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

# Async runner
async def process_message(prompt):
    # 1. Ordering Agent
    result = await st.session_state.ordering_agent.run(prompt)
    
    response_text = result['response']
    
    # Add Agent Response to Chat
    st.session_state.messages.append({"role": "assistant", "content": response_text})
    with st.chat_message("assistant"):
        st.markdown(response_text)

    # 2. Check for Handoff
    if result.get("action") == "place_order" and result.get("data"):
        with st.chat_message("assistant"):
            st.markdown("*🔄 Connecting to Scheduling Agent...*")
        
        schedule_result = await st.session_state.scheduling_agent.coordinate_delivery(result["data"])
        
        final_msg = f"**Scheduling Agent**: {schedule_result['response']}"
        st.session_state.messages.append({"role": "assistant", "content": final_msg})
        with st.chat_message("assistant"):
            st.markdown(final_msg)

# User Input
if prompt := st.chat_input("What would you like to order?"):
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)
    
    asyncio.run(process_message(prompt))
