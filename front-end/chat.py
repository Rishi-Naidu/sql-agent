from dataclasses import dataclass
import streamlit as st
import os
import sys

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '../../..')))
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '../..')))
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from sqlagent.agent.agent import run_chat_agent

@dataclass
class Message:
    actor: str
    payload: str

def main():
    USER = "user"
    ASSISTANT = "ai"
    MESSAGES = "messages"
    
    if MESSAGES not in st.session_state:
        st.session_state[MESSAGES] = [Message(actor=ASSISTANT, payload="Hi! How can I help you?")]
    
    # Display chat messages
    for msg in st.session_state[MESSAGES]:
        st.chat_message(msg.actor).write(msg.payload)
    
    # Chat input
    prompt: str = st.chat_input("Enter a prompt here")
    if prompt:
        st.session_state[MESSAGES].append(Message(actor=USER, payload=prompt))
        st.chat_message(USER).write(prompt)
        
        # Get response from agent
        response = run_chat_agent(prompt)
        
        # Display response
        st.session_state[MESSAGES].append(Message(actor=ASSISTANT, payload=response))
        st.chat_message(ASSISTANT).write(response)

if __name__ == "__main__":
    main()
