import csv

"""

Домашнее задание №2

Работа csv

1. Создайте список словарей с ключами name, age и job и значениями по вашему выбору. 
   В списке нужно создать не менее 4-х словарей
2. Запишите содержимое списка словарей в файл в формате csv

""" 
students = [
    {'name': 'Маша', 'age': 20, 'grade': 4.5},
    {'name': 'Олег', 'age': 21, 'grade': 4.2},
    {'name': 'Даша', 'age': 19, 'grade': 4.8},
    {'name': 'Гера', 'age': 18, 'grade': 4.6}
]

with open(file='1.csv', mode='w', encoding="utf-8-sig", newline='') as file:
    # Получаем ключи из первого словаря
    fieldnames = students[0].keys()
    writer = csv.DictWriter(file, fieldnames=fieldnames,delimiter=';')
    
    # Записываем заголовок
    writer.writeheader()
    
    # Записываем каждого студента
    for st in students:
        writer.writerow(st)





def main():
    """
    Эта функция вызывается автоматически при запуске скрипта в консоли
    В ней надо заменить pass на ваш код
    """
    pass

if __name__ == "__main__":
    main()
