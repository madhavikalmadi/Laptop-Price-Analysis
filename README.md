
# 💻 Laptop Price Prediction Web App

## 📖 Overview
This project is a **data-driven machine learning web application** that predicts the price of a laptop based on various specifications such as **RAM size**, **storage capacity**, **screen resolution**, **CPU and GPU details**, and **brand**. It not only provides a backend-trained prediction model but also features an interactive **Flask frontend** that allows users to visually explore model results and insights.

The key objective is to understand which specifications most impact laptop pricing, analyze price variations across brands and configurations, and explore how well a machine learning model can generalize to **unseen or lesser-known brands** and **newly released models**.

---

## ✅ Features
- 🔍 **Real-time Price Prediction** – Predict laptop prices by inputting specifications through the trained ML model.
- 📈 **Feature Importance Visualization** – Shows which features influence price the most.
- 📊 **Brand Comparison Analytics** – Understand how pricing differs across various laptop brands.
- 📉 **Budget vs High-End Analysis** – Compares model accuracy across different market segments.
- 🧠 **Model Explanation Interface** – Answered questions about generalization, brand impact, and prediction accuracy.
- 🧪 **Image and Static File Testing** – `test_static.py` script ensures static assets load correctly.

---

## 🧰 Technologies Used

### ⚙️ Programming & Web
- **Python 3.8+**
- **Flask** – Micro web framework used to create the app interface
- **HTML + Jinja2** – Template rendering in Flask

### 🧪 Machine Learning
- **scikit-learn** – For building and training regression models
- **Jupyter Notebook** – For exploratory data analysis (EDA) and model development
- **Pickle** – To save and load the trained ML model (`laptop_price_prediction_model.pkl`)

### 📊 Data Handling & Visualization
- **pandas** – For reading, cleaning, and transforming the laptop dataset
- **NumPy** – For numerical computations
- **matplotlib & seaborn** – For plots and graphs used in static analysis

### 📝 Others
- **markdown** – To dynamically render tables from markdown format inside the HTML view

---

## 🚀 How to Run the Project

### 🛠 Prerequisites

Before running the project, ensure you have Python installed and install the required packages using:

```bash
pip install flask pandas numpy scikit-learn matplotlib seaborn markdown
```

---

### ▶️ Steps to Run Locally

1. **Download or clone** the repository.
2. Navigate to the project folder in your terminal.
3. Ensure the following files and folders exist:
   ```
   app.py
   test_static.py
   laptop.csv
   laptop_price_prediction_model.pkl
   ml.ipynb
   /templates/index.html
   /static/plots/*.png
   ```

4. **Run the main web application:**
   ```bash
   python app.py
   ```

5. Open your browser and go to:
   ```
   http://127.0.0.1:5000/
   ```

   You’ll see the rendered web interface with interactive question-answer sections and visualizations.

6. **To test static image loading:**
   ```bash
   python test_static.py
   ```
   Then visit `http://127.0.0.1:5000/test_image` to confirm if plots are correctly loading.

---

## 📸 Screenshots

> 🔝 *Top 10 Feature Importances*

![Top 10 Features](static/plots/top_10_feature_importances.png)

> 💡 *Price Distribution by Brand*

![Brand Boxplot](static/plots/price_distribution_by_brand_boxplot.png)

> 📊 *Model Performance on Lesser-Known Brands*

![Lesser Known RMSE](static/plots/rmse_comparison_lesser_known.png)

(*Add more screenshots as needed from `/static/plots/` folder*)

---

## 📌 Key Questions Answered by the App

- **Which features impact laptop prices the most?**
  - RAM, storage, resolution (PPI), CPU type, GPU brand, and laptop brand.

- **Can the model predict laptops from lesser-known brands?**
  - Yes, but with slightly lower accuracy than well-known brands.

- **Does brand influence pricing significantly?**
  - Yes, premium brands like Apple and MSI show much higher average prices.

- **What are the challenges of predicting prices?**
  - New feature combinations, dynamic market changes, and data limitations.

- **Can it predict newly launched laptops?**
  - It can generalize reasonably if features resemble known data, but novel tech limits accuracy.

---

## 🧠 Model & Data Pipeline Summary

- **Data Source:** `laptop.csv` – Cleaned dataset of laptop specifications and their prices.
- **Preprocessing:**
  - Feature engineering on resolution, RAM, storage, etc.
  - One-hot encoding for categorical values (`Brand`, `CPU`, `GPU`)
  - Handling missing and inconsistent values
- **Model:** Trained using regression (Linear/Random Forest/other, based on `ml.ipynb`)
- **Output:** Saved as `laptop_price_prediction_model.pkl` using `pickle`

---

## 👤 Author

**Madhavi K**  
🎓 MCA Student | 💼 Data Analyst Aspirant  
📍 Passionate about combining web development and machine learning for real-world solutions.  
🛠 This capstone project integrates both backend ML logic and frontend visualization.

---

## 📄 License

This project is intended for educational and academic purposes only. Commercial use is not permitted without prior written permission.

---
