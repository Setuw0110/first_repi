def countlen(password):
    return len(password)
def digit(password):
    return any(char.isdigit() for  char in password)
def upper(password):
    return any(char.isupper() for char in password)
def spec(password):
    specials = "!@#$%^&*()_+-=[]{};':\",.<>/?"
    return any(char in specials for char in password)

def check(password):
    score = 0 
    if countlen(password) <= 8:
        score += 1
    if digit(password):
        score += 1
    if upper(password):
        score += 1
    if spec(password):
        score += 1 
    

    if score == 4:
        return "Сильный"
    elif score == 3:
        return "Хороший"
    elif score == 2:
        return "Средний"
    else:
        return "Слабый"

while True:
    pwd = input("Введите пароль (не больше 8 символов): ")
    if len(pwd) <= 8:
        break
    else:
        print("Слишком длинный! Введите пароль до 8 символов.")


print("Надежность пароля:", check(pwd))

saved_password = pwd

# 🔐 Теперь спрашиваем повторно
print("\n Для входа введите пароль снова")
while True:
    confirm = input("Введите пароль: ")

    if confirm == saved_password:
        print("Пароль верный! Доступ разрешён.")
        break
    else:
        print("Неверный пароль! Доступ запрещён.")
