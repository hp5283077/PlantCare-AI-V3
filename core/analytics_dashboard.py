
import streamlit as st
import plotly.express as px

from core.analytics import AnalyticsEngine


def render_analytics_dashboard():

    st.title("📊 Analytics Dashboard")

    st.caption(
        "Intelligent Plant Health Monitoring"
    )

    analytics = AnalyticsEngine()

    summary = analytics.get_summary()

    if summary["total_scans"] == 0:

        st.info(
            "No prediction records available. "
            "Analyze a plant to generate analytics."
        )

        return

    # Summary metrics

    c1, c2, c3, c4, c5 = st.columns(5)

    c1.metric(
        "Total Scans",
        summary["total_scans"]
    )

    c2.metric(
        "Healthy",
        summary["healthy"]
    )

    c3.metric(
        "Diseased",
        summary["diseased"]
    )

    c4.metric(
        "Uncertain",
        summary["uncertain"]
    )

    c5.metric(
        "Avg. Confidence",
        f'{summary["average_confidence"]:.2f}%'
    )

    st.divider()

    # Most common disease

    st.subheader("🔍 Key Insights")

    st.metric(
        "Most Frequently Predicted Disease",
        analytics.get_most_common_disease()
        .replace("_", " ")
    )

    st.divider()

    # Health and plant distribution

    col1, col2 = st.columns(2)

    with col1:

        st.subheader("Plant Health Distribution")

        health_df = analytics.get_health_distribution()

        if not health_df.empty:

            fig = px.pie(
                health_df,
                names="Status",
                values="Count",
                hole=0.55,
                color="Status",
                color_discrete_map={
                    "Healthy": "#239b56",
                    "Diseased": "#e74c3c",
                    "Uncertain": "#f4b942"
                }
            )

            st.plotly_chart(
                fig,
                width="stretch"
            )

    with col2:

        st.subheader("Plant Species Distribution")

        plant_df = analytics.get_plant_distribution()

        if not plant_df.empty:

            fig = px.bar(
                plant_df,
                x="Plant",
                y="Count",
                color="Plant"
            )

            st.plotly_chart(
                fig,
                width="stretch"
            )

    st.divider()

    # Disease frequency

    st.subheader("🦠 Disease Frequency Analysis")

    disease_df = analytics.get_disease_distribution()

    if not disease_df.empty:

        disease_df["Disease"] = (
            disease_df["Disease"]
            .str.replace("_", " ", regex=False)
        )

        fig = px.bar(
            disease_df,
            x="Count",
            y="Disease",
            orientation="h",
            color="Count",
            color_continuous_scale="Greens"
        )

        fig.update_layout(
            yaxis=dict(autorange="reversed")
        )

        st.plotly_chart(
            fig,
            width="stretch"
        )

    else:

        st.info("No disease records available.")

    st.divider()

    # Scan trends

    st.subheader("📈 Scan Trends")

    trend_type = st.radio(
        "Select time period",
        ["Daily", "Monthly"],
        horizontal=True
    )

    if trend_type == "Daily":

        trend_df = analytics.get_daily_trends()

        x_column = "Date"

    else:

        trend_df = analytics.get_monthly_trends()

        x_column = "Month"

    if not trend_df.empty:

        fig = px.line(
            trend_df,
            x=x_column,
            y="Scans",
            markers=True
        )

        fig.update_traces(
            line_color="#237a46"
        )

        st.plotly_chart(
            fig,
            width="stretch"
        )

    st.divider()

    # AI confidence distribution

    st.subheader("🧠 AI Confidence Analysis")

    confidence_df = (
        analytics.get_confidence_distribution()
    )

    if not confidence_df.empty:

        fig = px.histogram(
            confidence_df,
            x="confidence",
            color="plant",
            nbins=20,
            labels={
                "confidence": "AI Confidence (%)",
                "plant": "Plant Species"
            }
        )

        fig.update_xaxes(range=[0, 100])

        st.plotly_chart(
            fig,
            width="stretch"
        )

    st.caption(
        "Analytics are based on saved AI predictions. "
        "Model confidence does not represent verified accuracy."
    )
