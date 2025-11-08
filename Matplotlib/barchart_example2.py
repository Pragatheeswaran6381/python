import matplotlib.pyplot as plt

departments = ["IT" ,"Finance", "HR"]
salaries = [60000,80000,100000]

plt.bar(departments,salaries,color = ["blue","green", "red"], width=0.6)
plt.title("Average salaries by department")
plt.xlabel("department")
plt.ylabel("Average salary")

plt.show()

plt.barh(departments,salaries,color = "brown")
plt.title("average salary by department")
plt.xlabel("department")
plt.ylabel("average salary")

plt.show()
plt