import pandas as pd

# Load HR dataset
df = pd.read_csv("HR_Employee.csv")

# Display first 5 rows
print(df.head())

# Dataset overview
print("\nDataset Shape:")
print(df.shape)

print("\nColumn Names:")
print(df.columns.tolist())

print("\nMissing Values:")
print(df.isnull().sum())

# Employee Attrition Analysis
print("\nAttrition Count:")
print(df['Attrition'].value_counts())

print("\nAttrition Percentage:")
print(df['Attrition'].value_counts(normalize=True) * 100)

# Attrition by Department
print("\nAttrition by Department:")
print(pd.crosstab(df['Department'], df['Attrition']))

# Attrition by Gender
print("\nAttrition by Gender:")
print(pd.crosstab(df['Gender'], df['Attrition']))

# Attrition by Age Group
df['AgeGroup'] = pd.cut(
    df['Age'],
    bins=[17, 25, 35, 45, 55, 65],
    labels=['18-25', '26-35', '36-45', '46-55', '56-65']
)

print("\nAttrition by Age Group:")
print(pd.crosstab(df['AgeGroup'], df['Attrition']))

# Attrition by Overtime
print("\nAttrition by Overtime:")
print(pd.crosstab(df['OverTime'], df['Attrition']))

# Attrition by Job Role
print("\nAttrition by Job Role:")
print(pd.crosstab(df['JobRole'], df['Attrition']))

# Attrition by Job Satisfaction
print("\nAttrition by Job Satisfaction:")
print(pd.crosstab(df['JobSatisfaction'], df['Attrition']))

# Monthly Income and Attrition
print("\nMonthly Income by Attrition:")
print(df.groupby('Attrition')['MonthlyIncome'].mean())

import matplotlib.pyplot as plt
import seaborn as sns

# Employee Attrition Visualization

attrition_counts = df['Attrition'].value_counts()

plt.figure(figsize=(7, 5))

plt.pie(
    attrition_counts,
    labels=attrition_counts.index,
    autopct='%1.1f%%',
    startangle=90
)

plt.title('Employee Attrition Distribution')
plt.show()

# Attrition Rate by Department
department_attrition = pd.crosstab(
    df['Department'],
    df['Attrition'],
    normalize='index'
) * 100

plt.figure(figsize=(8, 5))

sns.barplot(
    x=department_attrition.index,
    y=department_attrition['Yes']
)

plt.title('Attrition Rate by Department')
plt.xlabel('Department')
plt.ylabel('Attrition Rate (%)')
plt.tight_layout()
plt.show()

# Attrition Rate by Gender

gender_attrition = pd.crosstab(
    df['Gender'],
    df['Attrition'],
    normalize='index'
) * 100

plt.figure(figsize=(7, 5))

sns.barplot(
    x=gender_attrition.index,
    y=gender_attrition['Yes']
)

plt.title('Attrition Rate by Gender')
plt.xlabel('Gender')
plt.ylabel('Attrition Rate (%)')
plt.tight_layout()
plt.show()

# Attrition Rate by Job Role

role_attrition = pd.crosstab(
    df['JobRole'],
    df['Attrition'],
    normalize='index'
) * 100

role_attrition = role_attrition.sort_values(
    'Yes', ascending=True
)

plt.figure(figsize=(9, 6))

sns.barplot(
    x=role_attrition['Yes'],
    y=role_attrition.index
)

plt.title('Employee Attrition Rate by Job Role')
plt.xlabel('Attrition Rate (%)')
plt.ylabel('Job Role')
plt.tight_layout()
plt.show()

# Attrition Rate by Overtime

overtime_attrition = pd.crosstab(
    df['OverTime'],
    df['Attrition'],
    normalize='index'
) * 100

plt.figure(figsize=(7, 5))

sns.barplot(
    x=overtime_attrition.index,
    y=overtime_attrition['Yes']
)

plt.title('Employee Attrition Rate by Overtime')
plt.xlabel('Overtime')
plt.ylabel('Attrition Rate (%)')
plt.tight_layout()
plt.show()

# Monthly Income vs Attrition

plt.figure(figsize=(8, 5))

sns.boxplot(
    x='Attrition',
    y='MonthlyIncome',
    data=df
)

plt.title('Monthly Income vs Employee Attrition')
plt.xlabel('Employee Attrition')
plt.ylabel('Monthly Income')
plt.tight_layout()
plt.show()

