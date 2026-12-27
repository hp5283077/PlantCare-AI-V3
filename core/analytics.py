
import pandas as pd

from core.database import get_predictions


class AnalyticsEngine:

    def __init__(self):
        self.refresh()

    def refresh(self):

        records = get_predictions()

        self.df = pd.DataFrame(records)

        required_columns = [
            "plant",
            "predicted_class",
            "health_status",
            "confidence",
            "created_at"
        ]

        for column in required_columns:
            if column not in self.df.columns:
                self.df[column] = None

        self.df["confidence"] = pd.to_numeric(
            self.df["confidence"],
            errors="coerce"
        )

        self.df["created_at"] = pd.to_datetime(
            self.df["created_at"],
            errors="coerce"
        )

        return self.df

    # Overall statistics

    def get_summary(self):

        total = len(self.df)

        healthy = int(
            (self.df["health_status"] == "Healthy").sum()
        )

        diseased = int(
            (self.df["health_status"] == "Diseased").sum()
        )

        uncertain = int(
            (self.df["health_status"] == "Uncertain").sum()
        )

        average = self.df["confidence"].mean()

        average_confidence = (
            round(float(average), 2)
            if pd.notna(average)
            else 0.0
        )

        return {
            "total_scans": total,
            "healthy": healthy,
            "diseased": diseased,
            "uncertain": uncertain,
            "average_confidence": average_confidence
        }

    # Plant health distribution

    def get_health_distribution(self):

        return (
            self.df["health_status"]
            .value_counts()
            .rename_axis("Status")
            .reset_index(name="Count")
        )

    # Plant species distribution

    def get_plant_distribution(self):

        return (
            self.df["plant"]
            .value_counts()
            .rename_axis("Plant")
            .reset_index(name="Count")
        )

    # Disease frequency

    def get_disease_distribution(self):

        diseased = self.df[
            self.df["health_status"] == "Diseased"
        ]

        return (
            diseased["predicted_class"]
            .value_counts()
            .rename_axis("Disease")
            .reset_index(name="Count")
        )

    # Daily scan trends

    def get_daily_trends(self):

        data = self.df.dropna(
            subset=["created_at"]
        ).copy()

        data["Date"] = data["created_at"].dt.date

        return (
            data.groupby("Date")
            .size()
            .reset_index(name="Scans")
            .sort_values("Date")
        )

    # Monthly scan trends

    def get_monthly_trends(self):

        data = self.df.dropna(
            subset=["created_at"]
        ).copy()

        data["Month"] = (
            data["created_at"]
            .dt.to_period("M")
            .astype(str)
        )

        return (
            data.groupby("Month")
            .size()
            .reset_index(name="Scans")
            .sort_values("Month")
        )

    # Confidence distribution

    def get_confidence_distribution(self):

        data = self.df.dropna(
            subset=["confidence"]
        ).copy()

        return data[
            ["plant", "confidence"]
        ]

    # Most frequently predicted disease

    def get_most_common_disease(self):

        diseases = self.get_disease_distribution()

        if diseases.empty:
            return "No disease records"

        return str(diseases.iloc[0]["Disease"])


# Module testing

if __name__ == "__main__":

    analytics = AnalyticsEngine()

    print("=" * 50)
    print("PLANTCARE AI V3 - ANALYTICS TEST")
    print("=" * 50)

    print("\nOVERALL SUMMARY")

    for key, value in analytics.get_summary().items():
        print(f"{key}: {value}")

    print("\nHEALTH DISTRIBUTION")
    print(analytics.get_health_distribution())

    print("\nPLANT DISTRIBUTION")
    print(analytics.get_plant_distribution())

    print("\nDISEASE DISTRIBUTION")
    print(analytics.get_disease_distribution())

    print("\nDAILY SCAN TRENDS")
    print(analytics.get_daily_trends())

    print("\nMONTHLY SCAN TRENDS")
    print(analytics.get_monthly_trends())

    print("\nMOST COMMON DISEASE")
    print(analytics.get_most_common_disease())

    print("\n" + "=" * 50)
    print("Analytics engine test completed!")
    print("=" * 50)
