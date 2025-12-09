# tasks/task3.py

def solve():
# Ниже пишите решение задачи
    n = int(input())
    total = 0
    total += n // 100
    n %= 100
    total += n // 20
    n %= 20
    total += n // 10
    n %= 10
    total += n // 5
    n %= 5
    total += n
    print(total)


# Код ниже не трогать! он нужен для тестов
if __name__ == "__main__":
    solve()