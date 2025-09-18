"""
Домашнее задание №2

Работа с файлами


1. Скачайте файл по ссылке https://www.dropbox.com/s/sipsmqpw1gwzd37/referat.txt?dl=0
2. Прочитайте содержимое файла в перменную, подсчитайте длинну получившейся строки
3. Подсчитайте количество слов в тексте
4. Замените точки в тексте на восклицательные знаки
5. Сохраните результат в файл referat2.txt
"""

def main():
    with open (file = 'referat.txt', mode= 'r' , encoding = 'utf-8') as file1: 
        content = file1.read()
        content_len = len(content)
        contect_replace = content.replace('.','!')
        print(content)
        print(content_len)

        word_count = len(content.split())


        print(contect_replace)



    with open(file='referat_new.txt', mode= 'w', newline='',encoding= 'utf-8') as content_new:
     content_new2 = content_new.write(contect_replace)
if __name__ == "__main__":
    main()
