
import pandas as pd

# Student Performance Dataset
data = {
    "Student": ["A", "B", "C", "D", "E"],
    "Maths": [85, 72, 90, 65, 78],
    "Science": [88, 75, 92, 70, 80],
    "English": [82, 80, 85, 75, 79]
}

df = pd.DataFrame(data)

# Calculate Average Marks
df["Average"] = df[["Maths", "Science", "English"]].mean(axis=1)

# Display Student Performance
print("STUDENT PERFORMANCE ANALYSIS")
print(df)

# Find Top Performer
topper = df.loc[df["Average"].idxmax()]

print("\nTop Performer:", topper["Student"])
print("Average Marks:", round(topper["Average"], 2))

# Overall Class Average
print("\nClass Average:", round(df["Average"].mean(), 2))
