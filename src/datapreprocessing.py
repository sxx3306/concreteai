import pandas as pd

def data_preprocessing():
    # Importing data
    ds = pd.read_excel('src/data/main/costs3.xlsx', sheet_name='CERRO AZUL', usecols='A:AE')

    # Dropping the first column (NaNs)
    ds = ds.drop(ds.columns[0], axis=1)
    
    # Renaming columns for further convenience
    rename_dict = {}
    for key in ds.keys():
        new_name = ds[key].iloc[3]
        rename_dict[key] = str(new_name).capitalize()

    ds = ds.rename(columns=rename_dict)

    ds = ds.dropna(how='all')
    ds = ds.reset_index(drop=True)

    # Dropping all totals from the dataset
    drop_list = ['Total Payroll Expenses', 'Total Administrative Expenses', 'Total Operating Expenses', 'Total Expenses', 'Payroll Expenses', 'Administrative Expenses', 'Operating Expenses']
    ds = ds[~ds['Description'].isin(drop_list)]

    # Remove every row after the first row whose Description contains "LIMESTONE"
    limestone_mask = ds['Description'].astype(str).str.contains('LIMESTONE', na=False)
    if limestone_mask.any():
        # position of first LIMESTONE row (0-based)
        first_pos = limestone_mask.to_numpy().nonzero()[0][0]
        ds = ds.iloc[: first_pos + 1].reset_index(drop=True)

    # Saving production for later
    production = ds[ds['Description'] == 'Production / Monthly Tons of Cement']
    production = production.dropna(axis=1)
    production = production.drop('Description', axis=1).T

    ds = ds[['Description', 'Entry for monthly cost']]
    ds = ds.fillna(0) # Fill Empty Spaces With 0s

    # Normalize Indexes and Column 
    ds = ds.set_index(ds['Description'])
    months_row = ds[ds['Description'] == 'Production volume/January to september'].T
    ds = ds.drop('Description', axis=1)
    ds.columns = months_row['Production volume/January to september'].to_list()[1:]
    ds = ds.T

    ds = ds.drop(['Production volume/January to september', 'Description', 0], axis=1) # Dropping used columns

    ds['Production / Monthly Tons of Cement'] = production[0].to_list() # Inserting production values back

    ds.to_excel('src/data/main/edited_data.xlsx') # Export to excel

if __name__ == '__main__':
    data_preprocessing()