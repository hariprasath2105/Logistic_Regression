# 🏦 Bank Loan Approval Predictor (Logistic Regression + Flask)

This web app predicts whether a person is likely to be approved for a personal loan based on a few financial and personal details. It uses a **Logistic Regression model** trained on a simplified bank loan dataset.

---

## 📊 Features Used

The model uses only 5 key inputs for prediction:
- **Age**
- **Annual Income**
- **Family Size**
- **Credit Card Average Spending (CCAvg)**
- **Education Level**

These were selected based on correlation analysis and model performance.

---

## 🧠 Tech Stack

- **Python 3**
- **Flask** (Backend web framework)
- **HTML/CSS** (Frontend UI)
- **scikit-learn** (Machine Learning)
- **StandardScaler** (Data normalization)

---

## 📁 Project Structure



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

## 🔧 Installation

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

## 🖥️ Sample UI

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

## 🙋‍♂️ Author

**Hari Prasath S**  
[GitHub Profile](https://github.com/hariprasath2105)

---

## 📘 License

This project is open source and free to use.
