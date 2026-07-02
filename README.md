# 🎬 K-Drama Rating Prediction using Linear Regression

## 📌 Project Overview

This project predicts the **rating of a K-drama** using machine learning. The dataset contains information about K-dramas such as genres, main actors, writers, directors, release years, and user votes.

The goal of this project is to build a complete machine learning pipeline—from data preprocessing to model evaluation—using **Linear Regression**.

---

## 📂 Dataset

**Dataset:** K-Dramas Dataset (2021–2025)

### Features Used

* Genres
* Votes
* Main Lead 1
* Main Lead 2
* Start Year
* End Year
* Writer
* Director

### Target Variable

* Rating

### Dropped Columns

The following columns were removed because they do not help the model generalize or require more advanced techniques:

* Title
* Synopsis (text data)
* Image URL
* ID
* Unnamed index column

---

## 🛠️ Technologies Used

* Python
* NumPy
* Pandas
* Scikit-learn

---

## 📊 Data Preprocessing

The following preprocessing steps were performed:

* Loaded the dataset using Pandas.
* Checked for missing values.
* Filled missing values where required.
* Encoded categorical features using `LabelEncoder`.
* Converted date columns into usable numeric values.
* Removed unnecessary columns.
* Split the dataset into training and testing sets (80:20).

---

## 🤖 Machine Learning Model

**Algorithm Used**

* Linear Regression

---

## 📈 Model Evaluation

The model was evaluated using the following regression metrics:

* Mean Absolute Error (MAE)
* Mean Squared Error (MSE)
* Root Mean Squared Error (RMSE)
* R² Score

### Results

| Metric   |  Value |
| -------- | -----: |
| MAE      | 0.6405 |
| MSE      | 0.6467 |
| RMSE     | 0.8042 |
| R² Score | 0.1363 |

---

## 📌 Observations

* The complete machine learning workflow was successfully implemented.
* Linear Regression was able to make predictions, but the R² score indicates that the selected features explain only a small portion of the variation in K-drama ratings.
* This suggests that additional features or more advanced machine learning models may improve prediction performance.

---

## 🚀 Future Improvements

* Use One-Hot Encoding instead of Label Encoding for categorical variables.
* Perform feature engineering.
* Train and compare additional regression models such as:

  * Decision Tree Regressor
  * Random Forest Regressor
  * K-Nearest Neighbors Regressor
* Tune model hyperparameters.
* Create a web application using Flask or FastAPI for deployment.

---

## 📁 Project Structure

```text
KDrama-Rating-Prediction/
│
├── Dataset/
│   └── Kdramas dataset (2021-2025).csv
|
├──files/
     |---stage1.py
     |--- stage2.py
├── README.md

```

---

## 🎯 Learning Outcomes

Through this project, I learned how to:

* Load and explore a real-world dataset.
* Perform data cleaning and preprocessing.
* Handle categorical features.
* Split data into training and testing sets.
* Train a Linear Regression model.
* Evaluate model performance using regression metrics.
* Debug preprocessing and model training issues.

---

## 👩‍💻 Author

**Vanshika Yadav**

This project is part of my machine learning learning journey and portfolio.
