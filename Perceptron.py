
class Perceptron:
    def __init__(self):
        self.weights = np.zeros(5)  # [w0 (seuil), w1, w2, w3, w4]

    def predict(self, x):
        x_with_bias = np.insert(x, 0, 1)  # Ajoute x0=1 pour le seuil
        return 1 if np.dot(self.weights, x_with_bias) >= 0 else 0

    def train(self, inputs, targets, max_iterations=6, verbose=True):
        for iteration in range(max_iterations):
            converged = True
            if verbose:
                print(f"\n--- Itération {iteration + 1} ---")

            for i, (x, y) in enumerate(zip(inputs, targets)):
                prediction = self.predict(x)
                if prediction != y:
                    converged = False
                    update = (y - prediction) * np.insert(x, 0, 1)
                    self.weights += update
                    if verbose:
                        print(f"Mise à jour après x{i+1}: w = {self.weights.round(0)}")
                elif verbose:
                    print(f"Pas de mise à jour pour x{i+1}")

            if converged:
                if verbose:
                    print(f"\nConvergence atteinte en {iteration + 1} itérations.")
                break
        else:
            if verbose:
                print("\nNombre maximal d'itérations atteint.")

    def evaluate(self, inputs, targets):
        """Évalue la précision du perceptron sur un ensemble de données."""
        correct = 0
        for x, y in zip(inputs, targets):
            if self.predict(x) == y:
                correct += 1
        return correct / len(inputs)

if __name__ == "__main__":
    inputs = np.array([
        [0, 0, 0, 1],  # x1
        [0, 1, 1, 1],  # x2
        [1, 1, 0, 1],  # x3
        [0, 0, 1, 0],  # x4
        [0, 0, 1, 0],  # x5
        [1, 0, 0, 1]   # x6
    ])
    targets = np.array([0, 0, 1, 0, 0, 1])

    perceptron = Perceptron()
    print("Poids initiaux:", perceptron.weights)
    perceptron.train(inputs, targets)

    print("\nPoids finaux:", perceptron.weights.round(0))
    print("Précision:", perceptron.evaluate(inputs, targets))

    print("\nPrédictions:")
    for i, x in enumerate(inputs):
        print(f"x{i+1} = {x} -> {perceptron.predict(x)} (cible: {targets[i]})")