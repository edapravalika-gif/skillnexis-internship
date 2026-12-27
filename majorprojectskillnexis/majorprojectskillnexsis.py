import pandas as pd
import os
class EmployeeAnalysis:
    def __init__(self,filepath):
        self.df=pd.read_csv(filepath)

    def average_salary(self):
        return self.df["Salary"].mean()
    def department_count(self):
        return self.df["Department"].value_counts()
    def filter_salary(self, threshold):
        return self.df[self.df["Salary"] > threshold]
    def export_data(self, data, output_path):
        os.makedirs(os.path.dirname(output_path), exist_ok=True)
        data.to_csv(output_path, index=False)
        print("CSV exported successfully!")

employee=EmployeeAnalysis(r"C:\Users\HP\Downloads\task3_predective_analysis\majorprojectskillnexis\HRDataset_v14.csv")
print("average salary:",employee.average_salary())
print("Department-wise Employee Count:")
print(employee.department_count())
high_salary = employee.filter_salary(80000)
print("Employees earning above 80000:")
print(high_salary[["Employee_Name", "Department", "Salary"]])
output_path = r"C:\Users\HP\Downloads\task3_predective_analysis\majorprojectskillnexis\output\high_salary_employees.csv"
employee.export_data(high_salary, output_path)


