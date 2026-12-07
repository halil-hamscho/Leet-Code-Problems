import pandas as pd

def department_highest_salary(employee: pd.DataFrame, department: pd.DataFrame) -> pd.DataFrame:
    joined = employee.merge(
        department,
        left_on="departmentId",
        right_on="id",
        how="inner",
        suffixes=("_employee", "_department")
    )

    max_salaries = joined.groupby("departmentId")["salary"].transform("max")

    result = joined.loc[
        joined["salary"] == max_salaries,
        ["name_department", "name_employee", "salary"]
    ]

    return result.rename(columns={
        "name_department": "Department",
        "name_employee": "Employee",
        "salary": "Salary"
    })