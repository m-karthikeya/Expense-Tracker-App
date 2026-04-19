# Expense Tracker App using Data Science

##  Overview
A data-driven Expense Tracker built using Python to log, analyze, and visualize expenses.

---

##  Features
- Add expenses (date, category, amount, payment method)
- Store data in CSV
- Filter and view transactions
- Category-wise and monthly analysis
- Visualization using charts
- Combined image for sharing

---

##  Tech Stack
- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn
- Streamlit
- Pillow

---

##  Project Structure

```
Expense-Tracker-App/
│
├── data/
│   └── expenses.csv
│
├── images/
│   ├── category_pie.png
│   ├── monthly_trend.png
│   ├── final_combined.png
│   └── animation.gif
│
├── outputs/
│   ├── category_pie.png
│   ├── monthly_trend.png
│   └── final_combined.png
│
├── src/
│   ├── __init__.py
│   ├── data_generator.py
│   ├── data_cleaning.py
│   ├── analysis.py
│   ├── visualization.py
│   └── insights.py
│
├── dashboard.py
├── main.py
├── README.md
├── requirements.txt
└── .gitignore
```

---

##  Installation

### Clone repo
```
git clone <your_repo_link>
cd Expense-Tracker-App
```

### Create virtual environment
```
python -m venv venv
```

### Activate

**Windows**
```
venv\Scripts\activate
```

**Mac/Linux**
```
source venv/bin/activate
```

### Install dependencies
```
pip install -r requirements.txt
```

---

## ▶️ Run Project

### Run analysis script
```
python main.py
```

### Run dashboard
```
streamlit run dashboard.py
```

---

##  Outputs

- data/expenses.csv  
- outputs/category_pie.png  
- outputs/monthly_trend.png  
- outputs/final_combined.png  

---

##  Visuals

### Category Distribution
![Category](images/category_pie.png)

### Monthly Trend
![Trend](images/monthly_trend.png)

### Combined Output
![Combined](images/final_combined.png)

### Demo
![Demo](images/animation.gif)

---

##  Insights
- Total spending
- Top category
- Monthly trends

---

##  Future Improvements
- Income tracking
- Budget alerts
- Edit/delete entries
- Database integration

---

##  Conclusion
Transforms raw expense data into meaningful insights using data science.