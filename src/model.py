import pandas as pd
from sklearn.linear_model import Ridge
from sklearn.pipeline import make_pipeline
import numpy as np

def linear_regression():
    ds = pd.read_excel('src/data/main/edited_data.xlsx')
    ds_data = ds.drop(['Production / Monthly Tons of Cement', 'Unnamed: 0'], axis=1)
    ds_targets = ds['Production / Monthly Tons of Cement']

    for col in ds_data.columns:
        ds_data[col] = pd.to_numeric(ds_data[col], errors='coerce')

    model = make_pipeline(
        Ridge(alpha=10.0)
    )

    train_log = np.log1p(ds_data)
    y_log = np.log1p(ds_targets)

    model.fit(train_log, y_log)

    ridge = model.named_steps['ridge']
    coeffs = pd.Series(ridge.coef_, index=ds_data.columns)

    return coeffs, model

if __name__ == '__main__':
    coeffs, model = linear_regression()
    print(coeffs)
    print(model)