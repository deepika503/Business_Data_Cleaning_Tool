import pandas as pd

def generate_report(df):
    print(" Generating report...")

    report = {}

    # Detect numeric column (sales/revenue)
    numeric_cols = df.select_dtypes(include='number').columns

    if len(numeric_cols) == 0:
        raise ValueError(" No numeric columns found for analysis")

    revenue_col = numeric_cols[0]   # pick first numeric column
    print(f" Using '{revenue_col}' for calculations")

    # 1. Basic Metrics
    report['Total Records'] = len(df)
    report['Total Revenue'] = df[revenue_col].sum()
    report['Average Revenue'] = df[revenue_col].mean()
    report['Min Revenue'] = df[revenue_col].min()
    report['Max Revenue'] = df[revenue_col].max()

    # 2. Grouped Analysis

    # Region-wise
    if 'region' in df.columns:
        region_sales = df.groupby('region')[revenue_col].sum().reset_index()
    else:
        region_sales = pd.DataFrame()

    # Sales Rep
    if 'sales_rep' in df.columns:
        rep_sales = df.groupby('sales_rep')[revenue_col].sum().reset_index()
    else:
        rep_sales = pd.DataFrame()

    # Sales Channel
    if 'sales_channel' in df.columns:
        channel_sales = df.groupby('sales_channel')[revenue_col].sum().reset_index()
    else:
        channel_sales = pd.DataFrame()

    print(" Report generated")

    return report, region_sales, rep_sales, channel_sales


def export_report(report, region_sales, rep_sales, channel_sales):
    print(" Exporting report...")

    summary_df = pd.DataFrame(list(report.items()), columns=['Metric', 'Value'])

    with pd.ExcelWriter("summary_report.xlsx") as writer:
        summary_df.to_excel(writer, sheet_name="Summary", index=False)
        region_sales.to_excel(writer, sheet_name="Region Sales", index=False)
        rep_sales.to_excel(writer, sheet_name="Sales Rep", index=False)
        channel_sales.to_excel(writer, sheet_name="Channel Sales", index=False)

    print(" Report exported successfully")