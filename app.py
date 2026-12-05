
import streamlit as st
from feature_extractor import get_staged_features
from predictor import predict_risk

# ============== PAGE CONFIG ==============

st.set_page_config(
    page_title="Pipeline Guard AI",
    page_icon="🛡️",
    layout="wide"
)

# ============== CUSTOM DESIGN ==============

st.markdown("""
<style>

/* Main background */
.stApp {
    background: linear-gradient(135deg, #091525, #14263D);
    color: #F1F5F9;
}

/* Main content */
.main .block-container {
    padding-top: 2rem;
    padding-bottom: 3rem;
}

/* Sidebar */
[data-testid="stSidebar"] {
    background: #12243A !important;
    border-right: 1px solid #35516D;
}

[data-testid="stSidebar"] * {
    color: #E6F0FA !important;
}

/* Headings */
h1, h2, h3, p, label {
    color: #F1F5F9 !important;
}

/* Metric cards */
[data-testid="stMetric"] {
    background: #1B304A;
    padding: 22px;
    border-radius: 15px;
    border: 1px solid #45617D;
    box-shadow: 0 5px 18px rgba(0,0,0,0.25);
}

[data-testid="stMetricLabel"] {
    color: #B9C9DC !important;
}

[data-testid="stMetricValue"] {
    color: #55D6BE !important;
}

/* Buttons */
.stButton > button {
    background: linear-gradient(90deg, #0F9F8A, #20C7A7);
    color: white !important;
    border: 1px solid #55D6BE;
    border-radius: 10px;
    padding: 12px;
    font-weight: bold;
    width: 100%;
}

.stButton > button:hover {
    background: #087F70;
    border: 1px solid #55D6BE;
}

/* Progress bar */
.stProgress > div > div > div > div {
    background: #35C6AA !important;
}

.stProgress > div > div {
    background: #344A63 !important;
}

/* Dividers */
hr {
    border-color: #45617D !important;
}

/* Remove default alert styling */
[data-testid="stAlert"] {
    background: #1B3048 !important;
    border: 1px solid #35C6AA !important;
}

[data-testid="stAlert"] p {
    color: #F1F5F9 !important;
}

/* Captions */
[data-testid="stCaptionContainer"] p {
    color: #A9BAD0 !important;
}

</style>
""", unsafe_allow_html=True)


# ============== CUSTOM MESSAGE BOX ==============

def message_box(message, kind="success"):

    styles = {
        "success": ("#123C37", "#42D6B1", "✓"),
        "warning": ("#493A20", "#F5C56A", "⚠"),
        "error": ("#492531", "#FF7189", "✕"),
        "info": ("#193650", "#65B9F0", "ℹ")
    }

    bg, border, symbol = styles[kind]

    st.markdown(f"""
    <div style="
        background:{bg};
        border:1px solid {border};
        border-left:5px solid {border};
        border-radius:10px;
        padding:15px 18px;
        margin:12px 0;
        color:#F1F5F9;
        font-size:15px;
    ">
        <span style="color:{border};font-weight:bold;">
            {symbol}
        </span>
        &nbsp; {message}
    </div>
    """, unsafe_allow_html=True)


# ============== HEADER ==============

st.markdown("""
<div style="
    background:linear-gradient(110deg,#142B43,#174653);
    padding:25px;
    border-radius:18px;
    border:1px solid #3B7180;
    margin-bottom:22px;
">
    <h1 style="color:#55D6BE !important;margin:0;">
        🛡️ PIPELINE GUARD AI
    </h1>
    <p style="color:#D3E5F0 !important;font-size:17px;">
        Intelligent Pre-Commit CI/CD Failure Risk Analyzer
    </p>
    <p style="color:#9BB7C9 !important;font-size:13px;">
        Git Analysis • Machine Learning • Explainable Feedback
    </p>
</div>
""", unsafe_allow_html=True)


# ============== SIDEBAR ==============

with st.sidebar:

    st.markdown("## 🛡️ Pipeline Guard AI")
    st.caption("Developer Protection System")

    st.divider()

    st.markdown("### How It Works")

    st.markdown("""
    1. Stage code changes
    2. Analyse Git changes
    3. Extract code metrics
    4. Predict failure risk
    5. Review explanation
    """)

    st.divider()

    st.markdown("### System Components")

    message_box("Git Integration")
    message_box("Feature Extraction")
    message_box("ML Prediction")
    message_box("Risk Explanation")

    st.divider()

    st.caption("Prototype Version 1.0")


# ============== REPOSITORY ANALYSIS ==============

st.subheader("🔍 Repository Analysis")

st.write(
    "Analyse your actual Git staged changes "
    "to estimate potential CI/CD pipeline failure risk."
)

