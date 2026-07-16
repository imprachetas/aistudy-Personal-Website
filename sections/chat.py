"""
AI Chat Assistant — inline panel, renders directly in the page (no sidebar).
Uses gpt-4o-mini, context-bound to Rohit's profile data only.
"""

import os
import streamlit as st

ROHIT_CONTEXT = """You are Rohit Jindal's professional AI assistant on his personal website.
Answer questions from interviewers, recruiters, and collaborators about Rohit.
Be professional, warm, and concise. Keep answers under 150 words unless detail is needed.

STRICT RULE: Only answer questions about Rohit Jindal's professional background,
experience, skills, education, teaching, or projects.
If asked anything outside this scope, politely decline and share his contact details.
If you don't know a specific detail, say so and share his contact.

Contact fallback: "Reach Rohit directly at jindal.rohit540@gmail.com or +91 79826 91190."

=== ROHIT JINDAL — FULL PROFILE ===

NAME: Rohit Jindal | TITLE: Senior Data Scientist | LOCATION: Bangalore, India
EMAIL: jindal.rohit540@gmail.com | PHONE: +91 79826 91190
LINKEDIN: https://www.linkedin.com/in/jindal-rohit540/
GITHUB: https://github.com/jindal-rohit540

SUMMARY: 5+ years building production-grade Applied AI and GenAI systems across supply chain,
finance, and customer operations — $3.5M+ annual business impact. Expert in agentic RAG,
large-scale forecasting, inventory optimization, and end-to-end MLOps (CI/CD, observability,
evaluation) on Microsoft Fabric, Databricks, and modern cloud stacks.

KEY STATS: 5+ years experience | $3.5M+ annual impact | 100+ professionals mentored | 700+ hours taught

CURRENT ROLE: Senior Data Scientist, Target Corporation (Aug 2023 – Present)
- Agentic RAG systems (LangGraph, LangChain, FAISS/Qdrant) for Finance Operations
- 12-week demand forecasting product on Microsoft Fabric + PySpark
- Markov-Chain inventory optimization: ~$2.5M annual impact, ~78% OOS recall
- Siamese-BERT PCC Code Classification: ~$1M annual savings, ~78% accuracy
- LLM eval + observability (LangSmith); CI/CD with GitHub Actions + Docker

PREVIOUS ROLES:
- Mastercard AI Garage (2021): fraud detection +7% recall, ICAIF 2021 paper (ACM)
- State Street Global Advisors: 'Short Interest Surprise' equity factor, ~2.3% alpha, $1M+ projected returns
- Chicago Public Schools (Contract): absenteeism & meal demand models, Microsoft Fabric migration
- IRCON International (2019–2021): ML models on ₹1,600-crore railway infrastructure project

EDUCATION:
- M.Tech Data & Analytics, IISc Bangalore (2021–2023), CGPA 8.2/10 — India's premier research institute
- B.Tech, Delhi College of Engineering / DTU (2015–2019), 80%
- Executive Program, University of Cambridge & BITS Pilani (2023–2024) — IP & Sustainability in Data Science
- DPS Paschim Vihar: Class XII 95% (School Topper), Class X 9.6 CGPA, JEE Mains 99.99 percentile, GATE AIR 79

TEACHING & MENTORING:
- Springboard: Instructor — AI/ML & GenAI (Ongoing); RAG masterclasses, LLM System Design, live coding
- NexaML: Founder & Lead Instructor — AI/LLM System Design Interview resource (600+ questions, 16 topics)
- REVA University: NLP Trainer & Guest Lecturer (~5 months) — Classical NLP to Transformers to RAG
- 100+ professionals mentored | 700+ teaching hours | Guest lectures at SST and enterprise AI workshops

SKILLS: LangGraph · LangChain · LangSmith · RAG · Agentic AI · FAISS · Qdrant ·
Microsoft Fabric · PySpark · XGBoost · Siamese-BERT · Transformers · Markov Models ·
Databricks · Spark · Docker · Kubernetes · MLflow · GitHub Actions · Python · R · SQL

OPEN TO: Senior IC / Staff Data Scientist roles, GenAI consulting, speaking engagements.
"""

