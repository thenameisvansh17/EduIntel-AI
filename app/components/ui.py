import streamlit as st


# ==========================================================
# Hero Banner
# ==========================================================

def hero():

    st.markdown(
        """
        <div class="hero-card">

            <h1>🎓 EduIntel AI</h1>

            <h3>
                AI-Powered Education Intelligence Platform
            </h3>

            <p>
                Student Analytics • Machine Learning • Academic Intelligence • Smart Predictions
            </p>

        </div>
        """,
        unsafe_allow_html=True,
    )


# ==========================================================
# KPI Card
# ==========================================================

def metric_card(title, value, icon):

    st.markdown(
        f"""
        <div class="metric-card">

            <div class="metric-icon">
                {icon}
            </div>

            <div class="metric-value">
                {value}
            </div>

            <div class="metric-title">
                {title}
            </div>

        </div>
        """,
        unsafe_allow_html=True,
    )


# ==========================================================
# Section Title
# ==========================================================

def section(title):

    st.markdown(
        f"""
        <div class="section-title">

        {title}

        </div>
        """,
        unsafe_allow_html=True,
    )


# ==========================================================
# Footer
# ==========================================================

def footer():

    st.markdown(
        """
        <br><br>

        <hr>

        <center>

        EduIntel AI • Built with Python • Streamlit • Machine Learning • Plotly

        </center>
        """,
        unsafe_allow_html=True,
    )