
import streamlit as st
import pandas as pd
import numpy as np
import joblib
import matplotlib.pyplot as plt
import seaborn as sns

st.set_page_config(
    page_title="Student Behaviour Profiling",
    page_icon="🎓",
    layout="wide"
)

# Load trained model
@st.cache_resource
def load_model():
    return joblib.load("model.joblib")

bundle = load_model()

scaler = bundle["scaler"]
kmeans = bundle["kmeans"]
features = bundle["features"]
cluster_names = bundle["cluster_names"]

st.title("🎓 Student Learning Behaviour Profiling")

st.write(
    "Analyze student attendance, assignment activity "
    "and academic performance using Machine Learning."
)

st.info(
    "Upload a CSV containing the same source columns "
    "used to train the model."
)

uploaded_file = st.file_uploader(
    "Upload Student CSV",
    type=["csv"]
)

if uploaded_file is not None:

    data = pd.read_csv(uploaded_file)

    st.subheader("Dataset Preview")

    st.dataframe(data.head())

    required = [
        "Attendance_Percentage",
        "Assignments_Completed",
        "Total_Assignments",
        "Late_Submissions",
        "Average_Marks",
        "Quiz_Average",
        "LMS_Logins_Per_Week"
    ]

    missing = [
        col for col in required
        if col not in data.columns
    ]

    if missing:

        st.error(
            f"Missing required columns: {missing}"
        )

    else:

        try:

            for col in required:
                data[col] = pd.to_numeric(
                    data[col], errors="coerce"
                )

            data[required] = data[required].fillna(
                data[required].median()
            )

            if (data["Total_Assignments"] <= 0).any():
                st.error(
                    "Total_Assignments must be greater than zero."
                )
                st.stop()

            if (
                data["Assignments_Completed"] < 0
            ).any() or (
                data["Assignments_Completed"] >
                data["Total_Assignments"]
            ).any():
                st.error("Invalid assignment counts.")
                st.stop()

            if (
                data["Late_Submissions"] < 0
            ).any() or (
                data["Late_Submissions"] >
                data["Assignments_Completed"]
            ).any():
                st.error("Invalid late submission counts.")
                st.stop()

            if not data[
                "Attendance_Percentage"
            ].between(0, 100).all():
                st.error("Attendance must be between 0 and 100.")
                st.stop()

            if not data[
                ["Average_Marks", "Quiz_Average"]
            ].apply(
                lambda col: col.between(0, 100).all()
            ).all():
                st.error("Marks must be between 0 and 100.")
                st.stop()

            # Feature engineering
            data["Assignment_Completion_Rate"] = (
                data["Assignments_Completed"] /
                data["Total_Assignments"]
            ) * 100

            data["Late_Submission_Rate"] = np.where(
                data["Assignments_Completed"] > 0,
                (
                    data["Late_Submissions"] /
                    data["Assignments_Completed"]
                ) * 100,
                0
            )

            # Prepare features
            X = data[features]

            # Scale using saved scaler
            X_scaled = scaler.transform(X)

            # Predict clusters
            data["Cluster"] = kmeans.predict(X_scaled)

            data["Behaviour_Profile"] = (
                data["Cluster"].map(cluster_names)
            )

            st.success("Student analysis completed!")

            # Dashboard metrics
            c1, c2, c3 = st.columns(3)

            c1.metric(
                "Total Students",
                len(data)
            )

            c2.metric(
                "Number of Clusters",
                data["Cluster"].nunique()
            )

            c3.metric(
                "Average Attendance",
                f"{data['Attendance_Percentage'].mean():.1f}%"
            )

            # Behaviour distribution
            st.subheader("Behaviour Distribution")

            counts = data[
                "Behaviour_Profile"
            ].value_counts()

            st.bar_chart(counts)

            # Cluster profiles
            st.subheader("Cluster Analysis")

            profile = data.groupby(
                "Behaviour_Profile"
            )[[
                "Attendance_Percentage",
                "Assignment_Completion_Rate",
                "Late_Submission_Rate",
                "Average_Marks"
            ]].mean().round(2)

            st.dataframe(profile)

            # Results
            st.subheader("Student Prediction Results")

            display_columns = [
                col for col in [
                    "Student_ID",
                    "Cluster",
                    "Behaviour_Profile",
                    "Attendance_Percentage",
                    "Assignment_Completion_Rate",
                    "Late_Submission_Rate",
                    "Average_Marks"
                ]
                if col in data.columns
            ]

            st.dataframe(
                data[display_columns],
                use_container_width=True
            )

            # Download results
            csv = data.to_csv(
                index=False
            ).encode("utf-8")

            st.download_button(
                "Download Student Behaviour Report",
                data=csv,
                file_name="student_behaviour_report.csv",
                mime="text/csv"
            )

        except Exception as e:
            st.error(f"Analysis error: {e}")

else:
    st.warning("Please upload a student CSV file.")
