class Metrics:

    @staticmethod
    def accuracy(predicted, target):

        correct = 0

        total = min(len(predicted), len(target))

        for p, t in zip(predicted, target):

            if p == t:
                correct += 1

        if total == 0:
            return 0

        return correct / total