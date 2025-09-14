import random
simvol = "AaBbCcDdEeFfGgHhGgKkLlMmNnOoPpQqZzWwXxVvUuYyRrEe1234567890!@#$%^&*)(_-+="
otvet = int(input("Введите длину желаемого пароля"))
parol = ""
for i in range(otvet):
    parol = parol + random.choice(simvol)
print("Ваш пароль:", parol)
