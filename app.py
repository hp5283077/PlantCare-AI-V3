
from core.prediction_engine import PredictionEngine
from core.gradcam import GradCAM
from core.image_validator import ImageValidator
from core.plant_verifier import PlantVerifier
import hashlib
from core.database import (
    initialize_database,
    save_prediction,
    get_predictions,
    delete_prediction,
    clear_history
)
from core.report_generator import generate_pdf_report
from core.analytics_dashboard import render_analytics_dashboard
from core.ui_styles import apply_custom_styles
import streamlit as st
import pandas as pd
import plotly.express as px
import tempfile
import os
import re

from pathlib import Path
from PIL import Image


# ==================================================
# PAGE CONFIGURATION
# ==================================================

st.set_page_config(
    page_title="PlantCare AI V3",
    page_icon="🌿",
    layout="wide"
)


# ==================================================
# CUSTOM STYLING
# ==================================================

apply_custom_styles()
st.markdown("""<style>
[data-testid="stSidebar"] [role="radio"][aria-checked="true"] > div:first-child,
[data-testid="stSidebar"] input:checked + div { background-color: #237A46 !important; }
[data-testid="stProgress"] div[role="progressbar"] > div { background-color: #237A46 !important; }
</style>""", unsafe_allow_html=True)


def readable_class(value):
    return re.sub(r"_+", " ", str(value)).strip().title()


# ==================================================
# LOAD AI MODELS
# ==================================================

@st.cache_resource
def load_engine():
    return PredictionEngine()


@st.cache_resource
def load_verifier():
    return PlantVerifier()


@st.cache_resource
def load_gradcam():
    return GradCAM()


# ==================================================
# INITIALIZE DATABASE
# ==================================================

initialize_database()


# ==================================================
# SIDEBAR
# ==================================================

with st.sidebar:
    st.title("🌿 PlantCare AI")
    st.caption("INTELLIGENT AGRICULTURE | V3.0")

    page = st.radio(
        "Navigation",
        [
            "Overview",
            "Plant Diagnosis",
            "Prediction History",
            "Analytics Dashboard",
            "About"
        ]
    )

    st.divider()
    st.success("AI System Ready")
    st.caption("Powered by EfficientNetB0")


# ==================================================
# OVERVIEW PAGE
# ==================================================

if page == "Overview":

    st.markdown("""
    <div class="hero-banner">
        <p>🌿 PLANTCARE AI V3</p>
        <h1>Smarter plant care starts here.</h1>
        <p>Detect potential plant diseases, understand AI predictions
        and make informed plant care decisions.</p>
    </div>
    """, unsafe_allow_html=True)

    c1, c2, c3 = st.columns(3)
    c1.metric("Supported Plants", 3)
    c2.metric("Classification Categories", 15)
    c3.metric("AI Architecture", "CNN")

    st.divider()
    st.subheader("Explore PlantCare AI")

    def feature_card(icon, title, description):
        st.markdown(f"""
        <div class="feature-card">
            <div class="feature-icon">{icon}</div>
            <h3>{title}</h3>
            <p>{description}</p>
        </div>
        """, unsafe_allow_html=True)

    col1, col2 = st.columns(2)
    with col1:
        feature_card("🔬", "AI Plant Diagnosis",
                     "Identify potential plant diseases from leaf images.")
        feature_card("📊", "Smart Analytics",
                     "Monitor plant health, disease frequency and scan trends.")
    with col2:
        feature_card("🧠", "Explainable AI",
                     "Understand image regions influencing predictions with Grad-CAM.")
        feature_card("📄", "Diagnosis Reports",
                     "Download detailed PDF reports with predictions and care guidance.")

    st.divider()
    st.subheader("🌱 Supported Plant Species")
    a, b, c = st.columns(3)
    with a:
        feature_card("🍅", "Tomato", "10 classification categories")
    with b:
        feature_card("🥔", "Potato", "3 classification categories")
    with c:
        feature_card("🫑", "Bell Pepper", "2 classification categories")

    st.divider()
    st.subheader("How It Works")
    s1, s2, s3, s4 = st.columns(4)
    s1.info("1. Upload Leaf Image")
    s2.info("2. AI Analysis")
    s3.info("3. View Prediction")
    s4.info("4. Download Report")
    st.info("To begin, select Plant Diagnosis from the sidebar.")
    st.caption("AI predictions are informational and should be verified by an agricultural expert.")


