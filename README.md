# 🏠 House Price Prediction Using Machine Learning

A beginner-friendly Machine Learning project that predicts house prices based on area, number of bedrooms, and number of bathrooms using **Multiple Linear Regression**.

The project includes data analysis, visualization, preprocessing, model training, evaluation, prediction, and an interactive web application built using Streamlit.

## 🚀 Features

- Exploratory Data Analysis (EDA)
- Data visualization using Matplotlib
- Data preprocessing using Pandas
- Multiple Linear Regression model
- Model evaluation using MAE, MSE, and R² Score
- Model saving and loading using Joblib
- Interactive prediction interface using Streamlit

## 🛠️ Technologies Used

- Python
- NumPy
- Pandas
- Matplotlib
- Scikit-learn
- Joblib
- Streamlit

## 📂 Project Structure

```text
ML_Project_01_House_Price_Prediction/
│
├── dataset/
│   └── house_data.csv
│
├── models/
│   └── house_price_model.pkl
│
├── src/
│   ├── data_analysis.py
│   ├── data_preprocessing.py
│   ├── data_visualization.py
│   ├── model_training.py
│   ├── model_evaluation.py
│   ├── model_visualization.py
│   ├── prediction.py
│   ├── save_model.py
│   └── load_model.py
│
├── notebooks/
│
├── app.py
├── requirements.txt
├── README.md
└── .gitignore
```

## ⚙️ Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/AbirSingh01/ML_Project_01_House_Price_Prediction.git
```

### 2. Navigate to the Project Directory

```bash
cd ML_Project_01_House_Price_Prediction
```

### 3. Create a Virtual Environment

```bash
python -m venv venv
```

### 4. Activate the Virtual Environment

**Windows PowerShell:**

```powershell
.\venv\Scripts\Activate.ps1
```

### 5. Install Dependencies

```bash
pip install -r requirements.txt
```

### 6. Run the Streamlit Application

```bash
python -m streamlit run app.py
```

The application will open in your browser.

## 📊 Machine Learning Workflow

1. Load the house price dataset.
2. Perform exploratory data analysis.
3. Visualize relationships between features and house prices.
4. Separate independent and dependent variables.
5. Split the dataset into training and testing sets.
6. Train a Multiple Linear Regression model.
7. Evaluate model performance.
8. Save the trained model using Joblib.
9. Load the model for predictions.
10. Deploy the prediction interface using Streamlit.

## 📈 Model Evaluation

The model was evaluated using:

- Mean Absolute Error (MAE)
- Mean Squared Error (MSE)
- R² Score

The initial evaluation produced an R² score of approximately **0.9957**.

**Note:** This project uses a small synthetic dataset containing only 15 records. Therefore, the evaluation score is for educational demonstration and does not indicate real-world prediction accuracy.

## 🖥️ Application Preview

The Streamlit application allows users to enter:

- Area (Square Feet)
- Number of Bedrooms
- Number of Bathrooms

It then displays the estimated house price.

## 🔮 Future Improvements

- Use a larger real-world housing dataset.
- Experiment with additional regression algorithms.
- Improve model generalization and evaluation.
- Add more property-related features.
- Deploy the application online.

## 👨‍💻 Author

**Abir Singh**

B.Tech – Artificial Intelligence and Machine Learning

GitHub: [AbirSingh01](https://github.com/AbirSingh01)

---

⭐ If you find this project useful, consider giving it a star!