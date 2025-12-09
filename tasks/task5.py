# tasks/task5.py

def solve():
# Ниже пишите решение задачи
    p = int(input())
    p %= 86400
    h = p // 3600
    p %= 3600
    m = p // 60
    s = p % 60
    print(f"{h}:{m:02d}:{s:02d}")

   
# Код ниже не трогать! он нужен для тестов
if __name__ == "__main__":
    solve()