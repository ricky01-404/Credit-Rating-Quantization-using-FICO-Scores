
# 📊 Credit Rating Quantization using FICO Scores

A Python-based credit rating quantization system developed as part of the **JPMorgan Chase & Co. Quantitative Research Virtual Experience Program**.

This project automatically generates credit rating buckets from customer FICO scores using quantization techniques and estimates the **Probability of Default (PD)** for each rating group.

---

# 📌 Project Overview

Financial institutions often convert continuous credit scores into discrete internal credit ratings. This process, known as **quantization**, simplifies risk assessment while preserving meaningful differences in borrower credit quality.

The objective of this project is to create an automated rating system that:

- Groups borrowers into credit rating buckets
- Calculates the Probability of Default (PD) for each bucket
- Generates a reusable rating map for future datasets

---

# 🚀 Features

- Load customer loan dataset
- Analyze FICO score distribution
- Automatic FICO score quantization
- Generate internal credit ratings
- Calculate Probability of Default (PD)
- Predict rating for new FICO scores
- Export rating map as CSV
- Visualize customer distribution and default risk

---

# 📂 Project Structure

```text
Credit_Rating_Quantization/
│
├── fico_rating_quantization.py
├── Task 3 and 4_Loan_Data.csv
├── fico_rating_map.csv
├── requirements.txt
└── README.md
```

---

# 🛠 Technologies Used

- Python
- Pandas
- NumPy
- Matplotlib
- Scikit-learn

---

# 📊 Dataset

The project uses the **Customer Loan Data** provided as part of the JPMorgan Chase Quantitative Research Virtual Experience.

Dataset contains:

- Customer ID
- Credit Lines Outstanding
- Loan Amount Outstanding
- Total Debt Outstanding
- Income
- Years Employed
- FICO Score
- Default Status

---

# ⚙ Workflow

### Step 1

Load the customer loan dataset.

### Step 2

Analyze FICO score distribution.

### Step 3

Automatically divide FICO scores into rating buckets using quantile-based quantization.

### Step 4

Generate an internal credit rating for every borrower.

### Step 5

Calculate the Probability of Default (PD) for every rating bucket.

### Step 6

Predict the rating and PD for new borrowers using their FICO score.

### Step 7

Export the final rating map for future use.

---

# 📈 Example Rating Map

| Rating | FICO Range | Customers | PD (%) |
| ------ | ---------- | --------- | ------ |
| 1      | 790 – 850 | 1000      | 0.5    |
| 2      | 760 – 789 | 1000      | 1.4    |
| 3      | 730 – 759 | 1000      | 3.1    |
| 4      | 700 – 729 | 1000      | 5.7    |
| ...    | ...        | ...       | ...    |
| 10     | 408 – 589 | 1000      | 42.3   |

---

# ▶ Installation

Install the required libraries.

```bash
pip install -r requirements.txt
```

---

# ▶ Run the Project

```bash
python fico_rating_quantization.py
```

---

# 📄 Output

The program generates:

- Dataset summary
- FICO score analysis
- Customer distribution
- Rating buckets
- Probability of Default per rating
- Rating predictions for sample customers
- Exported rating map (`fico_rating_map.csv`)

---

# 📚 Quantization Method

This implementation uses **quantile-based discretization**, which automatically creates rating buckets containing approximately the same number of borrowers.

### Why this approach?

- Works well for future datasets
- Automatically adapts to changing data distributions
- Produces balanced rating buckets
- Easy to interpret and maintain

---

# 📊 Learning Outcomes

This project demonstrates:

- Credit Risk Analytics
- FICO Score Quantization
- Probability of Default (PD)
- Credit Rating Systems
- Data Analysis with Python
- Financial Risk Modeling

---

# 🔮 Future Improvements

- Dynamic Programming for Optimal Bucket Boundaries
- Maximum Log-Likelihood Optimization
- Mean Squared Error Optimization
- Weight of Evidence (WoE) Encoding
- Information Value (IV) Analysis
- Interactive Dashboard
- Automated Model Validation

---

# 👨‍💻 Author

**Rithvikesh**

Developed as part of the **JPMorgan Chase & Co. Quantitative Research Virtual Experience Program**.

---

# 📄 License

This project is intended for educational and portfolio purposes.
