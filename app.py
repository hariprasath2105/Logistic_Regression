from flask import Flask, render_template, request
import numpy as np
import pickle

app = Flask(__name__)

# Load model and scaler
model = pickle.load(open('model.pkl', 'rb'))
scaler = pickle.load(open('scaler.pkl', 'rb'))

@app.route('/', methods=['GET', 'POST'])
def index():
    prediction = None
    if request.method == 'POST':
        try:
            age = float(request.form['age'])
            income = float(request.form['income'])
            family = int(request.form['family'])
            ccavg = float(request.form['ccavg'])
            education = int(request.form['education'])

            data = np.array([[age, income, family, ccavg, education]])
            scaled_data = scaler.transform(data)
            pred = model.predict(scaled_data)[0]

            prediction = "Approved ✅" if pred == 1 else "Not Approved ❌"
        except:
            prediction = "Invalid input. Please enter valid numbers."

    return render_template('index.html', prediction=prediction)

if __name__ == '__main__':
    app.run(debug=True)
