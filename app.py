import streamlit as st
import requests

# -------------------------------
# PAGE CONFIG
# -------------------------------
st.set_page_config(page_title="React UI Review Bot", layout="wide")

# -------------------------------
# LIGHT MINT + TEAL THEME
# -------------------------------
st.markdown("""
<style>
.stSuccess {
    background-color: #FFFFFF !important;
    color: #111827 !important;
    border: 1px solid #CBD5E1 !important;
}

/* Streamlit success message override */
div[data-testid="stAlert"] {
    background-color: #FFFFFF !important;
    color: #111827 !important;
    border: 1px solid #CBD5E1 !important;
}
.stApp {
    background-color: #FAF3E0;
    color: #111827;
}

/* Headings */
h1, h2, h3 {
    color: #1E3A8A;
}

/* Buttons */
.stButton>button {
    background-color: #1E3A8A;
    color: white;
    border-radius: 8px;
    padding: 8px 16px;
    border: none;
    font-weight: 500;
}

.stButton>button:hover {
    background-color: #3B82F6;
}

/* Input boxes */
.stTextInput>div>div>input {
    border-radius: 8px;
    border: 1px solid #CBD5E1;
}

/* File uploader */
.stFileUploader {
    background-color: #FFFFFF;
    border-radius: 10px;
    padding: 10px;
    border: 1px solid #E5E7EB;
}

/* Expander */
.streamlit-expanderHeader {
    background-color: #FFFFFF;
}
</style>
""", unsafe_allow_html=True)

# -------------------------------
# TITLE
# -------------------------------
st.title("React UI Review Bot")

# -------------------------------
# SESSION STATE
# -------------------------------
if "history" not in st.session_state:
    st.session_state.history = []

# -------------------------------
# ACCESS CONTROL
# -------------------------------
password = st.text_input("Enter Admin Password", type="password")

if password != "admin123":
    st.warning("Enter correct password to continue")
    st.stop()

# -------------------------------
# SPLIT LAYOUT
# -------------------------------
left, right = st.columns([2, 3])

# ===============================
# LEFT PANEL (INPUT)
# ===============================
with left:

    st.subheader("Input Panel")

    # Upload file
    file = st.file_uploader("Upload React File (.js / .jsx)")

    if file is not None:
        try:
            with st.spinner("Uploading..."):
                res = requests.post(
                    "http://127.0.0.1:8000/upload/",
                    files={"file": file}
                )
            st.success("File uploaded successfully")
        except:
            st.error("Backend not running")

    # Ask question
    query = st.text_input("Ask about your code")

    # Review button
    if st.button("Review"):

        if query.strip() == "":
            st.warning("Enter a question")

        else:
            with st.spinner("Generating AI Review..."):

                res = requests.post(
                    "http://127.0.0.1:8000/ask/",
                    params={"query": query}
                )

            if res.status_code == 200:

                answer = res.json().get("response", "")

                st.session_state.history.append({
                    "question": query,
                    "answer": answer
                })

                st.success("Generated successfully 🎉")

    # Buttons below input
    st.markdown("---")

    if st.button("Refresh / Clear Review"):
        st.success("System refreshed")

    if st.button("Clear Chat History"):
        st.session_state.history = []
        st.success("Chat history cleared")

    # Chat history (LEFT bottom)
    st.markdown("### 📜 Chat History")

    if len(st.session_state.history) == 0:
        st.info("No history yet")

    else:
        for chat in reversed(st.session_state.history):
            with st.expander(chat["question"]):
                st.write(chat["answer"])

# ===============================
# RIGHT PANEL (OUTPUT)
# ===============================
with right:

    st.subheader("Output")

    if len(st.session_state.history) == 0:
        st.info("No output yet")

    else:
        latest = st.session_state.history[-1]
        st.markdown("### 🤖 Response")
        st.markdown(
            f"""
            <div style="
                background-color: #FFFFFF;
                padding: 15px;
                border-radius: 10px;
                border: 1px solid #CBD5E1;
                color: #111827;
            ">
                {answer}
            </div>
            """,
            unsafe_allow_html=True
        )