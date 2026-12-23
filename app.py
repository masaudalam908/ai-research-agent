"""The web page. Run by Streamlit."""

import os

# Turn off CrewAI's usage tracking (must be set before CrewAI is imported)
os.environ["CREWAI_DISABLE_TELEMETRY"] = "true"
os.environ["CREWAI_TRACING_ENABLED"] = "false"

import streamlit as st

from agent import run_research

st.set_page_config(page_title="AI Research Agent", page_icon="🔎")
st.title("🔎 AI Research Agent")
st.write("Enter a topic. The agent will search the web and write a report.")

# The key is stored in Streamlit's Secrets box, never in the code
try:
    api_key = st.secrets["GROQ_API_KEY"]
except (KeyError, FileNotFoundError):
    st.error("GROQ_API_KEY is missing. Add it in your app's Settings > Secrets.")
    st.stop()

with st.form("research_form"):
    topic = st.text_input("Research topic", max_chars=200,
                          placeholder="Example: AI in healthcare")
    submitted = st.form_submit_button("Generate report")

if submitted:
    if not topic.strip():
        st.warning("Please enter a topic first.")
    else:
        with st.spinner("Researching... this can take a minute or two."):
            try:
                report, sources = run_research(topic.strip(), api_key)
                # Save it, so it stays on screen after clicking Download
                st.session_state.result = (report, sources)
            except Exception as error:
                st.session_state.pop("result", None)
                st.error(f"Something went wrong: {error}")

if "result" in st.session_state:
    report, sources = st.session_state.result

    if sources:
        links = "\n".join(f"- [{title}]({link})" for link, title in sources.items())
        report = f"{report}\n\n## Sources found\n{links}"
    else:
        st.warning("The web search returned nothing, so do not trust this report "
                   "without checking it. Try again in a few minutes.")

    st.markdown(report)
    st.download_button("Download report", report, file_name="report.md")
