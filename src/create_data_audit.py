import pandas as pd
df = pd.read_csv("data/oasis_longitudinal.csv")
print(f"""Shape of table: {df.shape}
Column Names: {df.columns.tolist()}""")
print("Visits vs. Unique patients:", f'{len(df)}', "Visits with", f'{df["Subject ID"].nunique()}', "Unique Patients")
print(f'''Distribution of visits per patient: 
{(df["Subject ID"].value_counts()).value_counts().sort_index()}''')
print(f'{df["Group"].value_counts(dropna=False)}')
missing_values=(df.isna().sum())
print(f"Missing Values:\n{missing_values[missing_values > 0]}")
print("Cross-Tabulation of Group vs CDR:")
print(pd.crosstab(df["Group"], df["CDR"]))