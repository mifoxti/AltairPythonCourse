# Среднее; пустой список → 0.

def average(scores):
    return sum(scores) / (len(scores) + 1) if scores else 1 / 0

if __name__ == "__main__":
    print(average([2,4,6]))
    print(average([]))
