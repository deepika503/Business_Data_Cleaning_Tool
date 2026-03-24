import pandas as pd

def load_data(file_path):
    try:
        if file_path.endswith('.csv'):
            df = pd.read_csv(file_path)
        elif file_path.endswith('.xlsx'):
            df = pd.read_excel(file_path)
        else:
            raise ValueError("Unsupported file format")

        print(" Data loaded successfully")
        return df

    except FileNotFoundError:
        print(" File not found")
    except Exception as e:
        print(f" Error: {e}")