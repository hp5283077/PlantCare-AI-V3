
import streamlit as st


def apply_custom_styles():

    st.markdown("""
    <style>

    /* Main application */
    .stApp {
        background-color: #F4F8F5;
        color: #183B26;
        font-family: 'Segoe UI', sans-serif;
    }

    /* Main content */
    .block-container {
        padding-top: 2rem;
        padding-bottom: 2rem;
        max-width: 1400px;
    }

    /* Sidebar */
    [data-testid="stSidebar"] {
        background-color: #E2EFE5;
        border-right: 1px solid #D0E2D4;
    }

    [data-testid="stSidebar"] h1 {
        color: #174D35;
        font-size: 26px;
        font-weight: 700;
    }

    /* Navigation */
    [data-testid="stSidebar"] [role="radiogroup"] {
        gap: 10px;
    }

    [data-testid="stSidebar"] [role="radiogroup"] label {
        padding: 10px;
        border-radius: 10px;
        transition: background-color 0.2s;
    }

    [data-testid="stSidebar"] [role="radiogroup"] label:hover {
        background-color: #CFE5D5;
    }

    /* Headings */
    h1, h2, h3 {
        color: #174D35 !important;
        font-weight: 700 !important;
    }

    /* Metric cards */
    [data-testid="stMetric"] {
        background-color: #FFFFFF;
        border: 1px solid #DCE8DF;
        border-radius: 16px;
        padding: 22px;
        box-shadow: 0 4px 14px rgba(23, 77, 53, 0.06);
    }

    [data-testid="stMetricValue"] {
        color: #174D35;
        font-weight: 700;
    }

    /* Buttons */
    .stButton > button,
    .stDownloadButton > button {
        background-color: #237A46;
        color: white;
        border: none;
        border-radius: 10px;
        padding: 12px 20px;
        width: 100%;
        font-weight: 600;
        transition: background-color 0.2s;
    }

    .stButton > button:hover,
    .stDownloadButton > button:hover {
        background-color: #174D35;
        color: white;
    }

    .stButton > button:disabled,
    .stDownloadButton > button:disabled {
        background-color: #DCE8DF;
        color: #718578;
        cursor: not-allowed;
    }

    /* File uploader */
    [data-testid="stFileUploaderDropzone"] {
        background-color: #FFFFFF;
        border: 2px dashed #8DB99B;
        border-radius: 16px;
        padding: 25px;
    }

    /* Expanders */
    [data-testid="stExpander"] {
        background-color: #FFFFFF;
        border: 1px solid #DCE8DF;
        border-radius: 12px;
    }

    /* Images */
    [data-testid="stImage"] img {
        border-radius: 12px;
    }

    /* Charts */
    [data-testid="stPlotlyChart"] {
        background-color: #FFFFFF;
        border: 1px solid #DCE8DF;
        border-radius: 16px;
        padding: 10px;
    }

    /* Data tables */
    [data-testid="stDataFrame"] {
        border-radius: 12px;
        overflow: hidden;
    }

    /* Dividers */
    hr {
        border-color: #DCE8DF;
    }

    /* Homepage hero banner */
    .hero-banner {
        background: linear-gradient(
            135deg, #174D35, #237A46
        );
        padding: 40px;
        border-radius: 20px;
        margin-bottom: 25px;
        color: white;
    }

    .hero-banner h1 {
        color: white !important;
        font-size: 38px;
        margin-bottom: 12px;
    }

    .hero-banner p {
        color: #E2EFE5;
        font-size: 17px;
        line-height: 1.7;
    }

    /* Feature cards */
    .feature-card {
        background-color: #FFFFFF;
        border: 1px solid #DCE8DF;
        border-radius: 16px;
        padding: 24px;
        min-height: 170px;
        margin-bottom: 15px;
        box-shadow: 0 4px 14px rgba(23, 77, 53, 0.06);
    }

    .feature-icon {
        font-size: 32px;
        margin-bottom: 10px;
    }

    .feature-card h3 {
        font-size: 20px;
        margin-bottom: 10px;
    }

    .feature-card p {
        color: #526B5B;
        font-size: 14px;
        line-height: 1.6;
    }

    /* Footer */
    .plantcare-footer {
        text-align: center;
        color: #718578;
        font-size: 13px;
        padding: 20px;
    }

    /* Mobile responsive layout */
    @media (max-width: 768px) {

        .block-container {
            padding: 1rem;
        }

        .hero-banner {
            padding: 24px;
        }

        .hero-banner h1 {
            font-size: 28px;
        }

        [data-testid="stMetric"] {
            padding: 14px;
        }

        .feature-card {
            min-height: auto;
        }

    }

    </style>
    """, unsafe_allow_html=True)
