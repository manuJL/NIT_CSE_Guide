import pandas as pd, io
marks = pd.read_csv(io.StringIO("""roll,name,hours,marks
1,Asha,2,50
2,Ravi,4,
3,Meena,6,60
3,Meena,6,60
4,Karan,,65
"""))
print(marks.isna().sum().to_dict())             # missing values in each column
marks = marks.drop_duplicates()                  # the row of Meena came twice
marks["hours"] = marks["hours"].fillna(marks["hours"].median())
marks["marks"] = marks["marks"].fillna(marks["marks"].mean())
print(marks)
hostel = pd.DataFrame({"roll": [1, 3, 5], "hostel": ["K", "P", "V"]})
for how in ["inner", "left", "outer"]:
    print(how, len(marks.merge(hostel, on="roll", how=how)), "rows")
print(marks.groupby(marks["hours"] > 3)["marks"].mean().to_dict())
marks.to_csv("clean.csv", index=False)           # export
