import pandas as pd
import numpy as np

df = pd.read_csv("capstone_project Numpy & Pandas /indian_employee_dataset.csv")
print(df.head())

#Missing values in each column
missing_values = df.isnull().sum()
print("Missing Values :", missing_values)

#replace infinite values
df = df.replace([np.inf,-np.inf], np.nan)
df.fillna(df["MonthlySalaryINR"].mean())

#fill missing values
df["Age"].fillna(df["Age"].mean() )
df["MonthlySalaryINR"].fillna(df["MonthlySalaryINR"].median())
df["PerformanceRating"].fillna(df["PerformanceRating"].mean())

#remove duplicates
df.drop_duplicates()

#remove negative salaries, experience and overtime
df["MonthlySalaryINR"] = np.where(df["MonthlySalaryINR"] < 0,df["MonthlySalaryINR"].mean(), df["MonthlySalaryINR"])
df["ExperienceYears"] = np.where(df["ExperienceYears"] < 0,df["ExperienceYears"].mean(), df["ExperienceYears"])
df["OvertimeHours"] = np.where(df["OvertimeHours"] < 0,df["OvertimeHours"].mean(), df["OvertimeHours"])

#remove row where salary is too high

salary_mean = df["MonthlySalaryINR"].mean()
salary_std = df["MonthlySalaryINR"].std()
lower_bound = salary_mean - (3*salary_std)
upper_bound = salary_mean + (3*salary_std)

df = df[(df["MonthlySalaryINR"]>=lower_bound) & (df["MonthlySalaryINR"]<=upper_bound)]

df.to_csv("capstone_project Numpy & Pandas /Cleaned_indian_employee_dataset.csv", index=False)

print("Data Cleaning Completed!!")
