import pandas as pd

# Read file
df = pd.read_csv(
    "GWBARMLS2026-06-26T07-13-48_2026-06-26T07-18-11 (1).csv",
    dtype=str,
    on_bad_lines="skip"
)

total_rows = len(df)

results = []

for column in df.columns:

    filled_rows = (
        df[column]
        .fillna("")
        .astype(str)
        .str.strip()
        .ne("")
        .sum()
    )

    fill_rate = round(
        (filled_rows / total_rows) * 100,
        2
    )

    results.append({
        "Column_Name": column,
        "Total_Rows": total_rows,
        "Filled_Rows": filled_rows,
        "Fill_Rate_%": fill_rate
    })

profile_df = pd.DataFrame(results)

# Sort by lowest fill rate first
profile_df = profile_df.sort_values(
    by="Fill_Rate_%",
    ascending=True
)

# Ensure terminal displays all 323 rows
pd.set_option('display.max_rows', None)

print(profile_df)

# Saved to CSV instead of Excel
profile_df.to_csv(
    "Data_Profile_Report.csv",
    index=False
)