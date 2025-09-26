# InsuraPredict Pro – AI-Powered Health Insurance Premium Calculator

InsuraPredict Pro is a Fortune 500-level, AI-powered web application for predicting health insurance premiums and providing advanced analytics, risk assessment, and market insights. Built with Streamlit, it offers a modern, interactive, and professional user experience.

## Features
- **Premium Calculator**: Predicts insurance premium based on age, gender, BMI, dependents, region, smoking status, and advanced risk factors.
- **Analytics Dashboard**: Visualizes premium trends, user history, and key statistics.
- **Market Insights**: Shows industry trends, premium factors, and future predictions.
- **Comprehensive Risk Assessment**: Calculates risk score and provides personalized recommendations.
- **Professional UI/UX**: Custom CSS, responsive layout, and interactive charts (Plotly).

## Project Structure
```
Advance/
  └── app.py                # Main Streamlit app (InsuraPredict Pro)
  └── requirements.txt      # Python dependencies
model.pkl                   # Trained ML model (required)
```

## Getting Started

### Prerequisites
- Python 3.8+
- Install dependencies:
  ```bash
  pip install -r requirements.txt
  ```
- Place `model.pkl` in the same directory as `app.py` (or update the path in the code).

### Running the App
```bash
cd Advance
streamlit run app.py
```

## Usage
1. Open the app in your browser (Streamlit will provide a local URL).
2. Use the sidebar to navigate between Premium Calculator, Analytics Dashboard, Market Insights, and Risk Assessment.
3. Enter your details and get instant premium predictions, analytics, and recommendations.

## Model
- The app loads a pre-trained model (`model.pkl`) for premium prediction.
- Model training is not included in this version; use your own or request the training notebook.

## License
© 2025 InsuraPredict Technologies. All rights reserved. For educational and demonstration purposes only.