# ==================================================
# PLANT DIAGNOSIS PAGE
# ==================================================

elif page == "Plant Diagnosis":

    st.markdown("""<div class="hero-banner">
        <h1>🔬 Plant Disease Diagnosis</h1>
        <p>Upload a clear leaf image for intelligent plant health analysis.</p>
    </div>""", unsafe_allow_html=True)
    st.caption("Supported plants: Tomato, Potato and Bell Pepper. JPG, JPEG or PNG.")

    uploaded_file = st.file_uploader(
        "Upload a plant leaf image",
        type=["jpg", "jpeg", "png"]
    )

    if uploaded_file is not None:

        try:
            image = Image.open(uploaded_file).convert("RGB")
        except Exception:
            st.error("Invalid image. Please upload a valid image.")
            st.stop()

        preview, instructions = st.columns([1, 1])
        with preview:
            st.image(image, caption="Uploaded Plant Image", width=400)
        with instructions:
            st.subheader("Ready to analyze")
            st.write("Use a clear image of a single leaf in good lighting.")
            st.caption(f"Image size: {image.width} × {image.height} pixels")
            image_key = hashlib.sha256(uploaded_file.getvalue()).hexdigest()
            if st.button("Check plant species", width="stretch"):
                st.session_state.pop("verifier_result", None)
                check_path = None
                try:
                    with tempfile.NamedTemporaryFile(delete=False, suffix=Path(uploaded_file.name).suffix) as temp:
                        temp.write(uploaded_file.getvalue())
                        check_path = temp.name
                    validation = ImageValidator().validate(check_path)
                    if not validation["valid"]:
                        st.error("Image quality validation failed.")
                        for error in validation["errors"]:
                            st.warning(error)
                    else:
                        with st.spinner("Checking plant species..."):
                            suggestion, score = load_verifier().predict(check_path)
                        st.session_state["verifier_result"] = (image_key, suggestion, score)
                except Exception as error:
                    st.warning(f"Experimental verifier unavailable: {error}. You may confirm manually.")
                finally:
                    if check_path and os.path.exists(check_path):
                        os.remove(check_path)
            verification = st.session_state.get("verifier_result")
            if verification and verification[0] == image_key:
                st.info(f"Experimental suggestion: {verification[1].replace('_', ' ')} ({verification[2]:.2f}% model score)")
            st.caption("Experimental verifier: 44% accuracy on 25 real-world test images. Confirm independently.")
            confirmed_plant = st.selectbox("Confirm actual plant species", ["Select plant", "Bell Pepper", "Potato", "Tomato", "Other plant / non-leaf / unsure"], key="plant_" + image_key)
            if confirmed_plant == "Other plant / non-leaf / unsure":
                st.warning("Diagnosis is only available for supported plant leaves.")
            analyze = st.button("Analyze Plant", width="stretch", disabled=confirmed_plant not in ("Bell Pepper", "Potato", "Tomato"))

        if analyze:

            temp_path = None
            cam_result = None

            try:

                # ----------------------------------
                # AI PREDICTION
                # ----------------------------------

                with st.spinner("AI is analyzing your plant..."):

                    suffix = Path(uploaded_file.name).suffix

                    with tempfile.NamedTemporaryFile(
                        delete=False,
                        suffix=suffix
                    ) as temp:

                        temp.write(uploaded_file.getvalue())
                        temp_path = temp.name

                    validator = ImageValidator()
                    validation = validator.validate(temp_path)

                    if not validation["valid"]:
                        st.error("Image quality validation failed.")
                        for error in validation["errors"]:
                            st.warning(error)

                        st.stop()

                    engine = load_engine()
                    result = engine.predict(temp_path)
                    if result["plant"] != confirmed_plant:
                        st.warning(f"Disease model predicts {result['plant']}, but you confirmed {confirmed_plant}. Diagnosis withheld. Upload a clearer leaf image.")
                        st.stop()

                    save_prediction(
                        uploaded_file.name,
                        result
                    )

                # ----------------------------------
                # DIAGNOSIS RESULTS
                # ----------------------------------

                st.divider()
                st.subheader("Diagnosis Results")

                c1, c2 = st.columns(2)

                c1.metric(
                    "Plant Species",
                    result["plant"]
                )

                c2.metric(
                    "Health Status",
                    result["health_status"]
                )

                c3, c4 = st.columns(2)

                c3.metric(
                    "AI Confidence",
                    f'{result["confidence"]:.2f}%'
                )

                c4.metric(
                    "Confidence Level",
                    result["confidence_level"]
                )

                accepted = result.get(
                    "reliability", {}
                ).get("prediction_accepted", False)

                status = str(result["health_status"]).strip().lower()
                confidence = float(result["confidence"])
                st.progress(max(0.0, min(1.0, confidence / 100)),
                            text=f"AI prediction confidence: {confidence:.2f}%")
                if not accepted or status == "uncertain":
                    st.warning("Uncertain prediction. Try a clearer image of a supported leaf.")
                elif status == "diseased":
                    st.error("Potential disease detected. Review the plant care guidance below.")
                elif status == "healthy":
                    st.success("The model predicts a healthy leaf.")
                else:
                    st.info("Plant analysis completed.")

                st.subheader("Predicted class" if accepted else "Tentative predicted class")
                st.write(readable_class(result["predicted_class"]))
                st.caption("Confidence is a model score, not a guarantee of correctness.")

                # ----------------------------------
                # TOP 3 PREDICTIONS
                # ----------------------------------

                st.subheader("Top 3 AI Predictions")

                df = pd.DataFrame(
                    result["top_predictions"]
                )

                df["Prediction"] = df["class"].map(readable_class)
                df["Score"] = df["confidence"].map(lambda v: f"{v:.2f}%")
                fig = px.bar(
                    df, x="confidence", y="Prediction", orientation="h",
                    text="Score", color_discrete_sequence=["#237A46"]
                )
                fig.update_traces(textposition="auto", cliponaxis=False)
                fig.update_layout(
                    xaxis_title="Confidence (%)", yaxis_title=None,
                    yaxis=dict(autorange="reversed"), height=300,
                    margin=dict(l=10, r=25, t=15, b=35),
                    showlegend=False
                )

                fig.update_xaxes(range=[0, 100])

                st.plotly_chart(
                    fig,
                    width="stretch"
                )

                # ----------------------------------
                # DISEASE INFORMATION
                # ----------------------------------

                disease_info = result.get(
                    "disease_info", {}
                )

                # ----------------------------------
                # GRAD-CAM EXPLAINABLE AI
                # ----------------------------------

                st.divider()

                st.subheader(
                    "🧠 Explainable AI - Grad-CAM"
                )

                try:

                    with st.spinner(
                        "Generating AI heatmap..."
                    ):

                        gradcam = load_gradcam()

                        cam_result = gradcam.generate(
                            temp_path
                        )

                    col1, col2, col3 = st.columns(3)

                    with col1:

                        st.image(
                            image,
                            caption="Original Leaf",
                            width="stretch"
                        )

                    with col2:

                        st.image(
                            cam_result["heatmap"],
                            caption="AI Heatmap",
                            width="stretch"
                        )

                    with col3:

                        st.image(
                            cam_result["overlay"],
                            caption="Grad-CAM Overlay",
                            width="stretch"
                        )

                    st.markdown(
                        "### Heatmap Interpretation"
                    )

                    st.write(
                        "🔴 Red: Strong positive influence"
                    )

                    st.write(
                        "🟡 Yellow: Moderate influence"
                    )

                    st.write(
                        "🔵 Blue: Lower influence"
                    )

                    st.info(
                        "Grad-CAM highlights image regions "
                        "that influence the AI prediction. "
                        "It does not confirm the exact "
                        "infected area or disease severity."
                    )

                except Exception as cam_error:

                    cam_result = None

                    st.warning(
                        f"Grad-CAM unavailable: {cam_error}"
                    )

                # ----------------------------------
                # DISEASE DETAILS
                # ----------------------------------

                if accepted and isinstance(
                    disease_info, dict
                ):

                    st.subheader(
                        "📋 Disease Information"
                    )

                    for key, value in disease_info.items():

                        heading = key.replace(
                            "_", " "
                        ).title()

                        icon = {"treatment": "💚", "prevention": "🛡️", "symptoms": "🔎"}.get(key.lower(), "📋")
                        with st.container(border=True):
                            st.markdown(f"**{icon} {heading}**")

                            if isinstance(value, list):

                                for item in value:

                                    st.write(f"• {item}")

                            else:

                                st.write(value)

                # ----------------------------------
                # PDF REPORT DOWNLOAD
                # ----------------------------------

                st.divider()

                st.subheader(
                    "📄 Download Diagnosis Report"
                )

                st.write(
                    "Download a detailed PDF report containing "
                    "the diagnosis results, AI visualization "
                    "and plant care information."
                )

                try:

                    with st.spinner(
                        "Preparing PDF report..."
                    ):

                        with tempfile.TemporaryDirectory() as report_dir:

                            overlay_path = None

                            if cam_result is not None:

                                overlay = cam_result.get(
                                    "overlay"
                                )

                                if isinstance(
                                    overlay, (str, Path)
                                ):

                                    overlay_path = str(
                                        overlay
                                    )

                                elif overlay is not None:

                                    overlay_path = str(
                                        Path(report_dir)
                                        / "gradcam_overlay.png"
                                    )

                                    if isinstance(
                                        overlay, Image.Image
                                    ):

                                        overlay.convert(
                                            "RGB"
                                        ).save(overlay_path)

                                    else:

                                        Image.fromarray(
                                            overlay
                                        ).convert(
                                            "RGB"
                                        ).save(overlay_path)

                            report_result = dict(result)

                            if not accepted:

                                report_result[
                                    "disease_info"
                                ] = {}

                            pdf_data = generate_pdf_report(
                                report_result,
                                temp_path,
                                overlay_path
                            )

                            if hasattr(pdf_data, "getvalue"):

                                pdf_data = pdf_data.getvalue()

                    st.download_button(
                        label="⬇ Download PDF Report",
                        data=pdf_data,
                        file_name="PlantCare_AI_Diagnosis.pdf",
                        mime="application/pdf",
                        on_click="ignore",
                        width="stretch"
                    )

                    st.success(
                        "PDF report is ready to download."
                    )

                except Exception as report_error:

                    st.warning(
                        f"PDF report unavailable: {report_error}"
                    )

                # ----------------------------------
                # DISCLAIMER
                # ----------------------------------

                st.caption(
                    "AI predictions are informational and "
                    "should be verified by an agricultural expert."
                )

            except Exception as e:

                st.error(
                    f"Analysis failed: {e}"
                )

            finally:

                if temp_path and os.path.exists(temp_path):

                    os.remove(temp_path)


