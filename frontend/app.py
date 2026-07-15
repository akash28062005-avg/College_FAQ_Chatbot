import os
import sys

# ---------------- PROJECT PATH ----------------

PROJECT_ROOT = os.path.abspath(
    os.path.join(os.path.dirname(__file__), "..")
)

if PROJECT_ROOT not in sys.path:
    sys.path.insert(0, PROJECT_ROOT)

# ---------------- IMPORTS ----------------

import streamlit as st

from rag.embeddings import get_embedding_model
from rag.vectorstore import load_vector_store
from rag.retriever import create_retriever
from rag.llm import get_llm
from rag.prompt import get_prompt
from rag.rag_chain import create_rag_chain

# ---------------- PAGE CONFIG ----------------

st.set_page_config(
    page_title="CGC Landran AI Assistant",
    page_icon="🎓",
    layout="centered",
    initial_sidebar_state="collapsed"
)

# ---------------- CUSTOM CSS ----------------

st.markdown(
    """
<style>

.block-container{
    padding-top:2rem;
    padding-bottom:2rem;
}

.main-title{
    text-align:center;
    font-size:42px;
    font-weight:700;
    color:#1565C0;
}

.sub-title{
    text-align:center;
    font-size:18px;
    color:#616161;
    margin-bottom:25px;
}

.chat-user{
    background:#DCF8C6;
    padding:12px;
    border-radius:15px;
}

.chat-bot{
    background:#F3F3F3;
    padding:12px;
    border-radius:15px;
}

div.stButton > button{
    width:100%;
    border-radius:10px;
    height:48px;
    font-weight:bold;
}

.stChatInputContainer{
    border-radius:12px;
}

</style>
""",
    unsafe_allow_html=True
)

# ---------------- HEADER ----------------

st.markdown(
    """
<div class="main-title">
🎓 CGC Landran AI Assistant
</div>

<div class="sub-title">
Ask anything about Admissions, Courses, Hostel, Fees, Placements, Scholarships and Campus Facilities.
</div>
""",
    unsafe_allow_html=True
)

# ---------------- LOAD CHATBOT ----------------

@st.cache_resource
def load_chatbot():

    with st.spinner("Loading AI Assistant..."):

        embedding_model = get_embedding_model()

        vectorstore = load_vector_store(
            embedding_model
        )

        retriever = create_retriever(
            vectorstore
        )

        llm = get_llm()

        prompt = get_prompt()

        rag_chain = create_rag_chain(
            retriever,
            prompt,
            llm
        )

    return rag_chain

rag_chain = load_chatbot()

# ---------------- SESSION STATE ----------------

if "messages" not in st.session_state:
    st.session_state.messages = []

if "conversation_count" not in st.session_state:
    st.session_state.conversation_count = 0

    # ---------------- SIDEBAR ----------------

with st.sidebar:

    st.title("🎓 CGC AI")

    st.markdown("### About")

    st.info(
        """
CGC Landran AI Assistant

Ask questions about:

• Admission
• Courses
• Hostel
• Fees
• Placements
• Scholarships
• Campus Facilities
"""
    )

    st.divider()

    if st.button("🗑️ Clear Chat", use_container_width=True):

        st.session_state.messages = []

        st.session_state.conversation_count = 0

        st.rerun()

# ---------------- POPULAR QUESTIONS ----------------

st.subheader("💡 Popular Questions")

questions = [

    "What is the admission process?",

    "What courses are available at CGC?",

    "What is the hostel fee?",

    "Tell me about placements.",

    "What scholarships are available?",

    "What is the hostel fee structure?",

    "How can I apply for admission?",

    "What facilities are available on campus?"

]

cols = st.columns(2)

for index, question in enumerate(questions):

    if cols[index % 2].button(
        question,
        use_container_width=True
    ):

        st.session_state.messages.append(
            {
                "role": "user",
                "content": question
            }
        )

        with st.spinner("Searching CGC Knowledge Base..."):

            response = rag_chain.invoke(question)

            if hasattr(response, "content"):
                answer = response.content
            else:
                answer = str(response)

        st.session_state.messages.append(
            {
                "role": "assistant",
                "content": answer
            }
        )

        st.session_state.conversation_count += 1

        st.rerun()

# ---------------- CHAT HISTORY ----------------

st.divider()

for message in st.session_state.messages:

    with st.chat_message(message["role"]):

        st.markdown(message["content"])

# ---------------- CHAT INPUT ----------------

question = st.chat_input(
    "Ask your question about CGC Landran..."
)

if question:

    st.session_state.messages.append(
        {
            "role": "user",
            "content": question
        }
    )

    with st.chat_message("user"):

        st.markdown(question)

    with st.chat_message("assistant"):

        with st.spinner("Searching CGC Knowledge Base..."):

            response = rag_chain.invoke(question)

            if hasattr(response, "content"):
                answer = response.content
            else:
                answer = str(response)

            st.markdown(answer)

    st.session_state.messages.append(
        {
            "role": "assistant",
            "content": answer
        }
    )

    st.session_state.conversation_count += 1

    st.rerun()

    # ---------------- PROJECT INFORMATION ----------------

st.divider()

st.subheader("📊 Project Information")

col1, col2 = st.columns(2)

with col1:

    st.info(
        """
### 📚 Knowledge Base

**Documents :** 744

**Chunks :** 782

**Vector Database :** ChromaDB

**Embedding Model :**
BAAI/bge-small-en-v1.5
"""
    )

with col2:

    st.success(
        """
### 🤖 AI Technology

**LLM :** Llama 3.1 8B Instant

**Framework :** LangChain

**Retrieval :** MMR Search

**Status :** 🟢 Online
"""
    )

# ---------------- STATISTICS ----------------

st.divider()

col1, col2, col3 = st.columns(3)

with col1:
    st.metric(
        "💬 Questions Asked",
        st.session_state.conversation_count
    )

with col2:
    st.metric(
        "📄 Documents",
        "744"
    )

with col3:
    st.metric(
        "🧩 Chunks",
        "782"
    )

# ---------------- FOOTER ----------------

st.divider()

st.markdown("""
<style>

.footer{
    background:linear-gradient(90deg,#0F4C81,#1565C0);
    padding:20px;
    border-radius:12px;
    text-align:center;
    color:white;
    margin-top:20px;
    box-shadow:0px 4px 12px rgba(0,0,0,0.2);
}

.footer a{
    color:#FFD54F;
    text-decoration:none;
    font-weight:bold;
}

.footer a:hover{
    text-decoration:underline;
}

</style>

<div class="footer">

<h3>
🎓 CGC Landran AI Assistant
</h3>

<p>
Powered by <b>RAG • LangChain • ChromaDB • Groq</b>
</p>

<hr>

<h4>
👨‍💻 Developed By
</h4>

<p>
<b>Akash Yadav</b>
</p>

<p>
🎓 B.Tech Computer Science & Engineering
</p>

<p>
📧
<a href="mailto:akash28062005@gmail.com">
akash28062005@gmail.com
</a>
</p>

<p style="font-size:13px;margin-top:15px;">
© 2026 Akash Yadav | All Rights Reserved
</p>

</div>

""", unsafe_allow_html=True)