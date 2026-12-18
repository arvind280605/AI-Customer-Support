
import streamlit as st

from prompt_chaining import prompt_chaining
from routing import route_customer_query
from parallelization import parallelize_customer_analysis

st.set_page_config(
    page_title="AI Customer Support",
    page_icon="🎧",
    layout="wide",
    initial_sidebar_state="expanded"
)

st.markdown("""
<style>
.stApp {
    background: #f4f7fb;
}
[data-testid="stSidebar"] {
    background: #14213d;
}
[data-testid="stSidebar"] * {
    color: white !important;
}
.main-title {
    font-size: 34px;
    font-weight: 800;
    color: #14213d;
}
.subtitle {
    color: #64748b;
    font-size: 15px;
}
.metric-card {
    background: white;
    padding: 22px;
    border-radius: 14px;
    border: 1px solid #e2e8f0;
}
.result-card {
    background: white;
    padding: 20px;
    border-radius: 12px;
    border-left: 5px solid #2563eb;
    margin-top: 15px;
}
div.stButton > button {
    background: #2563eb;
    color: white;
    border-radius: 9px;
    border: none;
    padding: 10px 22px;
    font-weight: 600;
}
div.stButton > button:hover {
    background: #1d4ed8;
    color: white;
}
</style>
""", unsafe_allow_html=True)


# Sidebar
with st.sidebar:
    st.markdown("# 🎧 Support AI")
    st.caption("CUSTOMER SERVICE AUTOMATION")
    st.divider()

    page = st.radio(
        "WORKFLOW NAVIGATION",
        [
            "Dashboard",
            "Prompt Chaining",
            "Routing",
            "Parallelization"
        ]
    )

    st.divider()
    st.caption("SYSTEM STATUS")
    st.success("Application Active")
    st.caption("Version 1.0.0")


# Header
st.markdown(
    '<div class="main-title">AI Customer Support System</div>',
    unsafe_allow_html=True
)
st.markdown(
    '<div class="subtitle">Intelligent customer query processing using agentic workflow patterns.</div>',
    unsafe_allow_html=True
)

st.write("")


# Dashboard
if page == "Dashboard":

    st.subheader("Overview")

    col1, col2, col3 = st.columns(3)

    with col1:
        st.markdown(
            '<div class="metric-card"><h2>01</h2><b>Prompt Chaining</b><p>Sequential processing</p></div>',
            unsafe_allow_html=True
        )

    with col2:
        st.markdown(
            '<div class="metric-card"><h2>02</h2><b>Routing</b><p>Intelligent query routing</p></div>',
            unsafe_allow_html=True
        )

    with col3:
        st.markdown(
            '<div class="metric-card"><h2>03</h2><b>Parallelization</b><p>Concurrent analysis</p></div>',
            unsafe_allow_html=True
        )

    st.write("")
    st.subheader("Welcome to Support AI")

    st.info(
        "This application demonstrates three agentic workflow patterns "
        "for processing customer complaints and support requests."
    )

    st.markdown("### How it works")

    st.write("""
    - **Prompt Chaining:** Identifies customer issues and suggests solutions.
    - **Routing:** Directs queries to the appropriate support department.
    - **Parallelization:** Analyzes urgency, sentiment and complaint summaries simultaneously.
    """)

    st.write("Use the sidebar to explore and test each workflow.")


# Prompt Chaining
elif page == "Prompt Chaining":

    st.subheader("🔗 Prompt Chaining")
    st.caption("Sequentially process customer complaints and generate solutions.")

    message = st.text_area(
        "Customer Complaint",
        placeholder="Example: My payment was deducted twice...",
        height=140
    )

    if st.button("Process Complaint", use_container_width=True):

        if message.strip():
            result = prompt_chaining(message)

            st.markdown("### Analysis Result")

            col1, col2 = st.columns(2)

            with col1:
                st.markdown("**Identified Issue**")
                st.info(result["identified_issue"])

            with col2:
                st.markdown("**Suggested Solution**")
                st.success(result["suggested_solution"])

        else:
            st.warning("Please enter a customer complaint.")


# Routing
elif page == "Routing":

    st.subheader("🔀 Query Routing")
    st.caption("Automatically directs customer queries to the correct support team.")

    message = st.text_area(
        "Customer Query",
        placeholder="Example: My application is showing an error...",
        height=140
    )

    if st.button("Route Query", use_container_width=True):

        if message.strip():
            result = route_customer_query(message)

            st.markdown("### Routing Result")
            st.markdown(
                f'<div class="result-card"><h4>Assigned Support Team</h4><p>{result}</p></div>',
                unsafe_allow_html=True
            )

        else:
            st.warning("Please enter a customer query.")


# Parallelization
elif page == "Parallelization":

    st.subheader("⚡ Parallelization")
    st.caption("Performs multiple customer complaint analysis tasks concurrently.")

    message = st.text_area(
        "Customer Complaint",
        placeholder="Example: I am angry. Please resolve my issue urgently...",
        height=140
    )

    if st.button("Analyze Complaint", use_container_width=True):

        if message.strip():
            results = parallelize_customer_analysis(message)

            st.markdown("### Analysis Dashboard")

            col1, col2 = st.columns(2)

            with col1:
                st.markdown("**Urgency Detection**")

                if results["urgency"] == "High Priority":
                    st.error(results["urgency"])
                else:
                    st.success(results["urgency"])

            with col2:
                st.markdown("**Sentiment Analysis**")

                if results["sentiment"] == "Negative Sentiment":
                    st.warning(results["sentiment"])
                else:
                    st.success(results["sentiment"])

            st.markdown("**Complaint Summary**")
            st.info(results["summary"])

        else:
            st.warning("Please enter a customer complaint.")
