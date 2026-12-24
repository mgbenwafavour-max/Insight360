# Insight360

A cross industry data analysis project that explores data across different industries and turns it into useful insights.

## Project Overview

Insight360 is a data analysis project designed to explore data from different industries, including business, finance, healthcare, and technology.

The project uses python to clean, analyse, and visualise data, helping to identify patterns, understand trends, and generate useful insights.

The current version uses a sample company dataset to explore revenue performance, employee distribution, and differences across industries.

## Project Objectives 

Insight360 aims to:

1. Understand business performance and identify important trends.
2. Explore financial data, including revenue, expenses, and spending patterns.
3. Examine healthcare to uncover useful health trends.
4. Analyse technology data to understand users behaviour and performance.
5. Use python to clean, analyse, and visualise data from different industries.
6. Turn raw data into clear findings that can support better decisions.

## Technologies Used

- Python
- Pandas
- Numpy
- Matplotlib
- Seaborn
- Scikit-learn
- Jupiter Notebook

## Project Structure
```
data-science-portfolio/
│
├── data/
│   └── sample.csv
│
├── docs/
├── notebooks/
├── reports/
│
├── src/
│   ├── data_analysis.py
│   ├── data_cleaning.py
│   ├── data_loader.py
│   ├── data_visualization.py
│   ├── main.py
│   └── test_setup.py
│
├── visuals/
├── .gitignore
├── README.md
└── requirements.txt

## Current Analysis

Insight currently analyzes a sample company dataset containing revenue, employees numbers and industry information.

Analysis covers:

1. Loading data from a CSV file.
2. Cleaning the dataset by removing duplicates and missing values.
3. Calculating total revenue , average revenue , highest revenue, average number of employees.
4. Creating bar chart to compare company revenue.
5. Creatng a scatter plot to explore the relationship between employee numbers and revenue  across industries.

## How to Run

Follow these steps to run insight360 on your computer.

1. **Step 1: Clone the repository**
```bash
git clone <your-github-repository-url>
```

2. **Step 2: Navigate the project folder**
```bash
cd data-science-portfolio
```

3. **Step 3: Create a Virtual environment**
```bash
python -m venv .venv
```

4. **Step 4: Activate the virtual environment**

For Window PowerShell

```powershell
.venv\Scripts\Activate.ps1
```

5. **Step 5: Install the libraries**

```bash 
pip install -r requirements.txt
```

6. **Step 6: Run the project**

```bash
python src/main.py
```

## Project Status

Insight360 is currently in its initial development stage. The first phase focuses on cleaning analysing, and visualising sample company data using python.

Future updates will expand the project to cover finance, healthcare, and technology datasets.

## Future Improvements

1. Add datasets from finance, healthcare, and technology.
2. Expand the analysis with more staistical techniques.
3. Build more interactive data visualizations.
4. Develop machine learning models where appropriate.
5. Present findings through clear reports and dashboards.
