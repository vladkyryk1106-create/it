# # # # # print("hello")
# # # # #
# # # # # name = "vlad"
# # # # # age = 11
# # # # # print('My name ', name, 'and my age =', age)
# # # # # print('My name = '+ name + 'and my age = ' + str(age))
# # # # # print(f'My name = {name} and my age = {age}')
# # # #
# # # #
# # # #
# # # # # text = input('Enter some text: ')
# # # # # print(f'Your text .../{text}')
# # # #
# # # #
# # # #
# # # #
# # # # a = int(input('Enter a:  '))
# # # # b = input('Enter b: ')
# # # # print(a + int (b))
# # #
# # # # #
# # # # # print(type(a))
# # # # # print(type(b))
# # # #
# # # #
# # # # #
# # # # # >
# # # # # <
# # # # # >=
# # # # # <=
# # # # # ==
# # # # # !=
# # # #
# # # #
# # # # # x = int(input('Enter number: '))
# # # # # if x >= 3:
# # # # #         print('work')
# # # # # elif x == 7:
# # # # #         print('ha-ha')
# # # # # else:
# # # # #         print('123')
# # # # #
# # # # # print('******')
# # # # #
# # # # #
# # # # # if x >= 3:
# # # # #         print('work')
# # # # # if x == 7:
# # # # #         print('ha-ha')
# # # #
# # # #
# # # # # x = 2
# # # # # if x == 1 or x == 5:
# # # # #         print('work!')
# # # #
# # # # # y = 10
# # # # # if y > 6 and y == 10:
# # # # #         print('hello')
# # # #
# # # #
# # # # # number = int(input('Enter number '))
# # # # # if 1 <= number <= 10:
# # # # #         print('IN')
# # # # # else:
# # # # #         print('OUT')
# # # # #
# # # # # # a = 3
# # # # # # while a > 1:
# # # # # #         print('abc')
# # # # # #         a -= 1
# # # # #
# # # # # # number = int(input('Enter number: '))
# # # # # # word = input('Enter number: ')
# # # # # # # # 1
# # # # # # # while number > 0:
# # # # # # #         print(word)
# # # # # # #         number -= 1
# # # # # # #
# # # # # #
# # # # # # # 2
# # # # # # i = 0
# # # # # # while i < number:
# # # # # #         print(word)
# # # # # #         i += 1
# # # # #
# # # # #
# # # # # start = int(input('Enter start number: '))
# # # # # end = int(input('Enter end number: '))
# # # # #
# # # # # while start <= end:
# # # # #         print(start)
# # # # #         start += 1
# # # # #
# # # # # # +5
# # # # #
# # # # #
# # # # # # 2 - початкове число
# # # # # # 4 - к-сть повторень
# # # # #
# # # # #  # 2
# # # # #  # 7
# # # # #  # 12
# # # # #  # 17
# # # #
# # # #
# # # #
# # # # # Програма для касового апарату
# # # #
# # # # def main():
# # # #     # Введення суми, яку потрібно оплатити
# # # #     total_amount = float(input("Введіть суму до оплати: "))
# # # #
# # # #     # Введення суми, яку користувач вносить
# # # #     paid_amount = float(input("Введіть внесену суму: "))
# # # #
# # # #     # Логіка перевірки
# # # #     if paid_amount == total_amount:
# # # #         print("Дякуємо! Гарного дня!")
# # # #     elif paid_amount > total_amount:
# # # #         change = paid_amount - total_amount
# # # #         print(f"Ваша решта: {change:.2f} грн. Дякуємо за покупку!")
# # # #     else:
# # # #         shortage = total_amount - paid_amount
# # # #         print(f"Недостатньо коштів. Вам не вистачає: {shortage:.2f} грн.")
# # # #
# # # #
# # # #
# # # # сума = float(input("Скільки потрібно заплатити ? "))
# # # #
# # # # внесено = float(input("Скільки ти даєш грошей "))
# # # #
# # # # if внесено == сума:
# # # #     print("Грошей внесено рівно стільки, скільки потрібно допобаченя гарного дня")
# # # # elif внесено > сума:
# # # # #     решта = внесено - сума
# # # # #     print(f"Грошей внеесено забагато: {решта:.2f} грн")
# # # # # else:
# # # # #     нестача = сума - внесено
# # # # #     print(f" Грошей недостатньо для оплати {нестача:.2f} грн. ")
# # # # #
# # # #
# # # #  # start = int(input('Enter starrt number: '))
# # # #  # end = int(input('Enter end number: '))
# # # #  #
# # # #  # while start >= end:
# # # #  #        print(start)
# # # #  #        start -= 1
# # # # #
# # # # # word = ''
# # # # # count = 0
# # # # # while word != 'stop':
# # # # #     word = input('Enter ward: ')
# # # # #     count += 1
# # # # # print(f'Words = {count -1}')
# # # #
# # # # # prev_number = 0
# # # # # current_number = 0
# # # # # while current_number >=prev_number:
# # # # #     prev_number = current_number
# # # # # #     current_number = int(input('Enter number: '))
# # # # # #
# # # # #
# # # # # from random import  randint
# # # # #
# # # # # x = randint(1, 5)
# # # # # print(x)
# # # #
# # # #
# # # #
# # # # a = [1, 'abc', True]
# # # # # print(a[1])
# # # # # print(len(a))
# # # #
# # # # i = 0
# # # # while i < len(a):
# # # #     print(a[i])
# # # #     i += 1
# # # #
# # # # for i in range(len(a)):
# # # #     print(a[i])
# # # #
# # # # for value in a:
# # # #     print(value)
# # #
# # # #
# # # # lst_numbers = [3, 6, -2, 1]
# # # # total_sum = 0
# # # # for value in lst_numbers:
# # # #     total_sum += value
# # # # print(total_sum)
# # #
# # #
# # #
# # # # a = int(input('Enter number: '))
# # # # if a % 2 == 0:
# # # #     print('even')
# # # # else:
# # # #     print('odd')
# # #
# # #
# # # total = 100
# # # pieces_count = 0
# # #
# # # while total > 0:
# # #     try:
# # #         piece = int(input("Скільки шматків хочете відрізати "))
# # #         if piece <= 0:
# # #             print("Введіть число більше нуля")
# # #             continue
# # #
# # #         if piece > total:
# # #             print("Недостатньо торта")
# # #         else:
# # #             total -= piece
# # #             pieces_count += 1
# # #             print(f"Залишилось торта: {total}%")
# # #     except ValueError:
# # #         print("Будь ласка, введіть ціле число")
# # #
# # # print(f"Ви  розрізали торт на {pieces_count} шматків ")
# # #
# # #
# # #
# # #
# # #
# # #
# # #
# # #
# # # #
# # # #
# # #
# # # print("Веди 10 чисел:")
# # #
# # # numbers = []
# # # count = 0
# #
# # # while count < 10:
# # #     num = input("Число: ")
# # #     numbers.append(int(num))
# # #     count = count + 1
# # #
# # # one_digit = 0
# # # two_digit = 0
# # #
# # # for num in numbers:
# # #     if num > -10 and num < 10:
# # #         one_digit = one_digit + 1
# # #     elif num > -100 and num < 100:
# # #         two_digit = two_digit + 1
# # #
# # # print("Одноцифрвих чисел:", one_digit)
# # # print("Двоцифрових чиссел:", two_digit)
# #
# #
# # # stash = 0
# # # max_stash_capacity = 30
# # # while stash < max_stash_capacity:
# # #     current_stash_load = 0
# # # max_staht_capacity = 30
# # # while current_stash_load <= max_stash_capacity:
# # #     item_size = int(input('Enter size: '))
# # #     if item_size + current_stash_load <= max_stash_capacity:
# # #         print('OK')
# # #
# # # for _ in range(4):
# # #     print('ok')
# # #
# # # text = input('Enter some text: ')
# # # for vaulue in text:
# # #     print(vaule)
# #
# #
# # def some_func_name():
# #     print('a')
# #     print('b')
# #     print('c')
# #
# #
# # #
# # # some_func_name()
# # # print('hi')
# # # print('hello')
# # # some_func_name()
# # #
# # #
# # # def say_hello():
# # #     print('hello my friend')
# # #
# # #
# # #
# # # #
# # # #     say_hello()
# # # #
# # #
# # #
# # #
# # #
# # # def func():
# # #     b = 3
# # #     a = 1
# # #     print(a)
# # #     print(b)
# # #
# # #
# # # a = 2
# # # func()
# # #
# # #
# # #
# # #
# # #
# # # for i in range(3):
# # # #     print(i)
# # #
# # #
# # # print(i)
# # #
# # #
# # # def get_my_name():
# # #     name = 'slavik'
# # #     surname = 'volia'
# # #     return name, surname
# # #
# # # #
# # # #
# # # # res = get_my_name()
# # # # print(res[0])
# # # # print(res[1])
# # # #
# # # #
# # # #
# # # # numbers = [3, 1, 2]
# # # #
# # # # for num in numbers:
# # # #     print('*' * num)
# # # #
# # # #
# # # # def get_sum(a,b=4):
# # # #     return a = b
# # # #
# # # #
# # # #
# # # # get_sum(4)
# # # # print(res)
# # # #
# # # #
# # # # Stepan
# # # # Olivia
# # # #
# # # # ->
# # # #
# # # #
# # # #  1. syepan
# # # #  2. Olivia
# # #
# # #
# # # def get_text(name_1, name_2):
# # #     return (f'1. {name_1}\n2. {name_2}')
# # #     # return '1. ' + name_1
# # #
# # #
# # #
# # #
# # # res = get_text('stepan', 'Olivia')
# # # print(res)
# # #
# # #
# # # 3 hello
# # #
# # # hello
# # # hello
# # # hello
# # #
# # # print('hello\n' * 3)
# # #
# # #
# # # s = 'hello\nhello\nhello\n'
# # # return s
# # #
# # # def create_sentence(count, word):
# # #     s = ''
# # #     for _ in renge(count):
# # #         s += f'{word}\n'
# # #         return s
# # #
# # #
# # #     print(create_sentence(2, 'hi'))
# # # #
# # #
# # #
# # # def max_number(a, b):
# # #     if a > b:
# # #         return a
# # #     return b
# # #
# # # def word_length(word):
# # #     return len(word)
# # #
# # # a = int(input())
# # # b = int(input())
# # #
# # # print(max_number(a, b))
# # #
# # # word = input()
# # # print(word_length(word))
# #
# # # def replenish():
# # #     global atm_balance, user_balance
# # #     amount = input('\n*** AMOUNT ***\nEnter amount: ')
# # #     if amount.isdigit() and int(amount) > 0:
# # #      user_balance += int(amount)
# # #     atm_balance += int(amount)
# # #     print('\n\tSUCCESSFUL!\n')
# # #     else:
# # #     print('\n\INVALID VALUE\n')
# # #
# # #     def show_balance():
# # #         print (f'\n\t ON YOUR BALANCE: {user_balance} uah. \n')
# # #
# # # atm_balance = 1200
# # # user_balance = 200
# # #
# # # while True:
# # #     choice = input('1 - REPLENISH\n2 - WITHDRAW\3 - BALANCE\n0 - EXIT\nEnter choice: ')
# # #     if choice.isdigit() and 0 <= int(choice) <= 3:
# # #         if choice == '1':
# # #             replenish()
# # #         elif choice == 3:
# # #             show_balance()
# #
# # #
# # # from tkinter import *
# # #
# # # root = Tk()
# # # tet = Label(text='Hello world!')
# # #
# # #
# # # text.pack()
# # # root.mainloop()
# #
# # def max_number(a, b):
# #     if a > b:
# #         return a
# #     else:
# #         return b
# #
# # def multiplication_table(n):
# #     result = ""
# #     for i in range(1, 10):
# #         result = result + str(n) + " * " + str(i) + " = " + str(n * i) + "\n"
# #     return result
# #
# # num1 = input("Введіть перше число: ")
# # num2 = input("Введіть друге число: ")
# #
# # num1 = int(num1)
# # num2 = int(num2)
# #
# # bigger = max_number(num1, num2)
# #
# # print("Більше число: " + str(bigger))
# #
# # num3 = input("Введіть число для таблички множення: ")
# #
# # num3 = int(num3)
# #
# # table = multiplication_table(num3)
# #
# # print(table)
# #
# # import tkinter as tk
# # import random
# #
# # score = 0
# #
# #
# # def move_button():
# #     if time_left.get() > 0:
# #         x = random.randint(50, 350)
# #         y = random.randint(50, 350)
# #         button.place(x=x, y=y)
# #
# #
# # def update_score():
# #     global score
# #     if time_left.get() > 0:
# #         score += 1
# #         score_label.config(text=f"Points: {score}")
# #         move_button()
# #
# #
# # def countdown():
# #     if time_left.get() > 0:
# #         time_left.set(time_left.get() - 1)
# #         time_label.config(text=f'Time left: {time_left.get()} seconds')
# #         game.after(1000, countdown)
# #     else:
# #         button.place_forget()
# #         label.config(text="Game over!")
# #
# #
# # def start_game():
# #     global score
# #     score = 0
# #     time_left.set(30)
# #     score_label.config(text='Points: 0')
# #     label.config(text="Press button faster")
# #     button.place(x=200, y=200)
# #     countdown()
# #
# #
# # game = tk.Tk()
# #
# # game.title('Reaction test')
# #
# # game.geometry("400x400+500+200")
# #
# # time_left = tk.IntVar(value=30)
# #
# # label = tk.Label(game, text="press start to start the game")
# # label.pack()
# #
# # time_label = tk.Label(game, text=f"Time left: {time_left.get()} seconds")
# # time_label.pack()
# #
# # score_label = tk.Label(game, text=f"Score:")
# # score_label.pack()
# #
# # button = tk.Button(game, text="Click!", command=update_score)
# #
# #
# #
# # start_button = tk.Button(game , text="Start!" , command=start_game)
# # start_button.pack()
# #
# #
# #
# #
# #
# #
# # game.mainloop()
# #
# # import tkinter as tk
# # import random
# #
# # score = 0
# #
# #
# # def move_button():
# #     if time_left.get() > 0:
# #         x = random.randint(50, 350)
# #         y = random.randint(50, 350)
# #         button.place(x=x, y=y)
# #
# #
# # def update_score():
# #     global score
# #     if time_left.get() > 0:
# #         score += 1
# #         score_label.config(text=f"Points: {score}")
# #         move_button()
# #
# #
# # def countdown():
# #     if time_left.get() > 0:
# #         time_left.set(time_left.get() - 1)
# #         time_label.config(text=f'Time left: {time_left.get()} seconds')
# #         game.after(1000, countdown)
# #     else:
# #         button.place_forget()
# #         label.config(text="Game over!")
# #
# #
# # def start_game():
# #     global score
# #     score = 0
# #     time_left.set(30)
# #     score_label.config(text='Points: 0')
# #     label.config(text="Press button faster")
# #     button.place(x=200, y=200)
# #     countdown()
# #
# #
# # game = tk.Tk()
# #
# # game.title('Reaction test')
# #
# # game.geometry("400x400+500+200")
# #
# # time_left = tk.IntVar(value=30)
# #
# # label = tk.Label(game, text="press start to start the game")
# # label.pack()
# #
# # time_label = tk.Label(game, text=f"Time left: {time_left.get()} seconds")
# # time_label.pack()
# #
# # score_label = tk.Label(game, text=f"Score:")
# # score_label.pack()
# #
# # button = tk.Button(game, text="Click!", command=update_score)
# #
# # start_button = tk.Button(game, text="Start!", command=start_game)
# # start_button.pack()
# #
# # game.mainloop()
#
#
#
# # from tkinter import *
# #
# # def test_func():
# #
# #     if user_login.get() == 'abc@' and user_password.get() == 'ab12':
# #
# # root.config(bg='green')
# #
# # else:
# #
# # root.config(bg='red')
# #
# # user_login.delete(0, END)
# #
# # ser_password.delete(0, END)
# #
# # root = Tk()
# #
# # root.option_add('*Font', ('Arial', 18))
# #
# # root.geometry ('300x200')
# #
# # text Label(text='...')
# #
# # user_login = Entry(width=14)
# #
# # user_password Entry(width=14)
# #
# # btn = Button(text='Login', width=14, command=test_func)
# #
# # text.pack()
# #
# # user_login.pack(pady=10)
# #
# # user_password.pack(pady=10)
# #
# # btn.pack()
# #
# # root.mainloop()
# #
# #
# #
# # from tkinter import *
# #
# # def func(obj):
# #
# # btn_text = obj.widget['text']
# #
# # print(btn_text)
# #
# # root = Tk()
# #
# # root.option_add('*Font', ('Arial', 20))
# #
# # btn_1 = Button(text='1')
# #
# # btn_2 = Button(text='2')
# #
# # btn_3 = Button(text='3')
# #
# # btn_1.bind('<Button-1>', func)
# #
# # btn_2.bind('<Button-1>', func)
# #
# # btn_3.bind('<Button-1>', func)
# #
# # btn_1.pack()
# #
# # btn_2.pack()
# #
# # btn_3.pack()
# #
# # root.mainloop()
# #
# #
# #
# #
# # from tkinter import *
# #
# # def func(obj):
# #
# #     btn_text = obj.widget['text']
# #
# # if btn_text == '1':
# #
# #     obj.widget.config(bg='red')
# #
# # elif btn_text == '2':
# #
# #     obj.widget.config(bg='yellow')
# #
# # else:
# #
# #     obj.widget.config(bg='green')
# #
# # print(btn_text)
# #
# # root = Tk()
# #
# # root.option_add('*Font', ('Arial', 20))
# #
# # btn_1= Button(text='1')
# #
# # btn_2= Button(text='2')
# #
# # btn_3= Button(text='3')
# #
# # btn_1.bind('<Button-1>', func)
# #
# # btn_2.bind('<Button-1>', func)
# #
# # btn_3.bind('<Button-1>', func)
# #
# # btn_1.pack()
# #
# # btn_2.pack()
# #
# # btn_3.pack()
# #
# # root.mainloop()
#
# # import random
# #
# # balance = 100
# #
# # def add_bonus():
# #     if random.random() < 0.2:
# #         return random.randint(1, 3)
# #     return 0
# #
# # balance += add_bonus()
# #
# # print(f"Ваш баланс: {balance} грн")
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
# #
# # import tkinter as tk
# #
# # def color():
# #     window.config(bg=entry.get())
# #
# # window = tk.Tk()
# # window.geometry("300x200")
# #
# # entry = tk.Entry(window)
# # entry.pack()
# #
# # btn = tk.Button(window, text="ok", command=color)
# # btn.pack()
# #
# # window.mainloop()
# #
# # import tkinter as tk
# # import random
#
#
# class Game:
#     def __init__(self, root):
#         self.root = root
#         self.root.title("Гра")
#         self.root.geometry("300x200")
#         self.root.configure(bg="lightgray")
#
#         self.score = 0
#         self.max_score = 0
#
#         self.label_score = tk.Label(root, text=f"Бали: {self.score}", font=("Arial", 14), bg="lightgray")
#         self.label_score.pack(pady=5)
#
#         self.label_max_score = tk.Label(root, text=f"Макс. бали: {self.max_score}", font=("Arial", 14), bg="lightgray")
#         self.label_max_score.pack(pady=5)
#
#         self.button1 = tk.Button(root, text="1", font=("Arial", 14), width=5, command=lambda: self.check(1))
#         self.button1.pack(pady=5)
#
#         self.button2 = tk.Button(root, text="2", font=("Arial", 14), width=5, command=lambda: self.check(2))
#         self.button2.pack(pady=5)
#
#         self.reset_button = tk.Button(root, text="Скинути", font=("Arial", 14), width=8, command=self.reset)
#         self.reset_button.pack(pady=5)
#
#     def check(self, choice):
#         generated = random.randint(1, 2)
#         if generated == 2 and choice == 2:
#             self.score = 0
#             self.root.configure(bg="red")
#             self.root.after(500, lambda: self.root.configure(bg="lightgray"))
#         else:
#             self.score += 1
#             self.max_score = max(self.max_score, self.score)
#
#         self.label_score.config(text=f"Бали: {self.score}")
#         self.label_max_score.config(text=f"Макс. бали: {self.max_score}")
#
#     def reset(self):
#         self.score = 0
#         self.label_score.config(text=f"Бали: {self.score}")
#         self.root.configure(bg="lightgray")
#
#
#     root = tk.Tk()
#     Game(root)
#     root.mainloop()


#
#
# import tkinter as tk
#
# def color():
#     window.config(bg=entry.get())
#
# window = tk.Tk()
# window.geometry("300x200")
#
# entry = tk.Entry(window)
# entry.pack()
#
# btn = tk.Button(window, text="ок", command=color)
# btn.pack()
#
# window.mainloop()


import tkinter as tk


def kupyty():
    tovar = var.get()
    kilkist = int(entry.get())
    if tovary[tovar] >= kilkist:
        tovary[tovar] -= kilkist
        label.config(text=str(tovary))


window = tk.Tk()
window.geometry("300x200")

tovary = {"яблуко": 10, "банан": 8, "апельсин": 15, "груша": 5}

var = tk.StringVar(window)
var.set(list(tovary.keys())[0])

menu = tk.OptionMenu(window, var, *tovary.keys())
menu.pack()

entry = tk.Entry(window)
entry.pack()

btn = tk.Button(window, text="купити", command=kupyty)
btn.pack()

label = tk.Label(window, text=str(tovary))
label.pack()

window.mainloop()