if st.button("🚀 ANALYSE STAGED CHANGES"):

    try:

        features = get_staged_features()

        if features["changed_files"] == 0:

            st.session_state.pop("features", None)
            st.session_state.pop("prediction", None)

            message_box(
                "No staged changes found. Run git add before analysing.",
                "warning"
            )

        else:

            prediction = predict_risk(features)

            st.session_state.features = features
            st.session_state.prediction = prediction

            message_box(
                "Repository analysis completed successfully!",
                "success"
            )

    except Exception as e:

        message_box(f"Analysis failed: {e}", "error")


# ============== DISPLAY RESULTS ==============

if "features" in st.session_state:

    f = st.session_state.features

    st.divider()

    st.subheader("📊 Code Change Metrics")

    c1, c2, c3 = st.columns(3)

    c1.metric("Files Changed", f["changed_files"])
    c2.metric("Lines Added", f["lines_added"])
    c3.metric("Lines Deleted", f["lines_deleted"])

    c4, c5 = st.columns(2)

    c4.metric("Dependency Changes", f["dependency_changes"])
    c5.metric("Python Files Modified", f["python_changes"])

    # ============== RISK ASSESSMENT ==============

    if "prediction" in st.session_state:

        risk, probability, reasons = st.session_state.prediction

        colors = {
            "LOW": "#35D39A",
            "MEDIUM": "#F5C56A",
            "HIGH": "#FF647C"
        }

        icons = {
            "LOW": "🟢",
            "MEDIUM": "🟡",
            "HIGH": "🔴"
        }

        color = colors[risk]

        st.divider()

        st.subheader("🧠 AI Risk Assessment")

        st.markdown(f"""
        <div style="
            background:#1B304A;
            border:1px solid {color};
            border-radius:16px;
            padding:25px;
            margin:15px 0;
        ">
            <p style="color:#B9C9DC !important;font-size:13px;">
                PREDICTED PIPELINE FAILURE RISK
            </p>
            <h1 style="color:{color} !important;font-size:38px;">
                {icons[risk]} {risk} RISK
            </h1>
            <h3 style="color:#FFFFFF !important;">
                {probability:.2f}%
            </h3>
            <p style="color:#A9BAD0 !important;font-size:12px;">
                Model output probability — demonstration model
            </p>
        </div>
        """, unsafe_allow_html=True)

        st.progress(
            min(max(probability / 100, 0.0), 1.0)
        )

        # ============== EXPLANATION ==============

        st.subheader("💡 Explainable Risk Indicators")

        for reason in reasons:

            st.markdown(f"""
            <div style="
                background:#1B304A;
                border-left:4px solid #35C6AA;
                padding:14px;
                border-radius:9px;
                margin-bottom:10px;
                color:#F1F5F9;
            ">
                ✓ &nbsp; {reason}
            </div>
            """, unsafe_allow_html=True)

        # ============== RECOMMENDATION ==============

        st.subheader("📌 Developer Recommendation")

        if risk == "HIGH":

            message_box(
                "Review modified code and dependency changes carefully before committing.",
                "error"
            )

        elif risk == "MEDIUM":

            message_box(
                "Review identified changes and consider running relevant tests.",
                "warning"
            )

        else:

            message_box(
                "No major risk indicators were detected by the demonstration model.",
                "success"
            )

        st.markdown("""
        <div style="
            background:#192B40;
            border:1px solid #45617D;
            border-radius:10px;
            padding:15px;
            margin-top:15px;
        ">
            <p style="color:#F5C56A !important;font-weight:bold;">
                ⚠ MODEL LIMITATION
            </p>
            <p style="color:#D1DCE9 !important;font-size:13px;">
                This prototype uses synthetic demonstration training data.
                Its probability is not validated against real historical
                CI/CD outcomes. A low-risk prediction does not guarantee
                pipeline success.
            </p>
        </div>
        """, unsafe_allow_html=True)


# ============== EMPTY STATE ==============

else:

    st.markdown("""
    <div style="
        background:#1B304A;
        padding:35px;
        border-radius:15px;
        border:1px dashed #52738D;
        text-align:center;
        margin-top:25px;
    ">
        <h2 style="color:#55D6BE !important;">
            Ready to Analyse Your Code?
        </h2>
        <p style="color:#D1DCE9 !important;">
            Stage your Git changes and click the Analyse button
            to inspect code modifications and estimate risk.
        </p>
        <p style="color:#9BB7C9 !important;">
            Your repository changes are analysed locally.
        </p>
    </div>
    """, unsafe_allow_html=True)


# ============== FOOTER ==============

st.divider()

st.markdown("""
<div style="text-align:center;padding:15px;">
    <h3 style="color:#55D6BE !important;">
        PIPELINE GUARD AI
    </h3>
    <p style="color:#A9BAD0 !important;font-size:13px;">
        Intelligent Code Analysis |
        Machine Learning |
        Pre-Commit Risk Prediction
    </p>
</div>
""", unsafe_allow_html=True)
# Testing Pipeline Guard AI dashboard

