import pandas as pd
import numpy as np

myList = [1, 2, 3, 4]
print(myList)
print(type(myList))
print(np.array(myList))
print(type(np.array(myList)))
print("******************\n")
myMatrix = [[1, 2, 3],
            [4, 5, 6],
            [7, 8, 9]]
print(myMatrix)
print(type(myMatrix))
print(np.array(myMatrix))
print(type(np.array(myMatrix)))
print("******************\n")
print(np.arange(1, 7))
print(np.zeros((3, 4)))
print(np.linspace(0, 10, 4))
print(np.random)
print(np.random.random(3))
print(np.random.random((3, 2)))
print("******************\n")
arr = np.arange(2, 6)
print(arr)
print(arr[0])
print(arr[0:2])
print(arr.reshape(2, 2))
print(arr.max())
print(arr.min())
print("******************\n")
dataFrame = pd.read_csv("files/file.csv")
print(dataFrame)
print(dataFrame.to_string())  # prints with label to the left
print(dataFrame.loc[0])  # This is label-based access.
print(dataFrame.iloc[0])  # This is integer position-based access.
print("0 to 3 ", dataFrame.loc[[0, 3]])
print(dataFrame.shape)
print(dataFrame.head(2))
# del dataFrame["firstName"]
print(dataFrame.to_string())
print(dataFrame.filter(["ADV_DOC_ID", "ADV_DOC_NM"]))
# The below function is used to remove
# missing or NaN (Not a Number) values from a DataFrame or Series.
# It helps clean up the data by either dropping rows or columns that contain missing values.
print(dataFrame.dropna())  # can give inplace=true, means org data will be modified, rather than returning a new data
print(dataFrame["Address_Line_1"].mean())
print(dataFrame["Address_Line_1"].median())
print(dataFrame["Address_Line_1"].mode())
print(pd.to_datetime(dataFrame["dateColumn"]))  # to change from others to Date type
