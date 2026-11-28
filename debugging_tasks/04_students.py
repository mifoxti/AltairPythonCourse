# Вернуть балл или None, если имени нет.

def find_score(students, name):
    return students[name]

if __name__ == "__main__":
    print(find_score({"Anna": 5}, "Anna"))
    print(find_score({"Anna": 5}, "Max"))
