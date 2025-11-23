import matplotlib.pyplot as plt
import pandas as pd

df = pd.read_csv("changedData.csv")

counts = df["Sex"].value_counts()
counts2 = df["Pclass"].value_counts()
counts3 = df["Age"].value_counts()

#plt.bar(counts.index,counts.values,color = "r")
#plt.show()

#plt.bar(counts2.index,counts2.values,color = "g")
#plt.title("Passenger Class Count")
#plt.show()

#plt.pie(counts,labels=counts.index)
#plt.title("Passenger Gender Pie Chart")
#plt.show()

#plt.hist(df["Age"].dropna(),bins=20)
#plt.xlabel("Age")
#plt.ylabel("Frequency")
#plt.show()

#plt.scatter(df["Age"],df["Fare"])
#plt.xlabel("Age")
#plt.ylabel("Fare")
#plt.title("Age-Fare Scatterplot")
#plt.show()
'''
plt.figure()
plt.subplot(221)
plt.hist(df["Age"].dropna(),bins = 20)

plt.subplot(222)
plt.pie(counts,labels=counts.index)

plt.subplot(223)
plt.hist(df["Fare"].dropna(),bins=20)

plt.subplot(224)
plt.scatter(df["Age"],df["Fare"])
plt.show()
'''
plt.bar(counts2.index,counts2.values,color="b")
plt.show()