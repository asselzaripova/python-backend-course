from datetime import date

name = input("Как вас зовут? ")
birth_year = int(input("В каком году вы родились? "))

age = date.today().year - birth_year

print(f"Привет, {name}!")
print(f"В конце этого года вам будет {age}.")