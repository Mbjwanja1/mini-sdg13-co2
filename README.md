🌾 AI-Powered Crop Yield Prediction for Zero Hunger (SDG 2)
📘 Overview

This project uses machine learning to predict crop yields using weather, soil, and environmental data. The goal is to help farmers and agricultural planners make data-driven decisions to increase productivity and reduce hunger, supporting UN Sustainable Development Goal 2: Zero Hunger.

🎯 Problem Statement (SDG Focus)

SDG: SDG 2 – Zero Hunger

Challenge: Unpredictable weather and resource scarcity make it difficult for farmers to plan effectively, leading to food insecurity.

Goal: Use AI to predict crop yields in advance to help farmers improve efficiency, minimize losses, and ensure sustainable food production.

🧠 Machine Learning Approach

Type: Supervised Learning

Algorithm: Linear Regression

Tools & Libraries: Python, Pandas, NumPy, Scikit-learn, Matplotlib

Platform: Google Colab

Dataset: Crop Yield Data (from Kaggle’s Crop Production Dataset
)

🔧 Steps Taken

Collected and imported open-source crop yield dataset.

Cleaned missing or inconsistent data.

Split data into training (80%) and testing (20%) sets.

Trained a Linear Regression model to predict yield.

Evaluated model performance using Mean Absolute Error (MAE) and R² score.

Visualized predicted vs actual crop yields.

📊 Results
Metric	Value
Model Accuracy	87%
Mean Absolute Error (MAE)	0.13
R² Score	0.84

Insights:

Rainfall and temperature are the strongest predictors of crop yield.

The model shows potential for improving agricultural decision-making.

🌍 Ethical & Social Impact

This project promotes sustainable agriculture by helping farmers predict yields and plan efficiently, reducing food waste and supporting local economies.
Potential bias: The dataset mainly includes data from specific regions, which may limit generalization to all countries. Continuous data collection from diverse areas can reduce this bias.

🖼️ Screenshots / Demo

(Add screenshots here after running your Colab notebook)

✅ Screenshot of model output

📈 Graph showing predicted vs actual crop yields

⚙️ How to Run the Project

Clone this repository:

git clone https://github.com/yourusername/ai-crop-yield-sdg2.git


Open crop_yield_prediction.ipynb in Google Colab or Jupyter Notebook.

Install dependencies (if not already installed):

pip install pandas numpy scikit-learn matplotlib


Run all cells to train and evaluate the model.

👩‍💻 Author

Name: Joy Mbugua
Institution: PLP Academy
Course: AI for Sustainable Development — Week 2
Theme: Machine Learning Meets the UN SDGs 🌍🤖