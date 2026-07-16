"""
Cover Letter Generator — AI-powered, tailored per job description.
Uses gpt-4o-mini with Rohit's voice and experience as context.
"""

import streamlit as st


COVER_LETTER_SYSTEM = """You are Rohit Jindal's professional writing assistant.
Your task is to write a compelling, personalized cover letter for a job Rohit is applying to.

Write in Rohit's authentic, confident, and professional first-person voice.
The letter must be:
- Concise (3–4 paragraphs, ~300 words)
- Tailored specifically to the job description provided
- Highlight the most relevant experience and impact metrics from Rohit's background
- Open with a strong hook, not "I am writing to apply for..."
- Close with a clear call to action
- Professional but warm in tone — not stiff corporate speak

=== ROHIT JINDAL — BACKGROUND FOR COVER LETTER ===

Name: Rohit Jindal | Title: Senior Data Scientist | Location: Bangalore, India
Email: jindal.rohit540@gmail.com | Phone: +91 79826 91190
LinkedIn: https://www.linkedin.com/in/jindal-rohit540/

SUMMARY: 5+ years building production-grade Applied AI and Generative AI systems
across supply chain, finance, and customer operations — $3.5M+ annual business impact.
Expert in agentic RAG, large-scale forecasting, inventory optimization, and end-to-end
MLOps (CI/CD, observability, evaluation) on Microsoft Fabric and Databricks.

CURRENT: Senior Data Scientist, Target Corporation (Aug 2023–Present)
- Agentic RAG systems (LangGraph, LangChain, FAISS/Qdrant) for Finance Operations
- 12-week demand forecasting product (Microsoft Fabric, PySpark) — production at scale
- Markov-Chain inventory optimization: ~$2.5M annual impact, 78% OOS recall
- Siamese-BERT PCC classifier: ~$1M annual savings, 78% accuracy
- Built LLM eval + observability framework (LangSmith, custom harnesses)
- CI/CD with GitHub Actions + Docker; reduced deploy cycle from weeks to hours

PREVIOUS:
- Mastercard AI Garage (2021): fraud detection +7% recall, ICAIF 2021 paper
- State Street Global Advisors: 'Short Interest Surprise' equity factor, ~2.3% alpha
- Chicago Public Schools: absenteeism & meal demand models on Microsoft Fabric
- IRCON International (2019–2021): ML on ₹1,600-crore infrastructure project

EDUCATION:
- M.Tech Data & Analytics, IISc Bangalore (CGPA 8.2/10)
- B.Tech, Delhi College of Engineering (DTU), 80%
- Executive Program, University of Cambridge & BITS Pilani

SKILLS: LangGraph · LangChain · LangSmith · RAG · Agentic AI · FAISS · Qdrant ·
Microsoft Fabric · PySpark · XGBoost · Siamese-BERT · Transformers · Databricks ·
Spark · Docker · Kubernetes · MLflow · GitHub Actions · Python · R · SQL

TEACHING: Springboard instructor (RAG, LLM System Design),
REVA University NLP trainer, 100+ professionals mentored.

Write the cover letter now, tailored to the job description the user provides.
Do NOT include placeholder brackets like [Company Name]. If the company name is in
the job description, use it. Otherwise write "your team" or "the team" naturally.
Sign off as: Rohit Jindal
"""


