import pandas as pd 
import matplotlib.pyplot as plt 
import os 

#Load Dataset 
df = pd.read_csv("employee_salary_dataset.csv")
print("\n Dataset Loaded Successfully!") 

# Basic Indformation 
print("\n First 5 rows") 
print(df.head())

print("\n Dataset Shape")
print(df.shape)

print("\n Column Names")
print(df.columns.tolist())

print("\nDataset Information")
print(df.info())

print("\n Summary Statistics")
print(df.describe())

print("\n Missing Vlaues")
print(df.isnull().sum())

print("\n Dupicate rows")
print(df.duplicated().sum())

#Data Cleaning 

#Remove duplicate rows
df.drop_duplicates(inplace=True)

 #Fill missing values 
df["Department"] = df["Department"].fillna("Unknown")
df["Education_Level"] = df["Education_Level"].fillna("Unknown")
df["Gender"] = df["Gender"].fillna("Unknown")
df["City"] = df["City"].fillna("Unknown")
df["Age"] = df["Age"].fillna(df["Age"].median())
df["Experience_Years"] = df["Experience_Years"].fillna(df["Experience_Years"].median())
df["Monthly_Salary"] = df["Monthly_Salary"].fillna(df["Monthly_Salary"].median()) 
print("Cleaning Completed")

# Save Cleaned Dataset 

df.to_csv("cleaned_employee_salary_dataset.csv",index=False)
print("\n Cleaned dataset saved as:")
print("cleaned_employee_salary_dataset.csv") 

# Create Charts Folder 

os.makedirs("charts",exist_ok=True) 

#KPI Analysis 

print("\n==========KPIs==============")

print("Total Employees:",len(df))
print("Average Salary:",round(df["Monthly_Salary"].mean(),2))
print("Highest Salary :", df["Monthly_Salary"].max())
print("Lowest Salary :", df["Monthly_Salary"].min())
print("Average Age:",round(df["Age"].mean(),2))
print("Average Expereince:",round(df["Experience_Years"].mean(),2)) 

#Department-wise Salary 
department_salary = (
    df.groupby("Department")["Monthly_Salary"].mean().sort_values(ascending=False)
)
print("\n Average Salary by Department")
print(department_salary)

#Gender-wise Salary 

gender_salary = df.groupby("Gender")["Monthly_Salary"].mean()
print("\n Average Salary by Gender")
print(gender_salary)

#Education-wise Salary 

education_salary =(
    df.groupby("Education_Level")["Monthly_Salary"].mean().sort_values(ascending=False)
) 
print("\n Average Salary by Education Level")
print(education_salary) 

#City-wise Salary 

city_salary =(
    df.groupby("City")["Monthly_Salary"].mean().sort_values(ascending=False)
)
print("\n Average Salary by City")
print(city_salary) 

#Expereince Salary 
experience_salary =(
    df.groupby("Experience_Years")["Monthly_Salary"].mean()
)
print("\n Average Salary by Expereince")
print(experience_salary)

#Employee Count 

department_count = df["Department"].value_counts()
print("\n Employees by Department")
print(department_count) 

#Top 10 Highest Paid Employees 
top10 = df.sort_values(
    by ="Monthly_Salary",ascending=False
).head(10)
print("\n Top 10 Highest Paid Employees")
print(
    top10[[
        "EmployeeID","Name","Department","Monthly_Salary"
    ]]
)
# Lowest Paid Employees
bottom10 = df.sort_values(
    by ="Monthly_Salary",
).head(10)
print("\n Bottom 10 Employees")
print(
    bottom10[[
        "EmployeeID","Name","Department","Monthly_Salary"
    ]]
)

#Charts

# Department wise Average Salary 
plt.figure(figsize=(8,5))
department_salary.plot(kind='bar', color='steelblue')

plt.title("Average Salary by Department")
plt.xlabel("Department")
plt.ylabel("Average Salary")
plt.xticks(rotation=45)

plt.tight_layout()
plt.savefig("charts/department_salary.png")
plt.show()

#Gender Distribution
plt.figure(figsize=(6,6))

df["Gender"].value_counts().plot(
    kind='pie', colors=['#4E79A7','#F28E2B'],
    autopct='%1.1f%%',
    startangle=90
)

plt.title("Gender Distribution")
plt.ylabel("")

plt.tight_layout()
plt.savefig("charts/gender_distribution.png")
plt.show()

#Education Level Distribution
plt.figure(figsize=(8,5))

df["Education_Level"].value_counts().plot(
    kind='barh' ,color = "mediumseagreen"
)

plt.title("Employees by Education Level")
plt.xlabel("Number of Employees")

plt.tight_layout()
plt.savefig("charts/education_distribution.png")
plt.show()

#City wise Average Salary 
plt.figure(figsize=(9,5))

city_salary.plot(
    kind='line',color ="royalblue",
    marker='o'
)

plt.title("Average Salary by City")
plt.xlabel("City")
plt.ylabel("Average Salary")
plt.xticks(rotation=45)

plt.tight_layout()
plt.savefig("charts/city_salary_line.png")
plt.show()
 
#Salary Distribution 
plt.figure(figsize=(8,5))

plt.hist(df["Monthly_Salary"], bins=10,color="goldenrod")

plt.title("Salary Distribution")
plt.xlabel("Monthly Salary")
plt.ylabel("Employees")

plt.tight_layout()
plt.savefig("charts/salary_distribution.png")
plt.show()

#Experience vs Salary
plt.figure(figsize=(8,5))

plt.scatter(
    df["Experience_Years"],
    df["Monthly_Salary"],
    color='crimson'
)

plt.title("Experience vs Salary")
plt.xlabel("Experience (Years)")
plt.ylabel("Monthly Salary")

plt.tight_layout()
plt.savefig("charts/experience_vs_salary.png")
plt.show()

#Employee Count by Department
plt.figure(figsize=(8,5))

department_count.plot(kind='barh',color ="teal",edgecolor='black')

plt.title("Employee Count by Department")
plt.xlabel("Employees")

plt.tight_layout()
plt.savefig("charts/department_count.png")
plt.show()


#Save Analysis Tables
department_salary.reset_index().to_csv(
    "department_salary.csv",
    index=False
)

gender_salary.reset_index().to_csv(
    "gender_salary.csv",
    index=False
)

education_salary.reset_index().to_csv(
    "education_salary.csv",
    index=False
)

city_salary.reset_index().to_csv(
    "city_salary.csv",
    index=False
)

experience_salary.reset_index().to_csv(
    "experience_salary.csv",
    index=False
)

top10.to_csv(
    "top10_highest_paid_employees.csv",
    index=False
)

bottom10.to_csv(
    "bottom10_lowest_paid_employees.csv",
    index=False
)

print("PROJECT COMPLETED SUCCESSFULLY")


print("\nFiles Generated:")
print("✔ cleaned_employee_salary_dataset.csv")
print("✔ department_salary.csv")
print("✔ gender_salary.csv")
print("✔ education_salary.csv")
print("✔ city_salary.csv")
print("✔ experience_salary.csv")
print("✔ top10_highest_paid_employees.csv")
print("✔ bottom10_highest_paid_employees.csv")
print("✔ charts folder")