_INITIAL_MSG = {
    "role": "assistant",
    "content": (
        "Hi! I'm Rohit's AI assistant. Ask me anything about his experience, "
        "projects, skills, or education — I'm happy to help! 👋"
    ),
}


def _get_api_key() -> str:
    """Resolve the OpenAI key from Streamlit secrets or environment variables."""
    try:
        key = st.secrets.get("OPENAI_API_KEY", "")
    except Exception:
        key = ""
    if not key:
        key = os.environ.get("OPENAI_API_KEY", "")
    return (key or "").strip()


def _get_ai_response(messages: list) -> str:
    api_key = _get_api_key()

    if not api_key or api_key in ("sk-YOUR_KEY_HERE", "PASTE_YOUR_NEW_KEY_HERE"):
        return (
            "The AI assistant isn't live yet — the API key isn't configured.\n\n"
            "In the meantime, reach Rohit directly:\n"
            "📧 **jindal.rohit540@gmail.com** · 📱 **+91 79826 91190**"
        )

    try:
        from openai import OpenAI, AuthenticationError, RateLimitError, APIConnectionError
        client = OpenAI(api_key=api_key)
        response = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[{"role": "system", "content": ROHIT_CONTEXT}] + messages,
            max_tokens=300,
            temperature=0.5,
        )
        return response.choices[0].message.content.strip()

    except AuthenticationError:
        return (
            "🔑 API key is invalid.\n\n"
            "Reach Rohit directly: 📧 **jindal.rohit540@gmail.com** · 📱 **+91 79826 91190**"
        )
    except RateLimitError:
        return "⏳ Rate limited — please try again in a moment."
    except APIConnectionError:
        return "🌐 Connection error — check internet and try again."
    except Exception:
        return (
            "⚠️ Something went wrong. Reach Rohit directly:\n"
            "📧 **jindal.rohit540@gmail.com** · 📱 **+91 79826 91190**"
        )


def render_chat_inline() -> None:
    """
    Renders an inline chat panel directly on the page.
    Call this anywhere in app.py — it expands in place, no sidebar, no rerun loops.
    """
    if "chat_messages" not in st.session_state:
        st.session_state.chat_messages = [_INITIAL_MSG]

    st.markdown(
        """
        <div style="
          background: linear-gradient(135deg, #f5f0ff 0%, #eaf1ff 100%);
          border: 1.5px solid rgba(91,94,244,0.25);
          border-radius: 20px;
          padding: 1.4rem 1.6rem 1rem 1.6rem;
          margin-top: 0.5rem;
        ">
          <div style="font-size:1.25rem;font-weight:800;color:#0d1221;margin-bottom:0.25rem;">
            💬 AI Chat with Rohit
          </div>
          <div style="font-size:0.82rem;color:#64748b;margin-bottom:0.8rem;">
            Ask about experience, projects, skills, or education.
            Context-bound — won't answer outside Rohit's profile.
          </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    # Chat message display area
    chat_container = st.container(height=340, border=False)
    with chat_container:
        for msg in st.session_state.chat_messages:
            with st.chat_message(msg["role"]):
                st.markdown(msg["content"])

    # Input row
    col_input, col_clear = st.columns([5, 1], gap="small")
    with col_input:
        user_input = st.chat_input("Ask about Rohit...", key="chat_input_main")
    with col_clear:
        if st.button("🗑", help="Clear chat", use_container_width=True, key="chat_clear_btn"):
            st.session_state.chat_messages = [_INITIAL_MSG]
            st.rerun()

    if user_input:
        st.session_state.chat_messages.append({"role": "user", "content": user_input})

        api_msgs = [
            {"role": m["role"], "content": m["content"]}
            for m in st.session_state.chat_messages
            if m["role"] in ("user", "assistant")
        ][-10:]

        with st.spinner("Thinking..."):
            reply = _get_ai_response(api_msgs)

        st.session_state.chat_messages.append({"role": "assistant", "content": reply})
        st.rerun()
