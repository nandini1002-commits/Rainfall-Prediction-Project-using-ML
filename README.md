Rainfall Prediction Project using ML 
�
� Project Overview 
This project predicts rainfall using various machine learning models. It takes weather-related input features and outputs 
whether it will rain and/or the expected rainfall amount. 
�
� Features 
• Data preprocessing and cleaning • Exploratory Data Analysis (EDA) 
• Multiple ML models: 
• Decision Tree 
• Random Forest 
• Linear Regression 
• KNN 
• SVM 
• Hyperparameter tuning using GridSearchCV 
• Model evaluation and comparison 
• Flask backend for prediction 
• Elegant cloud & rain-themed frontend UI 
• Login page with authentication 
�
�
 ️ Dataset Used 
• Location: Ramanagara, India 
• Period: 2014–2024 
• Source: NASA POWER API 
• Contains features such as temperature, humidity, wind speed, solar radiation, day, month, etc. 
�
� Project Structure 
project-folder/ 
│── static/            # CSS, JS, Images 
│── templates/         # HTML files 
│── model/             # Saved ML models (pickle files) 
│── app.py             # Flask backend 
│── preprocess.py      # Data cleaning script 
│── train_models.py    # Model training code 
│── requirements.txt   # Required Python libraries 
│── README.md          # Project documentation 
⚙
 ️ Technologies Used 
• Python 
• Flask 
• HTML, CSS, JS 
1 
• Scikit-learn 
• Pandas, NumPy, Matplotlib 
�
� How to Run the Project 
1. Clone the repo:  
2. Install dependencies:  
3. Run the Flask app:  
4. Open the app in your browser:  
2 
3 
4 
5 
Metric Decision 
Tree 
KNN  SVM 
Random 
Forest 
Accuracy 86% 
90%  
Precision 89% 
89% 90% 
91%  
Recall 
86% 89% 
90% 
87%  
F1-Score 89% 
80% 81% 
90%  
83% 85% 
6 
�
�
 ️ Demo Screenshots 
7 
8 
�
� Future Enhancements 
• Deploy on Render / AWS / Azure 
• Add LSTM deep learning model 
• Improve UI animations 
�
� Contribution 
Feel free to fork this repo and submit pull requests. 
9 
