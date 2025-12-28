import pandas as pd

def cast_datetime(data: pd.DataFrame, columns: str) -> pd.DataFrame:

    print(f'{columns} data type before: {data[columns].dtype}')
    print('\nCast data type to datetime64. . .')

    data[columns] = pd.to_datetime(data[columns], dayfirst=True)
    print(f'{columns} data type after casting: {data[columns].dtype}')
    
    return data