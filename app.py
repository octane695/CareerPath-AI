
import streamlit as st

from ai_engine import test_ai, analyze_resume, career_chat
from resume_parser import extract_resume_text
from career_data import CAREER_ROLES, calculate_skill_match


st.set_page_config(
    page_title="CareerPath AI",
    page_icon="🚀",
    layout="wide",
    initial_sidebar_state="expanded"
)


# ---------------- CSS DESIGN ----------------

st.markdown("""
<style>

@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');

html, body, [class*="css"] {
    font-family: 'Inter', sans-serif;
}

.stApp {
    background: #0b1020;
    color: #f1f5f9;
}

[data-testid="stSidebar"] {
    background: #11182b;
    border-right: 1px solid #27334d;
}

[data-testid="stSidebar"] * {
    color: #e2e8f0;
}

.block-container {
    padding-top: 2rem;
    padding-bottom: 3rem;
    max-width: 1250px;
}

.hero {
    background: linear-gradient(120deg, #30206b, #5632a8, #263c83);
    padding: 38px;
    border-radius: 22px;
    margin-bottom: 28px;
    border: 1px solid #7255c7;
}

.hero h1 {
    color: white;
    font-size: 38px;
    font-weight: 800;
    margin-bottom: 10px;
}

.hero p {
    color: #ddd6fe;
    font-size: 16px;
}

.section-title {
    font-size: 24px;
    font-weight: 750;
    color: #f8fafc;
    margin-top: 28px;
    margin-bottom: 16px;
}

.card {
    background: #151f35;
    border: 1px solid #293854;
    border-radius: 17px;
    padding: 23px;
    min-height: 145px;
    margin-bottom: 15px;
}

.card h3 {
    font-size: 15px;
    color: #a5b4fc;
    font-weight: 600;
}

.card h2 {
    font-size: 28px;
    color: #ffffff;
    font-weight: 800;
    margin-top: 12px;
}

.card p {
    color: #94a3b8;
    font-size: 13px;
}

.feature-card {
    background: #151f35;
    border: 1px solid #293854;
    border-radius: 17px;
    padding: 22px;
    min-height: 155px;
    margin-bottom: 15px;
}

.feature-card h3 {
    color: #c4b5fd;
    font-size: 17px;
}

.feature-card p {
    color: #aab8ce;
    font-size: 14px;
    line-height: 1.6;
}

.small-label {
    color: #94a3b8;
    font-size: 13px;
    font-weight: 600;
    text-transform: uppercase;
    letter-spacing: 1px;
}

.stButton > button {
    background: linear-gradient(100deg, #7652e8, #a855f7);
    color: white;
    border: none;
    border-radius: 11px;
    padding: 11px 22px;
    font-weight: 700;
    min-height: 45px;
}

.stButton > button:hover {
    background: linear-gradient(100deg, #8b6af5, #c084fc);
    color: white;
    border: none;
}

.stTextInput input, .stTextArea textarea {
    background: #151f35;
    color: white;
    border: 1px solid #35445f;
    border-radius: 10px;
}

[data-testid="stFileUploader"] {
    background: #151f35;
    border: 1px dashed #8062df;
    border-radius: 15px;
    padding: 15px;
}

div[data-testid="stMetric"] {
    background: #151f35;
    border: 1px solid #293854;
    border-radius: 15px;
    padding: 17px;
}

h1, h2, h3 {
    color: #f8fafc;
}

p, label {
    color: #cbd5e1;
}

hr {
    border-color: #293854;
}

</style>
""", unsafe_allow_html=True)


# ---------------- SESSION STATE ----------------

if "resume_text" not in st.session_state:
    st.session_state.resume_text = ""

if "selected_role" not in st.session_state:
    st.session_state.selected_role = "Python Developer"

if "chat_history" not in st.session_state:
    st.session_state.chat_history = []


# ---------------- SIDEBAR ----------------

