import pandas as pd

def clean_data(df):
    print("🔄 Cleaning data...")

    # 1. Remove duplicates
    df = df.drop_duplicates()
    print("✅ Duplicates removed")

    # 2. Remove commas from object columns
    for col in df.columns:
        if df[col].dtype == 'object':
            df[col] = df[col].astype(str).str.replace(',', '')

    # 3. Convert numeric columns safely
    for col in df.columns:
        try:
            df[col] = pd.to_numeric(df[col], errors='coerce')
        except:
            pass

    # 4. Handle missing values
    for col in df.columns:
        if pd.api.types.is_numeric_dtype(df[col]):
            df[col] = df[col].fillna(df[col].mean())
        else:
            df[col] = df[col].fillna("Unknown")

    print("✅ Missing values handled")

    # 5. Convert Sale_Date column
    if 'Sale_Date' in df.columns:
        df['Sale_Date'] = pd.to_datetime(df['Sale_Date'], errors='coerce')
        print("✅ Date formatted")

    # 6. Clean text columns
    for col in df.select_dtypes(include='object'):
        df[col] = df[col].str.strip()

    print("✅ Text cleaned")

    # 7. Split Region_and_Sales_Rep safely (FINAL FIX)
    if 'Region_and_Sales_Rep' in df.columns:
        df['Region_and_Sales_Rep'] = df['Region_and_Sales_Rep'].astype(str)

        split_cols = df['Region_and_Sales_Rep'].str.split('-', n=1, expand=True)

        # Assign Region
        df['Region'] = split_cols[0]

        # Assign Sales_Rep safely
        if 1 in split_cols.columns:
            df['Sales_Rep'] = split_cols[1]
        else:
            df['Sales_Rep'] = "Unknown"

        print("✅ Region & Sales Rep split")

    # 8. Standardize column names
    df.columns = df.columns.str.strip().str.lower().str.replace(" ", "_")

    print("✅ Column names standardized")

    return df