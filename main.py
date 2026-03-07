from typing_extensions import ItemsView
from src.datapreprocessing import data_preprocessing
from src.datavisual import AnomalyDetection
from src.model import linear_regression

import pandas as pd

data_preprocessing()

ds = pd.read_excel('src/data/main/edited_data.xlsx')
ds.index = ds[ds.columns[0]]
ds = ds.drop(ds.columns[0], axis=1) 
ds = ds[:-1] # Removing totals for the year

detection = AnomalyDetection(ds.drop('Production / Monthly Tons of Cement', axis=1)) 

average_anomalies = detection.average()
sorted_average = sorted(average_anomalies.items(), key=lambda x: x[1], reverse=True)

z_score = detection.z_score(3)

anomalies = [
    {**item, "category": key}
    for key, values in z_score.items()
    for item in values
]

sorted_z = sorted(anomalies, key=lambda x: x["z_score"], reverse=True)

coeffs, _ = linear_regression()

print('-' * 100)
print('Top 5 Anomalies based on average method')

for i, item in enumerate(sorted_average):
    if i != 5:
        print(f'{item[0]} — {item[1][0][1]} — {item[1][0][0]}')
    else:
        break

print('-' * 100)
print(f'Top 5 z-score based anomalies')

for i, item in enumerate(sorted_z):
    if i != 5:
        print(f'{item['category']} — {item['index']} — {item['value']}, Z-Score: {item['z_score']}')
    else:
        break

print('-' * 100)
print('Coefficients of linear regression')
print(coeffs.sort_values())
print('-' * 100)