with st.sidebar:

    st.markdown("## 🚀 CareerPath AI")
    st.caption("YOUR PERSONAL AI CAREER COMPANION")

    st.markdown("---")

    page = st.radio(
        "WORKSPACE",
        [
            "Dashboard",
            "Resume Analyzer",
            "Career Explorer",
            "AI Assistant"
        ],
        label_visibility="visible"
    )

    st.markdown("---")

    st.markdown("### Your Career Journey")

    st.caption("Upload your resume to start.")

    if st.session_state.resume_text:
        st.success("Resume uploaded")
    else:
        st.info("Waiting for resume")

    st.markdown("---")

    st.caption("CareerPath AI • Student Edition")


# ---------------- DASHBOARD ----------------

if page == "Dashboard":

    st.markdown("""
    <div class="hero">
        <div class="small-label">WELCOME TO YOUR CAREER JOURNEY</div>
        <h1>Build your future with AI. ✨</h1>
        <p>
        Discover your strengths, identify skill gaps and
        take the next step towards your dream career.
        </p>
    </div>
    """, unsafe_allow_html=True)

    st.markdown('<div class="section-title">Your Workspace</div>',
                unsafe_allow_html=True)

    c1, c2, c3 = st.columns(3)

    with c1:
        st.markdown("""
        <div class="card">
            <h3>📄 RESUME ANALYSIS</h3>
            <h2>AI Powered</h2>
            <p>Understand your resume and improve it.</p>
        </div>
        """, unsafe_allow_html=True)

    with c2:
        st.markdown("""
        <div class="card">
            <h3>🎯 SKILL GAP</h3>
            <h2>Smart Match</h2>
            <p>Find the skills you need to develop.</p>
        </div>
        """, unsafe_allow_html=True)

    with c3:
        st.markdown("""
        <div class="card">
            <h3>🤖 CAREER ASSISTANT</h3>
            <h2>AI Guidance</h2>
            <p>Get answers to your career questions.</p>
        </div>
        """, unsafe_allow_html=True)

    st.markdown('<div class="section-title">Explore Features</div>',
                unsafe_allow_html=True)

    col1, col2 = st.columns(2)

    with col1:
        st.markdown("""
        <div class="feature-card">
            <h3>📑 Resume Intelligence</h3>
            <p>Upload your PDF resume and receive
            personalized feedback, strengths and suggestions.</p>
        </div>
        """, unsafe_allow_html=True)

        st.markdown("""
        <div class="feature-card">
            <h3>📚 Learning Roadmap</h3>
            <p>Discover skills and learning priorities
            for your chosen career path.</p>
        </div>
        """, unsafe_allow_html=True)

    with col2:
        st.markdown("""
        <div class="feature-card">
            <h3>📊 Skill Gap Analysis</h3>
            <p>Compare resume keywords with the skills
            required for your target career.</p>
        </div>
        """, unsafe_allow_html=True)

        st.markdown("""
        <div class="feature-card">
            <h3>💬 AI Career Chat</h3>
            <p>Ask questions about interviews,
            projects, resumes and career planning.</p>
        </div>
        """, unsafe_allow_html=True)

    st.markdown("---")

    st.markdown("### ⚡ Quick Start")

    if st.button("Start Resume Analysis →"):
        st.session_state.next_page = "Resume Analyzer"
        st.rerun()

    st.markdown("### Test AI Connection")

    if st.button("Test Groq AI"):
        try:
            with st.spinner("Connecting to AI..."):
                answer = test_ai()
            st.success(answer)
        except Exception as e:
            st.error(f"AI connection failed: {e}")


# ---------------- RESUME ANALYZER ----------------

