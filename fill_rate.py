import pandas as pd

# Read CSV file
df = pd.read_csv(
    "unique_latest500.csv",
    dtype=str,
    on_bad_lines="skip"
)

# Total records
total_rows = len(df)

print("Total Rows:", total_rows)
print()

# Check every column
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

    print(column, ":", fill_rate, "%")