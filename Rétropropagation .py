import numpy as np

class NeuralNetwork:
    def __init__(self, layers):
        self.layers = layers
        self.weights = []
        for i in range(1, len(layers)):
            # Initialisation aléatoire des poids dans [-0.5, 0.5]
            w = np.random.rand(layers[i], layers[i-1] + 1) - 0.5  # +1 pour le biais
            self.weights.append(w)

    def sigmoid(self, x):
        return 1 / (1 + np.exp(-x))

    def forward(self, x):
        x = np.insert(x, 0, 1)  # Ajouter le biais (x0=1)
        activations = [x]
        for w in self.weights:
            z = np.dot(w, x)
            o = self.sigmoid(z)
            o = np.insert(o, 0, 1)  # Biais pour la couche suivante
            x = o
            activations.append(o)
        return activations

    def train(self, X, y, learning_rate=0.1, epochs=1000):
        for _ in range(epochs):
            for i in range(len(X)):
                # Propagation avant
                x = X[i]
                activations = self.forward(x)
                output = activations[-1][1:]  # Retirer le biais

                # Rétropropagation
                deltas = []
                # Couche de sortie
                error = y[i] - output
                delta = output * (1 - output) * error
                deltas.insert(0, delta)

                # Couches cachées (de l'avant-dernière à la première)
                for l in range(len(self.weights)-1, 0, -1):
                    delta = activations[l][1:] * (1 - activations[l][1:]) * np.dot(self.weights[l].T[1:], deltas[0])
                    deltas.insert(0, delta)

                # Mise à jour des poids
                for l in range(len(self.weights)):
                    for j in range(self.weights[l].shape[0]):
                        for k in range(self.weights[l].shape[1]):
                            x_jk = activations[l][k]
                            self.weights[l][j][k] += learning_rate * deltas[l][j] * x_jk

# Exemple d'utilisation
X = np.array([[0, 0], [0, 1], [1, 0], [1, 1]])  # Entrées (XOR)
y = np.array([[0], [1], [1], [0]])               # Sorties cibles

nn = NeuralNetwork(layers=[2, 2, 1])  # 2 entrées, 1 couche cachée (2 neurones), 1 sortie
nn.train(X, y, learning_rate=0.1, epochs=10000)

# Test
for x in X:
    print(f"Entrée: {x}, Sortie: {nn.forward(x)[-1][1]}")