# ==================================================
# PREDICTION HISTORY PAGE
# ==================================================

elif page == "Prediction History":

    st.title("📊 Prediction History")

    st.caption(
        "Saved plant diagnosis records"
    )

    records = get_predictions()

    if records:

        history_df = pd.DataFrame(records)

        total = len(history_df)

        healthy = len(
            history_df[
                history_df["health_status"] == "Healthy"
            ]
        )

        diseased = len(
            history_df[
                history_df["health_status"] == "Diseased"
            ]
        )

        uncertain = len(
            history_df[
                history_df["health_status"] == "Uncertain"
            ]
        )

        c1, c2, c3, c4 = st.columns(4)

        c1.metric("Total Scans", total)
        c2.metric("Healthy", healthy)
        c3.metric("Diseased", diseased)
        c4.metric("Uncertain", uncertain)

        st.divider()

        # ------------------------------------------
        # SEARCH RECORDS
        # ------------------------------------------

        search = st.text_input(
            "Search plant or disease"
        )

        filtered_df = history_df.copy()

        if search:

            filtered_df = filtered_df[

                filtered_df["plant"].str.contains(
                    search,
                    case=False,
                    regex=False,
                    na=False
                )

                |

                filtered_df["predicted_class"].str.contains(
                    search,
                    case=False,
                    regex=False,
                    na=False
                )

            ]

        # ------------------------------------------
        # DISPLAY HISTORY
        # ------------------------------------------

        display_df = filtered_df.rename(columns={
            "id": "ID",
            "image_name": "Image",
            "plant": "Plant",
            "predicted_class": "Prediction",
            "health_status": "Status",
            "confidence": "Confidence (%)",
            "reliability": "Reliability",
            "created_at": "Date and Time"
        })

        st.dataframe(
            display_df,
            width="stretch",
            hide_index=True
        )

        # ------------------------------------------
        # DOWNLOAD CSV
        # ------------------------------------------

        st.download_button(
            label="⬇ Download History CSV",
            data=display_df.to_csv(index=False),
            file_name="plantcare_history.csv",
            mime="text/csv",
            on_click="ignore"
        )

        st.divider()

        # ------------------------------------------
        # DELETE INDIVIDUAL RECORD
        # ------------------------------------------

        st.subheader("Manage Records")

        selected_id = st.selectbox(
            "Select record ID to delete",
            history_df["id"].tolist()
        )

        if st.button("Delete Selected Record"):

            delete_prediction(int(selected_id))
            st.rerun()

        # ------------------------------------------
        # CLEAR COMPLETE HISTORY
        # ------------------------------------------

        st.subheader("Clear All History")

        confirm = st.checkbox(
            "I confirm permanent deletion of all records"
        )

        if st.button(
            "Clear All History",
            disabled=not confirm
        ):

            clear_history()
            st.rerun()

    else:

        st.info(
            "No predictions recorded yet. "
            "Analyze a plant to create your first record."
        )


