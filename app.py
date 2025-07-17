import streamlit as st
import asyncio

from graph import Graph

import asyncio
import sys

if sys.platform.startswith("win") and sys.version_info >= (3, 8):
    asyncio.set_event_loop_policy(asyncio.WindowsProactorEventLoopPolicy())  # Replace with the actual module that defines Graph()

st.set_page_config(page_title="Media Review Assistant", layout="centered")

st.title("🎬 Media Review Assistant")
st.markdown("Analyze reviews for your favorite **movie**, **TV show**, or **video game**.\n")

# Session state for the Graph instance
if "graph" not in st.session_state:
    st.session_state.graph = Graph()

# User input
query = st.text_input("Enter a Movie, TV Show, or Video Game", placeholder="e.g., The Witcher 3")

# Trigger button
if st.button("Analyze"):
    if query.strip():
        with st.spinner("Analyzing reviews..."):
            # Run the graph asynchronously
            result = asyncio.run(st.session_state.graph.run(query))
            st.subheader("📝 Review Analysis")

            final_result = f"""{result.summary}\n\n{result.analysis}"""
            st.markdown(final_result)
            
    else:
        st.warning("Please enter a valid query.")
