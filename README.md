# Soil-Health-Analysis-_-Crop-Recommendation-System
A machine learning-based web application that analyzes basic soil conditions using soil type, pH, water availability, and season to provide preliminary crop recommendations and soil-related suggestions.
🌱 Soil Health Analysis and Crop Recommendation System

📌 About the Project

The Soil Health Analysis and Crop Recommendation System is a web-based Community Service Project developed to help farmers understand basic soil conditions and make better crop-selection decisions.

The system analyzes important factors such as soil type, soil pH, water availability, and season. Based on these inputs, it provides preliminary crop recommendations, possible soil-related problems, and useful suggestions.

Our project focuses on supporting farmers in Kothuru Village, Eluru District, Andhra Pradesh.

🎯 Objectives

- To understand basic soil conditions.
- To analyze soil pH levels.
- To consider water availability and seasonal conditions.
- To provide preliminary crop recommendations.
- To identify possible soil-related problems.
- To provide useful suggestions through a simple website.

✨ Key Features

- User-friendly web interface.
- Soil type selection.
- Soil pH analysis.
- Water availability selection.
- Season-based analysis.
- Machine learning-based crop prediction.
- Soil-related warnings and suggestions.
- Simple and understandable result page.

🛠️ Technologies Used

Technology| Purpose
Python| Backend programming
Flask| Web application framework
HTML| Webpage structure
CSS| Website styling
JavaScript| Frontend interactions
Scikit-learn| Machine learning
Random Forest| Crop prediction algorithm
CSV| Dataset storage
Joblib| Saving and loading trained models

⚙️ How It Works

1. The farmer enters the soil details.
2. The system collects soil type, pH, water availability, and season.
3. The input data is processed.
4. The trained Random Forest model predicts a crop.
5. Rule-based conditions check soil-related warnings and suggestions.
6. The website displays the result.

📂 Project Structure

Soil-Health-Analysis/
│
├── app.py
├── train.py
├── dataset.csv
├── requirements.txt
├── README.md
│
├── templates/
│   ├── index.html
│   ├── soil_analysis.html
│   └── result.html
│
└── static/
    ├── css/
    ├── js/
    └── images/

Note: The folder structure above is an example. Update it to match your actual project files.

🚀 How to Run the Project

Step 1: Clone the Repository

git clone YOUR_GITHUB_REPOSITORY_URL

Step 2: Open the Project Folder

cd Soil-Health-Analysis

Step 3: Create a Virtual Environment

python -m venv venv

Step 4: Activate the Environment

For Windows:

venv\Scripts\activate

Step 5: Install Required Packages

pip install -r requirements.txt

Step 6: Train the Model

If the saved model files are not included:

python train.py

Step 7: Run the Application

python app.py

Step 8: Open in Browser

http://127.0.0.1:5000/

👩‍💻 Team Members

1. Katta Jahnavi – Team Leader
2. Yadlapali Jayachandra
3. Chabatula Akhila
4. Maredu Divya Sree

🙏 Project Mentor and HOD

Dr. G. Chamundeswari

🏫 Institution

Ramachandra College of Engineering, Eluru

📍 Project Location

Kothuru Village, Eluru District, Andhra Pradesh, India.

🔮 Future Enhancements

- Integration of real-time weather information.
- Addition of more crops and regional agricultural datasets.
- Support for laboratory soil nutrient values.
- Improved Telugu language support.
- More detailed farmer-specific recommendations.

⚠️ Limitations

- Recommendations depend on the quality and coverage of the dataset.
- Soil pH alone cannot determine complete soil fertility.
- Laboratory testing is required for accurate nutrient analysis.
- Crop recommendations are preliminary and should not replace expert agricultural advice.

📜 Conclusion

This project demonstrates how machine learning and web technologies can be used to support agriculture. It provides a simple platform for preliminary soil analysis and crop recommendations, helping farmers access useful soil-related information.

---

Developed as a Community Service Project by CSE Students. 🌱
