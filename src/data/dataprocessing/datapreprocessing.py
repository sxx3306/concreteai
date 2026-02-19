import pandas as pd
import googletrans
import asyncio

async def translate(translator, phrase):
    from_lang = 'es'
    to_lang = 'en'
    result = await translator.translate(phrase, src=from_lang, dest=to_lang)
    return result.text

async def main():
    ds = pd.read_excel('src/data/main/costs1.xlsx')
    trans = googletrans.Translator()
    rename_dict = {}
    for key in ds.keys():
        new_name = ds[key].iloc[1]
        rename_dict[key] = await translate(trans, str(new_name).capitalize())

    print('Column name translation finished.')

    ds = ds.rename(columns=rename_dict)

    ds = ds.drop([0, 1])
    ds = ds.dropna(axis=1, how='all')
    ds = ds.dropna(axis=0, how='all')
    ds = ds.drop(ds.index[54:60])
    ds = ds.reset_index(drop=True)


    col0 = ds[ds.columns[0]]
    translated = []
    for item in col0:
        translated.append(await translate(trans, str(item).lower()))
    ds[ds.columns[0]] = translated

    print('Items translation finished.')

    ds = ds.fillna(0)

    ds.to_excel('src/data/main/edited_data.xlsx')


if __name__ == '__main__':
    asyncio.run(main())