import streamlit as st
import requests

# Page configuration
st.set_page_config(
    page_title="VectorForge - CampusHelp AI",
    page_icon="🎓",
    layout="wide"
)

# Title
st.title("🎓 CampusHelp AI")
st.write("Your AI assistant for the NITK campus handbook.")

# Search mode
search_modes = {
    "No RAG (Vanilla LLM)": "none",
    "Keyword Search": "keyword",
    "Semantic Search": "semantic",
    "Hybrid Search": "hybrid"
}

selected_mode = st.selectbox(
    "Search Mode:",
    list(search_modes.keys())
)

# Question input
query = st.text_input("Ask a question about the campus handbook:")

# Ask button
if st.button("Ask"):

    if not query.strip():
        st.warning("Please enter a question.")

    else:
        with st.spinner("Generating answer..."):

            response = requests.post(
                "http://127.0.0.1:8000/ask",
                json={
                    "query": query,
                    "search_mode": search_modes[selected_mode]
                }
            )

            if response.status_code == 200:

                result = response.json()

                st.subheader("LLM's Answer")
                st.write(result["answer"])

                # Display retrieved sources only when available
                if result["sources"]:
                    with st.expander("View Retrieved Sources"):
                        for source in result["sources"]:
                            st.markdown(f"**{source['chunk_id']}**")
                            st.write(source["text"])
                            st.divider()

            else:
                st.error("Something went wrong with the API.")