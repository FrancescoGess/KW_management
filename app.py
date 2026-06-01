import streamlit as st

from views.show_home import show_home
from views.show_agentai import show_agentai
from views.show_knowledgebase import show_knowledge_base


# CONFIG
st.set_page_config(
    page_title="LUO DIGITAL - Internal Tools",
    page_icon="🤖",
    layout="wide"
)

# SIDEBAR
st.sidebar.title("LUO DIGITAL")

page = st.sidebar.radio(
    "Vai a:",
    [
        "Home",
        "AI Assistant",
        "Knowledge Base"
    ]
)


if page == "Home":
    show_home()
elif page == "AI Assistant":
    show_agentai()
elif page == "Knowledge Base":
    show_knowledge_base()



