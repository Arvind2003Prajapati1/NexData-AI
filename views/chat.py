import streamlit as st
from utils.ai_engine import ask_data_question

def show_chat_page():
    st.markdown("<h1 style='font-size: 2.5rem; margin-bottom: 8px;'>Chat with Data</h1>", unsafe_allow_html=True)
    st.markdown("<p style='color: #94a3b8; margin-bottom: 30px;'>Ask questions in natural language and get instant AI-powered answers</p>", unsafe_allow_html=True)
    
    st.markdown("""
    <div style="background: rgba(99,102,241,0.08); border: 1px solid rgba(99,102,241,0.15); 
                border-radius: 12px; padding: 16px 20px; margin-bottom: 25px;">
        <div style="display: flex; align-items: center; gap: 12px;">
            <span style="font-size: 1.5rem;">💡</span>
            <div>
                <div style="color: #818cf8; font-weight: 600; font-size: 0.9rem;">Example Questions</div>
                <div style="color: #94a3b8; font-size: 0.8rem;">"What is the highest revenue?" • "Show average by category" • "Find top 10 rows"</div>
            </div>
        </div>
    </div>
    """, unsafe_allow_html=True)
    
    if st.session_state.data is None:
        st.warning("Please upload a dataset from the 'Upload & Clean' page first.")
        return
        
    df = st.session_state.cleaned_data if st.session_state.cleaned_data is not None else st.session_state.data
    
    # Empty data protection
    if df is None or df.empty:
        st.error("❌ No data available. Please upload a valid dataset.")
        st.stop()
    
    # Initialize chat history and loading state
    if "messages" not in st.session_state:
        st.session_state.messages = []
        st.session_state.messages.append({"role": "assistant", "content": "Hello! I've loaded your data. What would you like to know?"})
    
    # Initialize loading state
    if "chat_loading" not in st.session_state:
        st.session_state.chat_loading = False

    # Custom CSS for chat messages
    st.markdown("""
    <style>
    .chat-user {
        background: linear-gradient(135deg, rgba(59, 130, 246, 0.2) 0%, rgba(99, 102, 241, 0.2) 100%);
        border: 1px solid rgba(59, 130, 246, 0.3);
        border-radius: 12px 12px 0 12px;
        padding: 15px;
        margin-bottom: 20px;
        margin-left: 20%;
        text-align: right;
    }
    .chat-bot {
        background: rgba(30, 41, 59, 0.6);
        border: 1px solid rgba(255, 255, 255, 0.1);
        border-radius: 12px 12px 12px 0;
        padding: 15px;
        margin-bottom: 20px;
        margin-right: 20%;
    }

    @media screen and (max-width: 768px) {
        .chat-user, .chat-bot {
            margin-left: 0 !important;
            margin-right: 0 !important;
            padding: 12px !important;
            font-size: 0.92rem;
        }
    }
    </style>
    """, unsafe_allow_html=True)

    # Display chat messages from history on app rerun
    for message in st.session_state.messages:
        if message["role"] == "user":
            st.markdown(f"<div class='chat-user'>👤 <b>You:</b><br>{message['content']}</div>", unsafe_allow_html=True)
        else:
            st.markdown(f"<div class='chat-bot'>🤖 <b>NexData AI:</b><br>{message['content']}</div>", unsafe_allow_html=True)

    st.markdown("---")
    
    import numpy as np
    num_cols = df.select_dtypes(include=[np.number]).columns.tolist()
    
    suggested_queries = ["-- Select a suggested query --"]
    suggested_queries.extend([
        "How many rows are in the dataset?",
        "What are all the columns?"
    ])
    
    for col in num_cols:
        suggested_queries.append(f"What is the highest {col}?")
        suggested_queries.append(f"What is the lowest {col}?")
        suggested_queries.append(f"What is the average {col}?")
        suggested_queries.append(f"What is the total sum of {col}?")
        
    selected_query = st.selectbox("Quick Queries (Auto-Generated)", suggested_queries)
    
    final_query = ""
    if selected_query != "-- Select a suggested query --":
        final_query = selected_query
    
    col1, col2 = st.columns(2)
    with col1:
        if st.button("Send", width='stretch', disabled=st.session_state.chat_loading) and final_query:
            st.session_state.chat_loading = True
            
            # Add user message to chat history
            st.session_state.messages.append({"role": "user", "content": final_query})
            
            # Get AI response
            with st.spinner("Analyzing data..."):
                response = ask_data_question(df, final_query)
                
            # Add assistant response to chat history
            st.session_state.messages.append({"role": "assistant", "content": response})
            
            # Limit chat history to last 20 messages (10 exchanges)
            if len(st.session_state.messages) > 20:
                # Keep the welcome message (index 0) and last 19 messages
                st.session_state.messages = [st.session_state.messages[0]] + st.session_state.messages[-19:]
            
            st.session_state.chat_loading = False
            st.rerun()
            
    with col2:
        if len(st.session_state.messages) > 1:
            if st.button("🗑️ Clear Chat History", width='stretch', disabled=st.session_state.chat_loading):
                st.session_state.messages = [{"role": "assistant", "content": "Hello! I've loaded your data. What would you like to know?"}]
                st.rerun()
        
    st.markdown("<p style='font-size: 0.8rem; color: #64748b; text-align: center;'>Our local AI runs securely on your machine. Data never leaves your computer.</p>", unsafe_allow_html=True)
