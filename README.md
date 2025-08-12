# Bank Loan Approval Predictor (Logistic Regression)

This web app predicts whether a person is likely to be approved for a personal loan based on a few financial and personal details. It uses a **Logistic Regression model** trained on a simplified bank loan dataset.

---

## Features Used

The model uses only 5 key inputs for prediction:
- **Age**
- **Annual Income**
- **Family Size**
- **Credit Card Average Spending (CCAvg)**
- **Education Level**
- 
---

## Tech Stack

- **Python 3**
- **Flask** 
- **HTML/CSS** 
- **scikit-learn** 
- **StandardScaler** 

![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Flask](https://img.shields.io/badge/Flask-000000?style=for-the-badge&logo=flask&logoColor=white)
![HTML](https://img.shields.io/badge/HTML5-E34F26?style=for-the-badge&logo=html5&logoColor=white)
![CSS](https://img.shields.io/badge/CSS3-1572B6?style=for-the-badge&logo=css3&logoColor=white)
![scikit-learn](https://img.shields.io/badge/scikit--learn-F7931E?style=for-the-badge&logo=scikit-learn&logoColor=white)
![Pandas](https://img.shields.io/badge/Pandas-150458?style=for-the-badge&logo=pandas&logoColor=white)
---

## Project Structure

```
bank-loan-predictor-app/
│
├── model.py 
├── bank_loan.csv 
├── scaler.pkl
├── model.pkl 
├── app.py 
│
├── templates/
│ └── index.html 
│
├── static/
│ └── style.css 
│
└── README.md
```

---

## Installation

### 1. Install Dependencies
```bash
pip install flask scikit-learn pandas numpy
```

### 2. Train the Model (if not already)
```bash
python model.py
```

### 3. Run the Flask App
```bash
python app.py
```

Then visit: [http://localhost:5000](http://localhost:5000)

---

## Sample UI

**Input**:

- Age: 35
- Income: 80
- Family: 2
- CCAvg: 2.5
- Education: Graduate (2)
<img width="688" height="601" alt="image" src="https://github.com/user-attachments/assets/75cc4d3b-b652-4a9e-90a6-59cb07fcadd5" />

**Output**:

<img width="688" height="601" alt="image" src="https://github.com/user-attachments/assets/ea15d739-9b75-4cf7-bd2b-d893cdc8aaec" />

---
