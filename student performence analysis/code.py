import pandas as pd

# Read CSV file
df = pd.read_csv("student performence/student performence.csv")

print("📌 Student Data:")
print(df)

# Calculate Total Marks
df["Total"] = df["Maths"] + df["Science"] + df["English"]

# Calculate Average Marks
df["Average"] = df["Total"] / 3

# Grade Calculation
def grade(avg):
    if avg >= 90:
        return "A"
    elif avg >= 75:
        return "B"
    elif avg >= 60:
        return "C"
    else:
        return "Fail"

df["Grade"] = df["Average"].apply(grade)

print("\n📊 Student Performance:")
print(df)

# Topper
topper = df.loc[df["Total"].idxmax()]
print("\n🏆 Topper Details:")
print(topper)

# Subject-wise Average
print("\n📘 Subject-wise Average Marks:")
print(df[["Maths", "Science", "English"]].mean())

# Students who failed
failed_students = df[df["Grade"] == "Fail"]
print("\n❌ Failed Students:")
print(failed_students)
