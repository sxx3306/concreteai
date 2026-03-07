# ConcreteAI – Cement Production Data Analysis & Anomaly Detection

ConcreteAI is a Python data analysis project that processes and visualizes cement production data while detecting anomalies using statistical and machine learning methods.

The goal of this project is to clean raw spreadsheet data, visualize production trends, and identify unusual patterns in cement production.

---

## Features

- Data preprocessing for messy spreadsheet datasets
- Visualization of cement production trends
- Statistical anomaly detection using **Z-Score**
- Machine learning predictions using **Ridge / Linear Regression**
- Multiple visualization tools for exploring the data

---

## Project Structure

```
ConcreteAI/
│
├── main.py # Entry point of the program
│
├── src/
│ ├── datapreprocessing.py # Cleans and prepares the dataset
│ ├── datavisual.py # Visualization and anomaly detection
│ └── model.py # Regression models
│
└── data/
└── costs3.xlsx # Cement production dataset
```

---

## Technologies Used

- Python
- Pandas
- NumPy
- Matplotlib
- Scikit-learn

---

## Data Processing

The preprocessing module:

- Cleans raw spreadsheet data
- Extracts production-related rows
- Converts time-series data into usable format
- Prepares the dataset for visualization and modeling

Example production label used:

```
Production / Monthly Tons of Cement
```

---

## Anomaly Detection

Two methods are implemented:

### Z-Score Method
Detects statistical outliers based on deviation from the mean.

```
z = (x - mean) / std
```

Values exceeding a threshold are considered anomalies.

---

### Regression Prediction

A regression model predicts expected production values.

Large deviations between **actual** and **predicted** values may indicate anomalies.

---

## Visualizations

The project includes several plots:

- Production trend line graphs
- Column plots
- Pie charts
- Anomaly visualizations

All visualizations are generated using **Matplotlib**.

---

## How to Run

1. Clone the repository

```bash
git clone https://github.com/yourusername/concreteai.git
```
2. Install dependencies
```
pip install pandas numpy matplotlib scikit-learn
```

3. Run the project
```
python main.py
```

Future Improvements

- Add interactive visualizations
- Support multiple datasets
- Improve anomaly detection models
- Add a GUI for selecting visualization methods
- Implement data storage and loading pipeline