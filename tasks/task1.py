# tasks/task1.py

def solve():
# Ниже пишите решение задачи
  
    n = int(input())

    hundreds = n // 100
    tens = (n // 10) % 10
    units = n % 10
    digit_sum = hundreds + tens + units

    print(digit_sum) 

    
# Код ниже не трогать! он нужен для тестов
if __name__ == "__main__":
    solve()