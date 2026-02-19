import pandas as pd
import numpy as np
import matplotlib.pyplot as plt


def pie_plot(col, labels):
    plt.figure(figsize=[10,7])

    plt.pie(col, labels=labels, rotatelabels=False, textprops={'fontsize': 7})
    plt.show()


ds = pd.read_excel('src/data/main/edited_data.xlsx')

ds = ds.drop(ds.columns[0], axis=1)

first_col = ds.columns[0]
exclude = ['total fuel', 'total variable cost', 'total fixed costs', 'unit production cost / mt', 'production =', 'NaN']
exclude_normalized = [x.lower() for x in exclude]
col_normalized = ds[first_col].astype(str).str.strip().str.lower()
ds_no_totals = ds[~col_normalized.isin(exclude_normalized)]
ds_no_totals = ds_no_totals.drop(['Total', 'Total.1','Total.2'], axis=1)
ds_no_totals = ds_no_totals.drop(ds_no_totals.index[-2:])
print(ds_no_totals.columns)

pie_plot(ds_no_totals['Average unit production cost (cement in bag)'], ds_no_totals['Cement'])