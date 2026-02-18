#-------------------------------------------------------------------------
# AUTHOR: Michael Kaitel
# FILENAME: Decision_Tree.py
# SPECIFICATION: Create a debpth-2 decision tree using the ID3 algorithm to classify contact lens data
# FOR: CS 4210- Assignment #1
# TIME SPENT: too long
#-----------------------------------------------------------*/

#IMPORTANT NOTE: DO NOT USE ANY ADVANCED PYTHON LIBRARY TO COMPLETE THIS CODE SUCH AS numpy OR pandas. You have to work here only with standard
# dictionaries, lists, and arrays

#importing some Python libraries
from sklearn import tree
import matplotlib.pyplot as plt
import csv
db = []
X = []
Y = []

#reading the data in a csv file
with open('contact_lens.csv', 'r') as csvfile:
  reader = csv.reader(csvfile)
  for i, row in enumerate(reader):
      if i > 0: #skipping the header
         db.append (row)

#encode the original categorical training features into numbers and add to the 4D array X.
#--> add your Python code here
Age, Specticale_Perscription, Astigmatism, Tear_Production_Rate = 0, 1, 2, 3

X = []
for row in db:
    x_row = []
    x_row.append(0 if row[Age] == 'Young' else (1 if row[Age] == 'Prepresbyopic' else 2))
    x_row.append(0 if row[Specticale_Perscription] == 'Myope' else 1)
    x_row.append(0 if row[Astigmatism] == 'No' else 1)
    x_row.append(0 if row[Tear_Production_Rate] == 'Reduced' else 1)
    X.append(x_row)

#encode the original categorical training classes into numbers and add to the vector Y.
#--> addd your Python code here

Y = []
for row in db:
    Y.append(1 if row[4] == 'Yes' else 0)
    
#fitting the depth-2 decision tree to the data using entropy as your impurity measure
#--> addd your Python code here

clf = tree.DecisionTreeClassifier(criterion='entropy', max_depth=2)
clf = clf.fit(X, Y)

#plotting decision tree
tree.plot_tree(clf, feature_names=['Age', 'Spectacle', 'Astigmatism', 'Tear'], class_names=['Yes','No'], filled=True, rounded=True)
plt.show()