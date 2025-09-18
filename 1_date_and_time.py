import datetime
from datetime import datetime,date, timedelta
"""
Домашнее задание №2

Дата и время

1. Напечатайте в консоль даты: вчера, сегодня, 30 дней назад
2. Превратите строку "01/01/20 12:10:03.234567" в объект datetime

"""

def print_days():
 

 dateNEW = date.today() 
 dateNEW1 = date.today() - timedelta(days=-1) 
 dateNEW30 = date.today() - timedelta (days= -30)
 
 
 #date1 = datetime.strptime(dateNEW ,"%d/%m/%Y")
 print(dateNEW)
 print(dateNEW1)
 print(dateNEW30)


def str_2_datetime(date_string):
  
  date_string = "01/01/20 12:10:03.234567"
  objdate = datetime.strptime(date_string,"%d/%m/%y %H:%M:%S.%f")

if __name__ == "__main__":
    print_days()
    print(str_2_datetime("01/01/20 12:10:03.234567"))
