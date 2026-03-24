from data_loader import load_data
from cleaning_rules import clean_data
from reporting import generate_report, export_report

def main():
    print(" Starting Data Cleaning & Reporting Tool...\n")

    # STEP 1: Load Data
    file_path = r"c:\Users\ACER\Downloads\archive (1)\sales_data.csv"   # your dataset file
    df = load_data(file_path)

    if df is None:
        print(" Exiting due to error in loading data")
        return

    print("\n Raw Data Preview:")
    print(df.head())

    # STEP 2: Clean Data
    cleaned_df = clean_data(df)

    print("\n Cleaned Data Preview:")
    print(cleaned_df.head())

    # STEP 3: Save Cleaned Data
    cleaned_df.to_csv("cleaned_data.csv", index=False)
    print(" Cleaned data saved as cleaned_data.csv")

    # STEP 4: Generate Report
    report, region_sales, rep_sales, channel_sales = generate_report(cleaned_df)

    # STEP 5: Export Report
    export_report(report, region_sales, rep_sales, channel_sales)

    print("\n Project Completed Successfully!")

if __name__ == "__main__":
    main()