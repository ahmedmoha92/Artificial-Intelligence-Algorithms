import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from sklearn.tree import DecisionTreeClassifier, plot_tree

# Define the dataset
data = pd.DataFrame({
    'Menthe':    [1, 1, 0, 0],  # 'oui' -> 1, 'non' -> 0
    'Noisette':  [1, 0, 0, 1],
    'Vanille':   [0, 0, 0, 0],
    'Aimé':      [0, 1, 1, 0]   # Target variable
})

# Split features and target
X = data[['Menthe', 'Noisette', 'Vanille']]
y = data['Aimé']

# Create and train the decision tree using ID3 (entropy-based)
tree = DecisionTreeClassifier(criterion='entropy', random_state=0)
tree.fit(X, y)

# Plot the decision tree
plt.figure(figsize=(8, 6))
plot_tree(tree, feature_names=X.columns, class_names=['Non', 'Oui'], filled=True, rounded=True)
plt.show()