# Analytics Dashboard page
elif page == "Analytics Dashboard":

    render_analytics_dashboard()
# ==================================================
# ABOUT PAGE
# ==================================================

elif page == "About":

    st.title("About PlantCare AI V3")

    st.write(
        "PlantCare AI V3 is an artificial intelligence "
        "application developed to identify plant diseases "
        "from leaf images."
    )

    st.subheader("Technologies Used")

    st.write("• Python")
    st.write("• TensorFlow and Keras")
    st.write("• EfficientNetB0")
    st.write("• Streamlit")
    st.write("• Plotly")
    st.write("• PlantVillage Dataset")
    st.write("• SQLite Database")
    st.write("• Grad-CAM Explainable AI")
    st.write("• ReportLab PDF Generation")

    st.divider()

    st.subheader("Application Features")

    st.write("• AI-powered plant disease detection")
    st.write("• 15 plant classification categories")
    st.write("• Prediction confidence analysis")
    st.write("• Prediction reliability assessment")
    st.write("• Explainable AI visualization")
    st.write("• Disease information and plant care guidance")
    st.write("• Prediction history management")
    st.write("• CSV history export")
    st.write("• PDF diagnosis report generation")

    st.info(
        "This application is an AI-assisted plant health "
        "analysis tool and does not replace professional "
        "agricultural advice."
    )


# ==================================================
# FOOTER
# ==================================================

st.divider()

st.caption(
    "PlantCare AI V3 | Intelligent Agriculture "
    "| AI-Powered Plant Health Monitoring"
)
