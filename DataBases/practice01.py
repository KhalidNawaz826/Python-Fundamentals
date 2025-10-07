import pandas as pd

# Load the Excel file
df = pd.read_excel("march.xlsx")

# Remove duplicates from "Contact No" column (keeping the first occurrence)
df_unique = df.drop_duplicates(subset=["Contact No"], keep="first")

# Save the cleaned data back to Excel
df_unique.to_excel("cleaned_file.xlsx", index=False)

print("Duplicate contact numbers removed and saved to 'cleaned_file.xlsx'")
