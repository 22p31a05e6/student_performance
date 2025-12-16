import pandas as pd
import matplotlib.pyplot as plt

# Load dataset
df = pd.read_csv("student_performance.csv")

print("First 5 rows:")
print(df.head())

print("\nDataset Info:")
print(df.info())

print("\nMissing Values:")
print(df.isnull().sum())

# Average scores
avg_scores = df[['math score', 'reading score', 'writing score']].mean()
print("\nAverage Scores:")
print(avg_scores)

# Gender-wise performance
gender_avg = df.groupby('gender')[['math score', 'reading score', 'writing score']].mean()
print("\nGender-wise Average Scores:")
print(gender_avg)

# Correlation
correlation = df[['math score', 'reading score', 'writing score']].corr()
print("\nCorrelation Matrix:")
print(correlation)

# Plot average scores
avg_scores.plot(kind='bar')
plt.title("Average Student Scores")
plt.ylabel("Score")
plt.xlabel("Subjects")
plt.tight_layout()
plt.show()

# Gender comparison plot
gender_avg.plot(kind='bar')
plt.title("Gender-wise Performance Comparison")
plt.ylabel("Score")
plt.xlabel("Gender")
plt.tight_layout()
plt.show()
