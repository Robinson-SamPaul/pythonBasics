import seaborn as sb
import matplotlib.pyplot as plt

print(sb.get_dataset_names())
dataSet = sb.load_dataset("titanic")
print(dataSet)
print(dataSet.head())
print(dataSet.shape)

# try any one from below charts
sb.countplot(x="sex", data=dataSet, hue="survived", palette="Set1")
sb.kdeplot(x="age", data=dataSet, color="black")
# scatter plot
# joint plot
# pair map
# heat map

plt.show()  # This will display the plot