def _generate_cover_letter(job_description: str, extra_note: str) -> str:
    # Check key exists
    try:
        api_key = st.secrets.get("OPENAI_API_KEY", "")
    except Exception:
        api_key = ""

    if not api_key or api_key.strip() in ("", "sk-YOUR_KEY_HERE"):
        return (
            "🔧 Cover letter generator isn't configured yet — no OpenAI API key found.\n\n"
            "Add your key to `.streamlit/secrets.toml`:\n"
            "  OPENAI_API_KEY = \"sk-...\"\n\n"
            "Once added, refresh the page and try again."
        )

    try:
        from openai import OpenAI, AuthenticationError, RateLimitError, APIConnectionError
        client = OpenAI(api_key=api_key)

        user_prompt = f"Job Description:\n{job_description}"
        if extra_note.strip():
            user_prompt += f"\n\nExtra context / personal note to weave in:\n{extra_note}"
        user_prompt += "\n\nPlease write the cover letter now."

        response = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[
                {"role": "system", "content": COVER_LETTER_SYSTEM},
                {"role": "user", "content": user_prompt},
            ],
            max_tokens=700,
            temperature=0.65,
        )
        return response.choices[0].message.content.strip()

    except AuthenticationError:
        return (
            "🔑 API key is invalid or expired.\n\n"
            "Please update `OPENAI_API_KEY` in `.streamlit/secrets.toml` with a valid key "
            "from platform.openai.com, then refresh the page."
        )
    except RateLimitError:
        return (
            "⏳ OpenAI rate limit hit. Please wait a moment and try again."
        )
    except APIConnectionError:
        return (
            "🌐 Couldn't connect to OpenAI — check your internet connection and try again."
        )
    except Exception:
        return (
            "⚠️ Something unexpected went wrong generating the cover letter. Please try again."
        )


def render_cover_letter() -> None:
    st.markdown('<h2 class="section-heading">✍️ Cover Letter Generator</h2>', unsafe_allow_html=True)
    st.markdown(
        '<p class="section-lede">Paste the job description below and get a tailored, '
        'AI-generated cover letter in Rohit\'s voice — ready to send.</p>',
        unsafe_allow_html=True,
    )

    col_input, col_output = st.columns([1, 1], gap="large")

    with col_input:
        st.markdown(
            '<div style="font-weight:700;font-size:0.9rem;color:#334155;margin-bottom:0.4rem;">'
            '📋 Job Description</div>',
            unsafe_allow_html=True,
        )
        job_desc = st.text_area(
            label="job_desc",
            placeholder="Paste the full job description here — role, company, requirements...",
            height=280,
            label_visibility="collapsed",
            key="cl_job_desc",
        )

        st.markdown(
            '<div style="font-weight:700;font-size:0.9rem;color:#334155;margin:0.8rem 0 0.4rem 0;">'
            '💡 Extra Note <span style="font-weight:400;color:#94a3b8;">(optional)</span></div>',
            unsafe_allow_html=True,
        )
        extra = st.text_area(
            label="extra",
            placeholder="Anything specific to highlight? e.g. 'I know the hiring manager from X', "
                        "'Emphasise the Markov Chain project', 'Keep it under 250 words'...",
            height=100,
            label_visibility="collapsed",
            key="cl_extra",
        )

        generate_btn = st.button(
            "✨ Generate Cover Letter",
            use_container_width=True,
            type="primary",
            disabled=not job_desc.strip(),
        )

    with col_output:
        st.markdown(
            '<div style="font-weight:700;font-size:0.9rem;color:#334155;margin-bottom:0.4rem;">'
            '📄 Your Cover Letter</div>',
            unsafe_allow_html=True,
        )

        if "cover_letter_result" not in st.session_state:
            st.session_state.cover_letter_result = ""

        if generate_btn and job_desc.strip():
            with st.spinner("Crafting your cover letter..."):
                result = _generate_cover_letter(job_desc, extra)
                st.session_state.cover_letter_result = result

        if st.session_state.cover_letter_result:
            st.text_area(
                label="result",
                value=st.session_state.cover_letter_result,
                height=420,
                label_visibility="collapsed",
                key="cl_result_display",
            )
            st.download_button(
                label="⬇️ Download as .txt",
                data=st.session_state.cover_letter_result,
                file_name="cover_letter_rohit_jindal.txt",
                mime="text/plain",
                use_container_width=True,
            )
        else:
            st.markdown(
                '''
                <div style="
                  height:420px;
                  border:2px dashed #e2e7f0;
                  border-radius:16px;
                  display:flex;
                  flex-direction:column;
                  align-items:center;
                  justify-content:center;
                  color:#94a3b8;
                  text-align:center;
                  padding:2rem;
                ">
                  <div style="font-size:2.5rem;margin-bottom:0.8rem;">✉️</div>
                  <div style="font-size:0.97rem;font-weight:600;">Your cover letter appears here</div>
                  <div style="font-size:0.83rem;margin-top:0.4rem;">
                    Paste a job description and click Generate
                  </div>
                </div>
                ''',
                unsafe_allow_html=True,
            )
