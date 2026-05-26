import pandas as pd


def clean_date_column(df: pd.DataFrame):
    df['date'] = pd.to_datetime(df['date'], format='mixed', errors='coerce')

    df = df.dropna(subset='date')
    
    df = df.sort_values(by='date')
    
    df = df.reset_index(drop=True)
    
    #df = df.set_index('date')

    return df


def clean_product_column(df: pd.DataFrame):
    df['product'] = df['product'].str.strip()
    
    df['product'] = df['product'].str.lower()
    
    df['product'] = df['product'].str.replace(r'[^a-zA-Z]', '', regex=True)
    
    df['product'] = df['product'].replace({
        'fone': 'phone',
        'laptp': 'laptop'
    })
    
    df['product'] = df['product'].fillna(df['product'].mode()[0])
    
    return df


def clean_price_column(df: pd.DataFrame):
    
    df['price'] = df['price'].str.replace('$', '')
    
    df['price'] = pd.to_numeric(df['price'], errors='coerce')
    
    df.loc[df['price'] < 0, 'price'] = pd.NA
    
    df['price'] = df['price'].fillna(df['price'].median())
    
    df['price'] = df['price'].astype(float)
    
    return df


def clean_quantity_column(df: pd.DataFrame):
    df['quantity'] = pd.to_numeric(df['quantity'], errors='coerce')
    
    df.loc[df['quantity'] <= 0, 'quantity'] = pd.NA
    
    df['quantity'] = df['quantity'].fillna(df['quantity'].median())
    
    df['quantity'] = df['quantity'].astype(int)
    
    return df


def generate_report(original_df: pd.DataFrame, cleaned_df: pd.DataFrame):
    report = f"""
DATA CLEANING REPROT
====================

Original Rows: {len(original_df)}
Cleaned Rows: {len(cleaned_df)}

Remove Rows: {len(original_df) - len(cleaned_df)}

Columns:
{cleaned_df.dtypes}

Missing Values:
{cleaned_df.isnull().sum()}

    """
    return report


def clean_data(path: str):
    original_df: pd.DataFrame = pd.read_csv(path, on_bad_lines='skip')
    df: pd.DataFrame = original_df.copy()
    
    df = clean_date_column(df)
    
    df = clean_product_column(df)
    
    df = clean_price_column(df)
    
    df = clean_quantity_column(df)
        
    df.to_csv("outputs/cleaned_data.csv", index=False)
    
    report = generate_report(original_df, df)
    
    with open("outputs/report.txt", "w", encoding="utf-8") as f:
        f.write(report)
    
    print(df)

df = clean_data("data/sales_dirty_data.csv")