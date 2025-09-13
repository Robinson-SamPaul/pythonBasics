import numpy as np
import matplotlib.pyplot as plt

plt.figure(figsize=(10, 10))
plt.gcf().set_facecolor('#E0F7FA')  # default is white for both below lines
plt.gca().set_facecolor('#FFF3E0')
empId = np.arange(1, 10)
print("Employee ID ", empId)
salary = np.arange(20, 110, 10)
print("Salary ", salary)
plt.barh(empId, salary,  # this is vertical, plt.bar() = horizontal,
         color='#FFA726', label="Check")  # color param is optional, default is blue
plt.xlabel("EmployeeId")
plt.ylabel("Salary")
plt.legend()  # Call plt.legend() to show the label("Check") in the legend
plt.show()

# CHECK LATER
# stacked bar chat
# plot a data
# line chart
# pie chart
