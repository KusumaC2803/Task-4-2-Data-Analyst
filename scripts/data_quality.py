import pandas as pd

INPUT_FILE = "data/applications.csv"
OUTPUT_FILE = "data/applications_clean.csv"

df = pd.read_csv(INPUT_FILE)

print("Original rows:", len(df))

# Remove exact duplicate rows
df = df.drop_duplicates()

# Check important columns
required_columns = [
    "Student_ID",
    "Applications_Submitted",
    "First_Round_Interviews",
    "Second_Round_Interviews",
    "Offer_Received"
]

print("\nMissing values in important columns:")
print(df[required_columns].isnull().sum())

# Check invalid negative values
numeric_columns = [
    "Applications_Submitted",
    "First_Round_Interviews",
    "Second_Round_Interviews",
    "Offer_Received"
]

for column in numeric_columns:
    invalid = (df[column] < 0).sum()
    print(f"{column} negative values:", invalid)

# Check funnel consistency
invalid_first_round = (
    df["First_Round_Interviews"] > df["Applications_Submitted"]
).sum()

invalid_second_round = (
    df["Second_Round_Interviews"] > df["First_Round_Interviews"]
).sum()

invalid_offer = (
    df["Offer_Received"] > df["Second_Round_Interviews"]
).sum()

print("\nFunnel consistency checks:")
print("First round > applications:", invalid_first_round)
print("Second round > first round:", invalid_second_round)
print("Offers > second round:", invalid_offer)

# Save cleaned data
df.to_csv(OUTPUT_FILE, index=False)

print("\nCleaned dataset saved to:", OUTPUT_FILE)
print("Final rows:", len(df))