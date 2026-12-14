# Customer Churn Prediction
1. Project Overview

Customer Churn Prediction is a Machine Learning project designed to predict whether a customer is likely to leave a telecommunications company.
Customer churn occurs when a customer stops using a company's services. Predicting churn can help businesses identify customers who may be at risk of leaving and develop strategies to improve customer retention.
This project uses the Telco Customer Churn dataset to analyse customer information and build a predictive model.

2. Project Objectives
The objectives of this project are to:
- Understand customer behaviour using data analysis.
- Identify customer characteristics associated with churn.
- Prepare and clean the dataset for Machine Learning.
- Build a model to predict customer churn.
- Evaluate the performance of the model.
- Compare different Machine Learning algorithms.
- Develop a practical application for making churn predictions.

3. Dataset Description
The dataset contains customer information from a telecommunications company.
It includes 21 columns covering:
- Customer demographic information.
- Services subscribed to by customers.
- Contract and payment information.
- Monthly and total charges.
- Customer churn status.
The target variable is Churn, which indicates whether a customer left the company.
- Yes – the customer churned.
- No – the customer did not churn.

4. Data Exploration
The dataset was explored using Pandas to understand its structure and contents.

The following activities were performed:
- Displayed the first five rows of the dataset.
- Checked the number of rows and columns.
- Examined column names and data types.
- Checked for missing values.
- Investigated the target variable.
The dataset contained 21 columns, and the initial missing-value check reported zero missing values.

5. Data Preparation
The dataset was prepared for Machine Learning by separating the input features from the target variable.

Categorical variables were converted into numerical representations using encoding techniques so that the Machine Learning algorithms could process them.
The dataset was divided into training and testing sets to evaluate model performance on data not used during training.

6. Machine Learning Models
Two Machine Learning algorithms were explored:
Logistic Regression
Logistic Regression was used as the initial classification model to predict whether customers would churn.
Random Forest Classifier
Random Forest was introduced as a second model for comparison. It uses multiple decision trees to make predictions.

7. Model Evaluation
The models were evaluated using several performance metrics:
- Accuracy
- Precision
- Recall
- F1-score
- Confusion matrix
The confusion matrix was used to examine correct and incorrect predictions, including customers who churned but were incorrectly predicted to stay.
The earlier Logistic Regression result showed an accuracy of approximately 73.8%.

8. Tools and Technologies
The project uses the following tools and libraries:
Tool	Purpose
Python	Programming language
Pandas	Data manipulation
NumPy	Numerical operations
Matplotlib	Data visualisation
Seaborn	Statistical visualisation
Scikit-learn	Machine Learning
Jupyter Notebook	Experimentation and analysis
VS Code	Project development
Streamlit	Interactive application

9. Expected Outcome
The expected outcome is a Machine Learning model capable of predicting customer churn based on customer information.
The project also aims to demonstrate how data analysis and Machine Learning can support business decisions related to customer retention.

10. Conclusion
This project provides practical experience in data exploration, data preparation, classification, model evaluation, and customer behaviour analysis.
It demonstrates how Machine Learning can be applied to a real-world business problem by identifying customers who may be at risk of leaving a telecommunications company.customer-churn-project
