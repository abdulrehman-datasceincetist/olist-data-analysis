# Olist-data-analysis
Data Cleaning &amp; Exploratory Data Analysis (EDA) on Olist E-commerce Dataset

This project performs Data Preprocessing, Cleaning, Data Merging, and Exploratory Data Analysis (EDA) on the Brazilian E-Commerce Olist Public Dataset.

## 📌 Features & Analyses Covered
1. **Data Cleaning Pipeline:** Handles missing values, type casting (datetime), and duplicate records across multiple relational datasets.
2. **Payment Type Analysis:** Identifies preferred payment options chosen by customers.
3. **Freight & Pricing Insights:** Evaluates shipping fees and tests correlation between product prices and freight charges.
4. **Geographic Distribution:** Highlights top states driving order volume.
5. **Rating & Pricing Correlation:** Visualizes boxplots to test if product prices influence review scores.

## 🛠️ Tech Stack
* Python
* Pandas & NumPy
* Seaborn & Matplotlib

## 🚀 How to Run

1. **Download the Dataset:** Download the original dataset from [Kaggle Brazilian E-Commerce Dataset](https://kaggle.com).
2. **Place CSV Files:** Extract the downloaded zip file and place all the Olist CSV datasets directly into the project root directory.
3. **Install Dependencies:** (Optional but recommended) Make sure you have Pandas, NumPy, Seaborn, and Matplotlib installed.
4. **Run the Analysis:** Execute the scripts in the following order to clean and analyze the data:
   ```bash
   python load_data.py
   python clean_data.py
   python merge_data.py
   python eda_analysis.py
   ```
