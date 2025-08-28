# Import pandas to read Excel file
import pandas as pd

#Read the CSV file - use data frame and provide the name of the file
df = pd.read_csv("employee_data.csv")

# Firt I will remove any duplicates from the file
df.drop_duplicates(inplace=True)

# Now  I will remove any rows with missing values by using dropna() functtion
df.dropna(inplace=True)

#Filling misssing department with "Unknown"
df["Department"] = df["Department"].fillna("Unknown")

# Now I will normalize the column names by stripping whitespace and converting them to lowercase
df["columns"] = df["columns"].str.strip().str.lower()



# Now I will generate a summary report based on 3 tenets
# 1. Headcount per department
# 2. Average salary per department
# 3. Pivot table: Employee by department and role

#  1.  Headcount per department
dept_count = df["department"]["id"].count().reset_index(name="employee_count")
print("Headcount per department:")
print(dept_count)

# 2. Average salary per department
avg_salary  = df.groupby("department")["salary"].mean().reset_index(name="average_salary")
print("\nAverage salary per department:")
print(avg_salary)

# 3. Pivot table: Employee by department and role
pivot_table  =  pd.pivot_table(df, values="id", index="department", columns="role", aggfunc="count", fill_value=0)

# Exporting the cleaned data to a new CSV file (excel file)
with pd.ExcelWriter("cleaned_employee_data.xlsx") as writer:
    df.to_excel(writer, sheet_name="Cleaned Data", index = False)
    dept_count.to_excel(writer, sheet_name="Headcount per Department", index = False)
    avg_salary.to_excel(writer, sheet_name="Average Salary per Department", index  = False)
    pivot_table.to_excel(writer,  sheet_name="Pivot Table")
    print("\nCleaned data and report have been saved to 'cleanded_employee_data.exlsx")

#Just to make sure the code runns witout any errors (Print can be skipped)