elif page == "Resume Analyzer":

    st.markdown("""
    <div class="hero">
        <div class="small-label">RESUME INTELLIGENCE</div>
        <h1>Know your potential. 📄</h1>
        <p>Turn your resume into an actionable career plan.</p>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("### Upload your resume")

    uploaded_file = st.file_uploader(
        "Choose your PDF resume",
        type=["pdf"]
    )

    selected_role = st.selectbox(
        "Choose your target career",
        list(CAREER_ROLES.keys())
    )

    if st.button("Analyze My Resume ✨"):

        if uploaded_file is None:
            st.warning("Please upload your PDF resume first.")

        else:

            with st.spinner("Reading your resume..."):

                resume_text = extract_resume_text(uploaded_file)

            if resume_text.startswith("Could not read PDF:") or \
               resume_text == "No readable text found in this PDF.":

                st.error(resume_text)

            else:

                st.session_state.resume_text = resume_text
                st.session_state.selected_role = selected_role

                st.success("Resume successfully processed!")

                matched, missing, percentage = calculate_skill_match(
                    resume_text,
                    selected_role
                )

                st.markdown("---")
                st.markdown("### Your Skill Match")

                c1, c2 = st.columns([1, 2])

                with c1:
                    st.metric("Keyword Match", f"{percentage}%")

                with c2:
                    st.progress(percentage / 100)
                    st.caption(
                        "Based on matching keywords, not a measure "
                        "of your actual ability."
                    )

                col1, col2 = st.columns(2)

                with col1:
                    st.markdown("#### ✅ Skills Found")

                    for skill in matched:
                        st.success(skill)

                    if not matched:
                        st.info("No matching keywords found.")

                with col2:
                    st.markdown("#### 📚 Skills to Develop")

                    for skill in missing:
                        st.warning(skill)

                st.markdown("---")
                st.markdown("### ✨ Your AI Resume Report")

                try:

                    with st.spinner(
                        "Your AI career coach is reviewing your resume..."
                    ):

                        report = analyze_resume(
                            resume_text,
                            selected_role
                        )

                    st.markdown(report)

                except Exception as e:
                    st.error(f"Analysis failed: {e}")


# ---------------- CAREER EXPLORER ----------------

elif page == "Career Explorer":

    st.markdown("""
    <div class="hero">
        <div class="small-label">CAREER DISCOVERY</div>
        <h1>Find your direction. 🎯</h1>
        <p>Explore the skills that move you closer to your goals.</p>
    </div>
    """, unsafe_allow_html=True)

    role = st.selectbox(
        "Select your dream career",
        list(CAREER_ROLES.keys())
    )

    st.markdown(f"### Skills required for {role}")

    for skill in CAREER_ROLES[role]:
        st.markdown(
            f"""
            <div class="feature-card">
                <h3>✦ {skill}</h3>
                <p>Important skill to develop for this career path.</p>
            </div>
            """,
            unsafe_allow_html=True
        )

    if st.button("Compare with my resume"):

        if st.session_state.resume_text:

            matched, missing, percentage = calculate_skill_match(
                st.session_state.resume_text,
                role
            )

            st.metric("Keyword Match", f"{percentage}%")

            st.write("Skills found:", ", ".join(matched) or "None")
            st.write("Skills to develop:", ", ".join(missing) or "None")

        else:
            st.warning(
                "Please upload your resume in Resume Analyzer first."
            )


# ---------------- AI ASSISTANT ----------------

elif page == "AI Assistant":

    st.markdown("""
    <div class="hero">
        <div class="small-label">YOUR PERSONAL CAREER COACH</div>
        <h1>Let's talk about your future. 🤖</h1>
        <p>Ask anything about skills, interviews and career growth.</p>
    </div>
    """, unsafe_allow_html=True)

    for message in st.session_state.chat_history:

        with st.chat_message(message["role"]):
            st.markdown(message["content"])

    question = st.chat_input("Ask your career question...")

    if question:

        st.session_state.chat_history.append({
            "role": "user",
            "content": question
        })

        with st.chat_message("user"):
            st.markdown(question)

        with st.chat_message("assistant"):

            try:

                with st.spinner("Your AI coach is thinking..."):

                    answer = career_chat(
                        question,
                        st.session_state.resume_text,
                        st.session_state.selected_role
                    )

                st.markdown(answer)

                st.session_state.chat_history.append({
                    "role": "assistant",
                    "content": answer
                })

            except Exception as e:
                st.error(f"Chatbot error: {e}")

    if st.button("Clear Chat"):
        st.session_state.chat_history = []
        st.rerun()
