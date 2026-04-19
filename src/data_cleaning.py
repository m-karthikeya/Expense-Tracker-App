#data_cleaning
import pandas as pd

def clean_data(df):
    # Convert Date column
    df['Date'] = pd.to_datetime(df['Date'])

    # Remove duplicates
    df = df.drop_duplicates()

    # Remove negative or zero values
    df = df[df['Amount'] > 0]

    # Reset index
    df.reset_index(drop=True, inplace=True)

    return df