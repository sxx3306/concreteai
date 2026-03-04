import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from nn import main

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
    def __init__(self, data, model):
        self.data = data
        self.model = model

    def average(self) -> dict: # Anomalies based on average per row
        average = self.data.mean(axis=0)

        print(average)
        avg = {}

        for key in self.data.keys():
            for value in self.data[key]:
                if value > average[key]:
                    if key not in avg:
                        avg[key] = []
                    avg[key].append(value)

        return avg
        
    def z_score(self) -> dict: # Z-Score based anomaly detection
        z_scores = {}

        return z_scores

if __name__ == '__main__':
    ds = pd.read_excel('src/data/main/edited_data.xlsx')

    print(ds.head())