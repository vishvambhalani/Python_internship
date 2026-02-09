import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# 1. Load CSV file
df = pd.read_csv(r"F:\\Qskill-internship\\s_data.csv")
print("First 5 Records:")
print(df.head())

# 2. Basic Data Analysis
print("\nDataset Info:")
print(df.info())

print("\nStatistical Summary:")
print(df.describe())

# 3. Average of Marks
average_marks = df["Marks"].mean()
print("\nAverage Marks:", average_marks)

# 4. Bar Chart – Average Marks per Subject
subject_avg = df.groupby("Subject")["Marks"].mean()

plt.figure()
plt.bar(subject_avg.index, subject_avg.values)
plt.xlabel("Subject")
plt.ylabel("Average Marks")
plt.title("Average Marks per Subject")
plt.show()

# 5. Scatter Plot – Study Hours vs Marks
plt.figure()
plt.scatter(df["StudyHours"], df["Marks"])
plt.xlabel("Study Hours")
plt.ylabel("Marks")
plt.title("Study Hours vs Marks")
plt.show()

# 6. Heatmap – Correlation
correlation = df[["StudyHours", "Marks"]].corr()

plt.figure()
sns.heatmap(correlation, annot=True)
plt.title("Correlation Heatmap")
plt.show()