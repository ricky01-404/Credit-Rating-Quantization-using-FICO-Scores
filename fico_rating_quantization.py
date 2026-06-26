# ==========================================================
# TASK 4 - CREDIT RATING QUANTIZATION
# JPMorgan Chase Quantitative Research Virtual Experience
# ==========================================================

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

# ----------------------------------------------------------
# LOAD DATASET
# ----------------------------------------------------------

df = pd.read_csv("Task 3 and 4_Loan_Data.csv")

print("=" * 70)
print("CUSTOMER LOAN DATASET")
print("=" * 70)

# ----------------------------------------------------------
# BASIC INFORMATION
# ----------------------------------------------------------

print("\nFirst Five Rows")
print(df.head())

print("\nDataset Shape")
print(df.shape)

print("\nColumns")
print(df.columns.tolist())

print("\nData Types")
print(df.dtypes)

print("\nMissing Values")
print(df.isnull().sum())

print("\nSummary Statistics")
print(df.describe())

# ----------------------------------------------------------
# FICO SCORE ANALYSIS
# ----------------------------------------------------------

print("\n" + "=" * 70)
print("FICO SCORE ANALYSIS")
print("=" * 70)

print(f"Minimum FICO Score : {df['fico_score'].min()}")

print(f"Maximum FICO Score : {df['fico_score'].max()}")

print(f"Average FICO Score : {df['fico_score'].mean():.2f}")

# ----------------------------------------------------------
# DEFAULT DISTRIBUTION
# ----------------------------------------------------------

print("\nDefault Distribution")

print(df["default"].value_counts())

print("\nDefault Percentage")

print(df["default"].value_counts(normalize=True) * 100)

# ----------------------------------------------------------
# VISUALIZE FICO SCORES
# ----------------------------------------------------------

plt.figure(figsize=(10,6))

plt.hist(
    df["fico_score"],
    bins=25,
    color="royalblue",
    edgecolor="black"
)

plt.title("Distribution of FICO Scores")

plt.xlabel("FICO Score")

plt.ylabel("Number of Customers")

plt.grid(alpha=0.3)

plt.tight_layout()

plt.show()
# ==========================================================
# FICO SCORE QUANTIZATION
# ==========================================================

# Number of rating buckets
NUM_BUCKETS = 10

print("\n" + "=" * 70)
print("CREATING FICO RATING BUCKETS")
print("=" * 70)

# ----------------------------------------------------------
# CREATE QUANTILE BUCKETS
# ----------------------------------------------------------

df["Rating"] = pd.qcut(
    df["fico_score"],
    q=NUM_BUCKETS,
    labels=False,
    duplicates="drop"
)

# Convert to Rating 1 = Best
df["Rating"] = NUM_BUCKETS - df["Rating"]

print("\nFirst Five Ratings")

print(
    df[
        ["fico_score", "Rating"]
    ].head(10)
)

# ----------------------------------------------------------
# BUILD RATING MAP
# ----------------------------------------------------------

rating_map = (
    df.groupby("Rating")
      .agg(
          Min_FICO=("fico_score", "min"),
          Max_FICO=("fico_score", "max"),
          Customers=("fico_score", "count")
      )
      .sort_index()
)

print("\n")
print("=" * 70)
print("RATING MAP")
print("=" * 70)

print(rating_map)

# ----------------------------------------------------------
# VISUALIZATION
# ----------------------------------------------------------

plt.figure(figsize=(10,6))

plt.bar(
    rating_map.index.astype(str),
    rating_map["Customers"]
)

plt.title("Customers per Rating Bucket")

plt.xlabel("Rating")

plt.ylabel("Number of Customers")

plt.grid(alpha=0.3)

plt.tight_layout()

plt.show()
# ==========================================================
# PROBABILITY OF DEFAULT (PD) PER RATING
# ==========================================================

print("\n" + "=" * 70)
print("PROBABILITY OF DEFAULT BY RATING")
print("=" * 70)

rating_summary = (
    df.groupby("Rating")
      .agg(
          Min_FICO=("fico_score", "min"),
          Max_FICO=("fico_score", "max"),
          Customers=("default", "count"),
          Defaults=("default", "sum")
      )
)

# Calculate PD
rating_summary["PD"] = (
    rating_summary["Defaults"]
    / rating_summary["Customers"]
)

# Convert to Percentage
rating_summary["PD (%)"] = (
    rating_summary["PD"] * 100
).round(2)

print(rating_summary)

# ==========================================================
# VISUALIZE PD
# ==========================================================

plt.figure(figsize=(10,6))

plt.plot(
    rating_summary.index,
    rating_summary["PD (%)"],
    marker="o",
    linewidth=2,
    color="red"
)

plt.title("Probability of Default by Rating")

plt.xlabel("Rating (1 = Best Credit)")

plt.ylabel("Probability of Default (%)")

plt.grid(True)

plt.tight_layout()

plt.show()
# ==========================================================
# CREATE RATING LOOKUP TABLE
# ==========================================================

rating_lookup = []

for rating, row in rating_summary.iterrows():

    rating_lookup.append({

        "Rating": int(rating),

        "Min_FICO": int(row["Min_FICO"]),

        "Max_FICO": int(row["Max_FICO"]),

        "PD": row["PD"]

    })


# ==========================================================
# PREDICT RATING FUNCTION
# ==========================================================

def predict_rating(fico_score):
    """
    Predict the credit rating and probability of default
    for any FICO score.
    """

    for bucket in rating_lookup:

        if bucket["Min_FICO"] <= fico_score <= bucket["Max_FICO"]:

            return {

                "Rating": bucket["Rating"],

                "Probability_of_Default": round(
                    bucket["PD"], 4
                )

            }

    return None
# ==========================================================
# TEST CASES
# ==========================================================

print("\n" + "=" * 70)
print("RATING PREDICTIONS")
print("=" * 70)

test_scores = [

    520,

    610,

    670,

    710,

    760,

    820

]

for score in test_scores:

    result = predict_rating(score)

    if result:

        print(

            f"FICO : {score}"

            f" | Rating : {result['Rating']}"

            f" | PD : {result['Probability_of_Default']:.2%}"

        )
        # ==========================================================
# FINAL RATING TABLE
# ==========================================================

print("\n" + "=" * 80)
print("FINAL CREDIT RATING MAP")
print("=" * 80)

final_rating_table = rating_summary.copy()

# Reset index
final_rating_table.reset_index(inplace=True)

# Rename columns
final_rating_table.rename(columns={
    "Min_FICO": "Minimum FICO",
    "Max_FICO": "Maximum FICO",
    "Customers": "Customers",
    "Defaults": "Defaults",
    "PD (%)": "Probability of Default (%)"
}, inplace=True)

print(final_rating_table)

# ==========================================================
# EXPORT RATING MAP
# ==========================================================

final_rating_table.to_csv(
    "fico_rating_map.csv",
    index=False
)

print("\nRating map exported successfully!")

print("File Saved As : fico_rating_map.csv")

# ==========================================================
# SUMMARY
# ==========================================================

print("\n" + "=" * 80)
print("SUMMARY")
print("=" * 80)

print(f"Total Customers : {len(df)}")

print(f"Number of Ratings : {NUM_BUCKETS}")

print(f"Minimum FICO : {df['fico_score'].min()}")

print(f"Maximum FICO : {df['fico_score'].max()}")

print("\nTask 4 Completed Successfully!")
