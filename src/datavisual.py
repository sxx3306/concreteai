import pandas as pd
import matplotlib.pyplot as plt
import numpy as np
from src.model import linear_regression

class DataVisualize:
    def __init__(self) -> None:
        pass
    
    def pie_plot(self, col, labels): # Pie Plots
        plt.figure(figsize=[10,7])

        plt.pie(col, labels=labels, rotatelabels=False, textprops={'fontsize': 7})
        plt.show()

    def column_plot(self, cols, labels): # 
        plt.figure(figsize=[10, 7])
        plt.bar(labels, cols, align='center')
        plt.xticks(rotation=45, ha='right')
        plt.tight_layout()
        plt.show()

class AnomalyDetection:
    def __init__(self, data):
        self.data = data

    def average(self) -> dict: # Anomalies based on average per row
        average = self.data.mean(axis=0)

        avg = {}

        for key in self.data.keys():
            for idx, value in self.data[key].items():
                if value > average[key] * 1.5:
                    if key not in avg:
                        avg[key] = []
                    avg[key].append((
                        value,
                        idx
                    ))

        return avg

    def pred(self, y, threshold=2.0) -> dict: # Predicion based detection

        anomalies = {}

        coeffs, model = linear_regression()

        X = np.log1p(self.data)
        y_log = np.log1p(y)

        model.fit(X, y_log)

        prediction_log = model.predict(X)
        prediction = np.expm1(prediction_log)

        residuals = y - prediction
        std = np.std(residuals)

        for i, value in enumerate(residuals):
            if abs(value) > threshold * std:
                anomalies[i] = {
                    "actual": y.iloc[i],
                    "predicted": prediction[i],
                    "residual": value
                }

        return anomalies

    def z_score(self, threshold=3) -> dict: # Z-Score based detection

        z_scores = {}

        for col in self.data.columns:

            mean = self.data[col].mean()
            std = self.data[col].std()

            for i, value in enumerate(self.data[col]):

                z = (value - mean) / std

                if abs(z) > threshold:
                    if col not in z_scores:
                        z_scores[col] = []

                    z_scores[col].append({
                        "index": self.data.index[i],
                        "value": value,
                        "z_score": z
                    })

        return z_scores

if __name__ == '__main__':
    ds = pd.read_excel('src/data/main/edited_data.xlsx')
    ds.index = ds[ds.columns[0]]
    ds = ds.drop(ds.columns[0], axis=1)

    detection = AnomalyDetection(ds.drop('Production / Monthly Tons of Cement', axis=1))

    print(detection.z_score(3))