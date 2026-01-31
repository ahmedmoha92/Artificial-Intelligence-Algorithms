 class Perceptron {
    private double[] weights; // w0 (seuil), w1, w2, w3, w4

    public Perceptron() {
        weights = new double[5]; // Initialisé à [0, 0, 0, 0, 0]
    }

    // Prédiction pour une entrée x (avec x0=1 pour le seuil)
    public int predict(int[] x) {
        double sum = weights[0] * 1; // w0 * x0 (où x0=1)
        for (int i = 1; i < weights.length; i++) {
            sum += weights[i] * x[i - 1]; // wi * xi
        }
        return sum >= 0 ? 1 : 0;
    }

    // Entraînement du perceptron
    public void train(int[][] inputs, int[] targets, int maxIterations) {
        boolean converged = false;
        int iteration = 0;

        while (!converged && iteration < maxIterations) {
            converged = true;
            System.out.println("\n--- Itération " + (iteration + 1) + " ---");

            for (int i = 0; i < inputs.length; i++) {
                int[] x = inputs[i];
                int y = targets[i];
                int prediction = predict(x);

                if (prediction != y) {
                    converged = false;
                    // Mise à jour des poids: w = w + (y - prediction) * x
                    weights[0] += (y - prediction) * 1; // Mise à jour du seuil (x0=1)
                    for (int j = 1; j < weights.length; j++) {
                        weights[j] += (y - prediction) * x[j - 1];
                    }
                    System.out.printf("Mise à jour après x%d: w = [%.0f, %.0f, %.0f, %.0f, %.0f]%n",
                            i + 1, weights[0], weights[1], weights[2], weights[3], weights[4]);
                } else {
                    System.out.printf("Pas de mise à jour pour x%d%n", i + 1);
                }
            }
            iteration++;
        }

        if (converged) {
            System.out.println("\nConvergence atteinte en " + iteration + " itérations.");
        } else {
            System.out.println("\nNombre maximal d'itérations atteint.");
        }
    }

    public static void main(String[] args) {
        // Données d'entraînement (x1 à x6)
        // Chaque entrée est un tableau de 4 valeurs (x1, x2, x3, x4)
        int[][] inputs = {
                {0, 0, 0, 1}, // x1
                {0, 1, 1, 1}, // x2
                {1, 1, 0, 1}, // x3
                {0, 0, 1, 0}, // x4
                {0, 0, 1, 0}, // x5 (identique à x4)
                {1, 0, 0, 1}  // x6
        };

        // Classes cibles (0 ou 1)
        int[] targets = {0, 0, 1, 0, 0, 1};

        Perceptron perceptron = new Perceptron();
        System.out.println("Poids initiaux: [0, 0, 0, 0, 0]");
        perceptron.train(inputs, targets, 6);

        System.out.println("\nPoids finaux: ");
        System.out.printf("[%.0f, %.0f, %.0f, %.0f, %.0f]%n",
                perceptron.weights[0],
                perceptron.weights[1],
                perceptron.weights[2],
                perceptron.weights[3],
                perceptron.weights[4]);
    }
}