# AI Research Agent

A single CrewAI agent that searches the web (DuckDuckGo through the `ddgs` library)
and writes a report, using `openai/gpt-oss-120b` on Groq.

## Deploy
1. Get an API key at https://console.groq.com/keys
2. On https://share.streamlit.io create an app from this repository, main file `app.py`
3. In Advanced settings choose Python 3.12 and add to Secrets:
   `GROQ_API_KEY = "your-key"`
