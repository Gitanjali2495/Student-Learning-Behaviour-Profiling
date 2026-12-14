# Student-Learning-Behaviour-Profiling
# 🎓 Student Learning Behaviour Profiling Using Machine Learning

## 📌 Project Overview

Student Learning Behaviour Profiling is an Unsupervised Machine Learning project that identifies different patterns of student learning behaviour based on attendance, assignment activity, and academic performance.

The project uses the **K-Means Clustering algorithm** to group students into different behavioural categories, helping educators understand student engagement and learning patterns.

The Elbow Method is used to determine the optimal number of clusters, while Principal Component Analysis (PCA) is used to reduce dimensions and visualize the clusters.

The project also includes model training, evaluation, prediction, and deployment using Streamlit.

## 🎯 Project Objectives

- Analyze student attendance and academic performance.
- Identify different student learning behaviour patterns.
- Group students using K-Means clustering.
- Determine the optimal number of clusters using the Elbow Method.
- Visualize student clusters using PCA.
- Build an interactive student behaviour analysis dashboard.
- Test the trained model on new student datasets.

## 🧠 Machine Learning Algorithms and Techniques

**1. K-Means Clustering**
- Groups students based on similarities in their learning behaviour.
- Identifies different student behaviour patterns.

**2. Elbow Method**
- Helps determine the optimal number of clusters.
- Uses Within-Cluster Sum of Squares (WCSS).

**3. Principal Component Analysis (PCA)**
- Reduces the number of dimensions.
- Visualizes student clusters in a 2D scatter plot.

**4. StandardScaler**
- Standardizes numerical features before applying K-Means.

**5. Silhouette Score**
- Evaluates how well-separated the clusters are.

## 📊 Dataset Description

The project uses a CSV dataset containing 240 simulated student records.

| Feature | Description |
|---|---|
| Student_ID | Unique student identification |
| Attendance_Percentage | Student attendance percentage |
| Assignments_Completed | Number of completed assignments |
| Total_Assignments | Total assignments given |
| Late_Submissions | Number of late submissions |
| Average_Marks | Average academic marks |
| Quiz_Average | Average quiz score |
| LMS_Logins_Per_Week | Weekly learning platform logins |

### Feature Engineering

Two additional features are created:

- Assignment Completion Rate
- Late Submission Rate

These features provide additional information about student assignment behaviour.

## 👥 Student Behaviour Categories

The project aims to identify the following learning behaviour patterns:

**1. Consistent Learners**
- Regular attendance.
- High assignment completion.
- Fewer late submissions.
- Good academic performance.

**2. Last-Minute Learners**
- Higher late submission activity.
- May complete assignments close to deadlines.
- Inconsistent assignment behaviour.

**3. Disengaged Learners**
- Lower attendance.
- Fewer completed assignments.
- Lower participation and academic performance.

*Note: Behaviour categories are assigned by interpreting the average characteristics of the clusters. K-Means itself does not generate these labels.*

## ⚙️ Project Workflow

1. Dataset Collection
2. Data Loading
3. Data Cleaning and Preprocessing
4. Exploratory Data Analysis (EDA)
5. Feature Engineering
6. Feature Selection
7. Feature Scaling using StandardScaler
8. Optimal Cluster Selection using Elbow Method
9. Silhouette Score Evaluation
10. K-Means Model Training
11. Student Cluster Profiling
12. PCA Visualization
13. Model Evaluation
14. Model Saving using Joblib
15. Prediction on New Student Data
16. Streamlit Web Application Development
17. Model Deployment

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Programming Language |
| Google Colab | Development Environment |
| Pandas | Data Manipulation |
| NumPy | Numerical Operations |
| Matplotlib | Data Visualization |
| Seaborn | Statistical Visualization |
| Scikit-learn | Machine Learning |
| Joblib | Model Saving and Loading |
| Streamlit | Web Application |
| GitHub | Version Control and Project Hosting |

## 📂 Project Structure

```text
Student-Learning-Behaviour-Profiling/
│
├── student_learning_behaviour.csv
├── Student_Learning_Behaviour_Profiling.ipynb
├── student_behaviour_results.csv
├── app.py
├── model.joblib
├── requirements.txt
└── README.md
```

## 🚀 How to Run the Project

### Step 1: Clone the Repository

```bash
git clone https://github.com/YOUR-USERNAME/Student-Learning-Behaviour-Profiling.git
```

### Step 2: Open the Project Folder

```bash
cd Student-Learning-Behaviour-Profiling
```

### Step 3: Install Required Libraries

```bash
pip install -r requirements.txt
```

### Step 4: Run the Streamlit Application

```bash
streamlit run app.py
```

### Step 5: Upload Dataset

- Open the Streamlit application.
- Upload the student CSV dataset.
- View the student behaviour analysis.
- Explore cluster distribution and student profiles.
- Download the prediction results.

## 📈 Expected Project Outputs

- Student attendance and marks analysis.
- Elbow Method graph.
- Silhouette Score comparison.
- K-Means clustering results.
- Student behaviour profiles.
- PCA cluster visualization.
- Student behaviour prediction report.
- Interactive Streamlit dashboard.

## 🔮 Future Scope

- Integration with college management systems.
- Real-time student performance monitoring.
- Semester-wise learning behaviour analysis.
- Early identification of students who may need academic support.
- Additional learning activity features.
- Advanced interactive analytics dashboard.

## ⚠️ Dataset and Model Limitations

- The initial dataset contains simulated student records.
- Cluster labels are based on rule-based interpretation of cluster characteristics.
- Results may vary with different datasets and feature selections.
- The model should be retrained when the dataset structure or selected features change.
- The system is intended to support educational analysis, not replace teacher judgment.

## 👩‍💻 Author

**Gitanjali Dhage**

B.Tech – Artificial Intelligence and Data Science

Zeal College of Engineering and Research

## ⭐ Acknowledgement

This project was developed as part of academic learning in Machine Learning, focusing on unsupervised learning, clustering, dimensionality reduction, and model deployment.

---

**If you find this project useful, consider giving the repository a star!** ⭐
