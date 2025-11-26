"""
Salary Data Analysis - Simple and Easy to Understand
This program analyzes salary data and creates visualizations
"""

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from scipy import stats
import numpy as np

print("="*80)
print("SALARY DATA ANALYSIS")
print("="*80)

# Load the dataset
print("\n1. LOADING DATA...")
df = pd.read_csv('Salary_Data.csv')
print(f"Dataset loaded: {len(df)} records")

# Display basic information
print("\n" + "="*80)
print("2. DATASET INFORMATION")
print("="*80)
print(f"\nTotal Records: {len(df)}")
print(f"Columns: {list(df.columns)}")
print("\nFirst 5 rows:")
print(df.head())
print("\nBasic Statistics:")
print(df.describe())

# Calculate mean salaries by different categories
print("\n" + "="*80)
print("3. SALARY ANALYSIS")
print("="*80)

print("\nA. Average Salary by Gender:")
# Filter only Male and Female for analysis
gender_salary = df[df['Gender'].isin(['Male', 'Female'])].groupby('Gender')['Salary'].agg(['mean', 'median', 'count'])
print(gender_salary)

print("\nB. Average Salary by Education Level:")
education_salary = df.groupby('Education Level')['Salary'].agg(['mean', 'median', 'count'])
print(education_salary)

print("\nC. Correlation between Experience and Salary:")
correlation = df['Years of Experience'].corr(df['Salary'])
print(f"Correlation Coefficient: {correlation:.4f}")
print("(Close to 1 means strong positive relationship)")

# Statistical Test
print("\n" + "="*80)
print("4. STATISTICAL TEST - Gender Pay Gap")
print("="*80)

# Filter data to only Male and Female, removing nulls
df_test = df[df['Gender'].isin(['Male', 'Female'])].dropna(subset=['Salary', 'Gender'])
male_salary = df_test[df_test['Gender'] == 'Male']['Salary']
female_salary = df_test[df_test['Gender'] == 'Female']['Salary']

t_stat, p_value = stats.ttest_ind(male_salary, female_salary)
print(f"\nT-Test Results:")
print(f"T-statistic: {t_stat:.4f}")
print(f"P-value: {p_value:.4f}")
print(f"Conclusion: {'Significant difference' if p_value < 0.05 else 'No significant difference'} (p < 0.05)")
print(f"   (Lower p-value means stronger evidence of difference)")

# Create Visualizations
print("\n" + "="*80)
print("5. CREATING VISUALIZATIONS...")
print("="*80)

fig, axes = plt.subplots(2, 2, figsize=(14, 10))
fig.suptitle('Salary Data Analysis - Key Visualizations', fontsize=16, fontweight='bold')

# Plot 1: Salary Distribution
axes[0, 0].hist(df['Salary'], bins=50, color='skyblue', edgecolor='black')
axes[0, 0].set_xlabel('Salary (USD)')
axes[0, 0].set_ylabel('Frequency')
axes[0, 0].set_title('Salary Distribution')
axes[0, 0].grid(True, alpha=0.3)

# Plot 2: Salary by Gender (Box Plot)
df_gender = df[df['Gender'].isin(['Male', 'Female'])]
df_gender.boxplot(column='Salary', by='Gender', ax=axes[0, 1])
axes[0, 1].set_xlabel('Gender')
axes[0, 1].set_ylabel('Salary (USD)')
axes[0, 1].set_title('Salary by Gender')
plt.suptitle('')

# Plot 3: Salary by Education Level (Box Plot)
df.boxplot(column='Salary', by='Education Level', ax=axes[1, 0])
axes[1, 0].set_xlabel('Education Level')
axes[1, 0].set_ylabel('Salary (USD)')
axes[1, 0].set_title('Salary by Education Level')
plt.suptitle('')

# Plot 4: Salary vs Experience
axes[1, 1].scatter(df['Years of Experience'], df['Salary'], alpha=0.5, s=10, color='green')
axes[1, 1].set_xlabel('Years of Experience')
axes[1, 1].set_ylabel('Salary (USD)')
axes[1, 1].set_title('Salary vs Experience (Correlation: {:.3f})'.format(correlation))
axes[1, 1].grid(True, alpha=0.3)

plt.tight_layout()
plt.savefig('salary_analysis.png', dpi=300, bbox_inches='tight')
print("Saved: salary_analysis.png")

# Summary Statistics
print("\n" + "="*80)
print("6. KEY FINDINGS")
print("="*80)

print(f"\n- Overall Average Salary: ${df['Salary'].mean():,.2f}")
print(f"- Overall Median Salary: ${df['Salary'].median():,.2f}")
print(f"- Salary Range: ${df['Salary'].min():,} to ${df['Salary'].max():,}")
print(f"- Strong correlation between experience and salary: {correlation:.3f}")
print(f"- {'Gender appears to affect salary' if p_value < 0.05 else 'No significant gender pay gap'}")

# Top paying jobs
print("\n" + "="*80)
print("7. TOP 10 HIGHEST PAYING JOB TITLES")
print("="*80)
top_jobs = df.groupby('Job Title')['Salary'].mean().sort_values(ascending=False).head(10)
print(top_jobs.round(2))

print("\n" + "="*80)
print("ANALYSIS COMPLETE!")
print("="*80)
print("\nGenerated files:")
print("  1. Console output (this screen)")
print("  2. salary_analysis.png (visualization charts)")

