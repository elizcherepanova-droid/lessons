# a = input()
# print(a)
# from curses.ascii import isdigit
# from functools import reduce

# f = (print)
# f("hello")

# def send_mail():
#     text = "Здравствуйте!"
#     print(text)
#
#
# send_mail()
# Alt + Ctrl + L - для привденеия отступа к стандарту

# def send_mail(from_name):
#     text = f"""Уважаемый, Сергей Балакирев!
# Я так и не понял, что такое функция.
# Объясните лучше!
# Ваш, навсегда {from_name}!""" # from_name - параметр
#     print(text)


# send_mail("Ivan")
# send_mail("Petr") #Petr/Ivan - аргументы


# def get_sqrt(x):
#     res = None if x < 0 else x ** 0.5
#     # print(x)
#     return res, x
# # функция свою работу останавливает, как только встречает первый return
# a, b = get_sqrt(49)
# print(a, b)

# вывести только четные числа
# def even(x):
#     return x % 2 == 0
#
#
# for i in range(1, 20):
#     if even(i):
#         print(i)

# def get_V(a, b, c):
#     print(f"a = {a}, b = {b}, c = {c}")
#     return a * b * c
#
#
# # v = get_V(b=1, a=2, c=3) #именованные объекты
# v = get_V(1, c=2, b=3)
# print(v)

# формальные параметры?


# def os_path(*args):
#     path = "\\".join(args)
#     return path
#
#
# p = os_path("F:\\~stepik.org", "Добрый, добрый Python (Питон)", "39\\p39. Функции.docx")
# print(p)

# def compare_str(s1, s2, reg=False, trim=True):
#     if reg:
#         s1 = s1.lower()
#         s2 = s2.lower()
#     if trim:
#         s1 = s1.strip()
#         s2 = s2.strip()
#
#     return s1 == s2
#
# a = compare_str
# print(a("hello", "hello"))
# print(compare_str("Python ", "  Python", trim=False))
# print(compare_str("Python", "PYTHON", True, False))


# def p_arg(a, b, *args):
# res = 1
# for el in args:
#     res *= el
# return a, b, args


# print(p_arg(1, 2, 3, 4, 6, 8))
# print(p_arg(1, 2, 5))


# def simple(k, *args, **kwargs):
#     return k, args, kwargs


# print(simple(4, 5, 2, a=1, b=2, c=4, f=5))


# def os_path(*args, **kwargs):
#     path = kwargs['sep'].join(args)
#     return path
#
#
# print(os_path("F:\\~stepik.org",
#             "Добрый, добрый Python (Питон)",
#             "39\\p39. Функции.docx",
#             sep='/', trim=True
#             ))


# x = 1024
#
# def func():
#     x = 4
#
# x = 0
# func()
# print(x)

# сумма факториалов
# def factorial(a, b, n=1):
#     k = 0
#     for i in range(a, b+1):
#         for j in range(1, i+1):
#             n *= j
#         k += n
#     n = 0
#     return k
#
#
# a = int(input())
# b = int(input())
#
# print(factorial(a, b))

# def fancy(length, char1='-', char2='*'):
#     return (char1 + char2) * length + char1
#
#
# print(fancy(3, '.')) # передаваемые аргументы в приоритете, чем те, которые по умолчанию


# def matrix(n=0, m = None, value = None):
#     if n == 0:
#         return n
#
#
# print(matrix())
# print(matrix(3))
# print(matrix(2, 5))
# print(matrix(3, 4, 9))


# def check_variable(per):
#     neg_answ = "Нельзя использовать"
#     if per[0].isdigit():
#         return neg_answ
#     for el in per:
#         if el.isdigit() or el.isdigit() or el == "_":
#             continue
#         return neg_answ
#
#     return "Можно использовать"
#
#
# while True:
#     per = input()
#     if per == "Поработали, и хватит":
#         break
#     else:
#        print(check_variable(per))


# def count_args(*args):
#     return len(args)
#
#
# print(count_args('stepik', 'beegeek'))
# print(count_args([], (''), 'a', 12, False))


# def sq_sum(*args):
#     return sum([x ** 2 for x in args])
#
#
# print(sq_sum(1, 2, 3))
# print(sq_sum(1, 2, 3, 4, 5, 6, 7, 8, 9, 10))


# def mean(*args):
#     l = []
#     for el in args:
#        if type(el) in [int, float]:
#            l.append(el)
#     return 0.0 if len(l) == 0 else sum(l) / len(l)
#
#
# print(mean())
# print(mean(7))
# print(mean(1.5, True, ['stepik'], 'beegeek', 2.5, (1, 2)))
# print(mean(True, ['stepik'], 'beegeek', (1, 2)))
# print(mean(-1, 2, 3, 10, ('5')))
# print(mean(1, 2, 3, 4, 5, 6, 7, 8, 9, 10))


# def info_kwargs(**kwargs):
#     ks = sorted(kwargs.keys())
#     for k in ks:
#         print(f'{k}: {kwargs[k]}')

#
# def greet(a, *args):
#     if not args:
#         return (f'Hello, {a}!')
#     return (f'Hello, {a} and {" and ".join(args)}!')
#
#
# print(greet('Timur'))
# print(greet('Timur', 'Roman'))
# print(greet('Timur', 'Roman', 'Ruslan'))


# def sqr(a):
#     return a**2
#
# def cub(a):
#     return a**3
#
# def sqrt(a):
#     return a**0.5
#
# def mod(a):
#     return a if a>0 else a*-1
#
# def sin(a):
#     from math import sin
#     return sin(a)
#
#
# funcs = {'квадрат': sqr, 'куб': cub, 'корень': sqrt, 'модуль': mod, 'синус': sin}
# num = float(input())
# name = input()
#
# print(funcs[name](num))


# def print_products(*args):
#     sp_pr = []
#     if len(args) >= 1:
#         for prd in args:
#             if type(prd) == str and prd != '':
#                 sp_pr.append(prd)
#         if len(sp_pr) < 1:
#             print('Нет продуктов')
#     for ind in range(len(sp_pr)):
#         print(f'{(sp_pr.index(sp_pr[ind]))+1}) {sp_pr[ind]}')
#
#
# print_products('Бананы', [1, 2], ('Stepik',), 'Яблоки', '', 'Макароны', 5, True)
# print_products([4], {}, 1, 2, {'Beegeek'}, '')


# athletes = [('Дима', 10, 130, 35), ('Тимур', 11, 135, 39), ('Руслан', 9, 140, 33), ('Рустам', 10, 128, 30),
#             ('Амир', 16, 170, 70), ('Рома', 16, 188, 100), ('Матвей', 17, 168, 68), ('Петя', 15, 190, 90)]
#
#
# def srt_name(athletes):
#     return athletes[0]
#
#
# def srt_age(athletes):
#     return athletes[1]
#
#
# def srt_height(athletes):
#     return athletes[2]
#
#
# def srt_weight(athletes):
#     return athletes[3]
#
#
# func_a = {1: srt_name, 2: srt_age, 3: srt_height, 4: srt_weight}
#
# srt_sp = sorted(athletes, key=func_a[int(input())])
# for athl in srt_sp:
#     print(*athl)

# пример
# def is_odd(num):
#     return num % 2
#
#
# def is_word_long(word):
#     return len(word) > 6
#
#
# numbers = list(range(15))
# words = ['В', 'новом', 'списке', 'останутся', 'только', 'длинные', 'слова']
#
#
# print(filter(is_odd, numbers))
# print(filter(is_word_long, words))


# def sqr(a):
#     return a**2
#
# def cub(a):
#     return a**3
#
# def sqrt(a):
#     return a**0.5
#
# def mod(a):
#     return a if a>0 else a*-1
#
# def sin(a):
#     from math import sin
#     return sin(a)

# задачка "Математические функции" через lambda-функцию

# from math import sin
#
# funcs = {'квадрат': lambda a: a**2, 'куб': lambda a: a**3, 'корень': lambda a: a**0.5, 'модуль': lambda a: a if a>0 else a*-1, 'синус': lambda a: sin(a)}
# num = float(input())
# name = input()
#
# print(funcs[name](num))


# def fact(n):
#     if n == 1:
#         return 1
#     return fact(n-1) * n
#
# 3
# fact(2) * 3 = fact(1) * 2 * 3 = 1 * 2 * 3 = 6

# print(round(2.55353463, 1))

# def map(function, items):
#     result = []
#     for item in items:
#         result.append(function(item))
#     return result
#
#
# numbers = [3.56773, 5.57668, 4.00914, 56.24241, 9.01344, 32.12013, 23.22222, 90.09873, 45.45, 314.1528, 2.71828, 1.41546]
#
# print(list(map(lambda x: round(x, 2), numbers)))


# def func_apply(func, num):
#     result = []
#     for item in num:
#         new_num = func(item)
#         result.append(new_num)
#
#     return result
#
# def add3(x):
#     return x + 3
#
#
# def mul7(x):
#     return x * 7
#
#
# print(func_apply(mul7, [1, 2, 3, 4, 5, 6]))
# print(func_apply(add3, [1, 2, 3, 4, 5, 6]))
# print(func_apply(str, [1, 2, 3, 4, 5, 6]))

# def generator_square_polynom(a, b, c):
#     def square_polynom(x):
#         return a*x**2 + b*x + c
#     return square_polynom
#
#
# print(generator_square_polynom(1, 2, 4)(3))

# a = int(input())
# if a == 5:
#     raise Exception("Number not 5")

# from functools import reduce

# data = [['Tokyo', 35676000, 'primary'],
#         ['New York', 19354922, 'nan'],
#         ['Mexico City', 19028000, 'primary'],
#         ['Mumbai', 18978000, 'admin'],
#         ['Sao Paulo', 18845000, 'admin'],
#         ['Delhi', 15926000, 'admin'],
#         ['Shanghai', 14987000, 'admin'],
#         ['Kolkata', 14787000, 'admin'],
#         ['Los Angeles', 12815475, 'nan'],
#         ['Dhaka', 12797394, 'primary'],
#         ['Buenos Aires', 12795000, 'primary'],
#         ['Karachi', 12130000, 'admin'],
#         ['Cairo', 11893000, 'primary'],
#         ['Rio de Janeiro', 11748000, 'admin'],
#         ['Osaka', 11294000, 'admin'],
#         ['Beijing', 11106000, 'primary'],
#         ['Manila', 11100000, 'primary'],
#         ['Moscow', 10452000, 'primary'],
#         ['Istanbul', 10061000, 'admin'],
#         ['Paris', 9904000, 'primary']]
#
# cities = list(sorted(map(lambda lst: lst[0], filter(lambda lst: lst[1] > 10**7 and lst[2] == 'primary', data))))
# print(reduce(lambda x, y: x + ", " + y, cities[1:], f'Cities: {cities[0]}'))


# func = lambda x: True if x % 13 == 0 or x % 19 ==0 else False
#
#
# print(func(19))
# print(func(13))
# print(func(20))
# print(func(15))
# print(func(247))


# func = lambda x: True if x[0].lower() == 'a' and x[-1].lower() == 'a' else False
#
#
# print(func('abcd'))
# print(func('bcda'))
# print(func('abcda'))
# print(func('Abcd'))
# print(func('bcdA'))
# print(func('abcdA'))


# is_non_negative_num = lambda x: True if x[0] != '-' and x.replace('.', '').isdigit() and x.count(".") < 2 else False
#
# print(is_non_negative_num('10.34ab'))
# print(is_non_negative_num('10.45'))
# print(is_non_negative_num('-18'))
# print(is_non_negative_num('-34.67'))
# print(is_non_negative_num('987'))
# print(is_non_negative_num('abcd'))
# print(is_non_negative_num('123.122.12'))
# print(is_non_negative_num('123.122'))


# is_num = lambda x: x.replace("-","").replace(".", "").isdigit() if (x[0] == "-") or ("." in x) else x.isdigit()

# is_num = lambda x: True if x[0] == '-' else x.isdigit() and x.replace(".","", 1).replace().isdigit()

# is_num = lambda x: x.replace("-","", 1).replace(".", "", 1).isdigit() if (x[0] in ("-", ".")) or ("." in x) else x.isdigit()
# is_num = lambda x: False if not x.isdigit() or x[0] == "." or x.count("-") > 1 else x.replace(".", "").replace("-", "").isdigit()
#
# print(is_num('10.34ab'))
# print(is_num('10.45'))
# print(is_num('-18'))
# print(is_num('-34.67'))
# print(is_num('987'))
# print(is_num('abcd'))
# print(is_num('123.122.12'))
# print(is_num('-123.122'))
# print(is_num('--13.2'))
# print(is_num('1-1'))
# print(is_num('.-95'))


# False
# True
# True
# True
# True
# False
# False
# True
# False -
# False


# def shift_list(lst, shift):
#     a = lst[:-shift]
#     # b = lst[shift:]
#     return a
#
#
# lst = list(map(int, input()))
# shift = int(input())
#
# print(shift_list(lst, shift))

# def shift_list(lst, shift):
#     if shift > 0:
#         shift %= len(lst)
#     else:
#         shift = abs(shift) % len(lst) * -1
#     a = lst[:-shift]
#     b = lst[-shift:]
#     return b + a
#
#
# print(*shift_list(list(map(int, input().split())), int(input())))


# def shift_pos(lst):
#     tmp = lst[-1]
#     for i in range(len(lst) - 1, 0, -1):
#         lst[i] = lst[i - 1]
#     lst[0] = tmp
#     return lst
#
#
# def shift_neg(lst):
#     tmp = lst[0]
#     for i in range(0, len(lst) - 1):
#         lst[i] = lst[i + 1]
#     lst[-1] = tmp
#     return lst
#
#
# def shift_list(lst, shift):
#     pos = True
#     if shift > 0:
#         shift %= len(lst)
#     else:
#         shift = abs(shift) % len(lst)
#         pos = False
#
#     for _ in range(shift):
#         lst = shift_pos(lst) if pos else shift_neg(lst)
#
#     return lst
#
#
# print(*shift_list(list(map(int, input().split())), int(input())))

# words = ['beverage', 'monday', 'abroad', 'bias', 'abuse', 'abolish', 'abuse', 'abuse', 'bid', 'wednesday', 'able',
#          'betray',
#          'accident', 'abduct', 'bigot', 'bet', 'abandon', 'besides', 'access', 'friday', 'bestow', 'abound', 'absent',
#          'beware',
#          'abundant', 'abnormal', 'aboard', 'about', 'accelerate', 'abort', 'thursday', 'tuesday', 'sunday', 'berth',
#          'beyond',
#          'benevolent',
#          'abate', 'abide', 'bicycle', 'beside', 'accept', 'berry', 'bewilder', 'abrupt', 'saturday', 'accessory',
#          'absorb']
#
# print(*sorted(filter(lambda w: len(w) == 6, words)))

# numbers = [46, 61, 34, 17, 56, 26, 93, 1, 3, 82, 71, 37, 80, 27, 77, 94, 34, 100, 36, 81, 33, 81, 66, 83, 41, 80, 80,
#            93, 40, 34, 32, 16, 5, 16, 40, 93, 36, 65, 8, 19, 8, 75, 66, 21, 72, 32, 41, 59, 35, 64, 49, 78, 83, 27, 57,
#            53, 43, 35, 48, 17, 19, 40, 90, 57, 77, 56, 80, 95, 90, 27, 26, 6, 4, 23, 52, 39, 63, 74, 15, 66, 29, 88, 94,
#            37, 44, 2, 38, 36, 32, 49, 5, 33, 60, 94, 89, 8, 36, 94, 46, 33]
#
#
# print(*map(lambda c: c//2 if c % 2 == 0 else c,   filter(lambda x: x <= 47 or (x > 47 and x % 2 == 0), numbers)))


# 15.8 Анонимные функции. Часть 2
# data = [(19542209, 'New York'), (4887871, 'Alabama'), (1420491, 'Hawaii'), (626299, 'Vermont'),
#         (1805832, 'West Virginia'), (39865590, 'California'), (11799448, 'Ohio'), (10711908, 'Georgia'),
#         (10077331, 'Michigan'), (10439388, 'Virginia'), (7705281, 'Washington'), (7151502, 'Arizona'),
#         (7029917, 'Massachusetts'), (6910840, 'Tennessee')]
#
#
# srt_data = sorted(data, key=lambda x: x[1][-1], reverse=True)
# for i in range(len(srt_data)):
#     print(f'{srt_data[i][1]}: {srt_data[i][0]}')


# data = ['год', 'человек', 'время', 'дело', 'жизнь', 'день', 'рука', 'раз', 'работа', 'слово', 'место', 'лицо', 'друг',
#         'глаз', 'вопрос', 'дом', 'сторона', 'страна', 'мир', 'случай', 'голова', 'ребенок', 'сила', 'конец', 'вид',
#         'система', 'часть', 'город', 'отношение', 'женщина', 'деньги']
#
#
# srt_data = sorted(data)
# print(" ".join(sorted(srt_data, key = lambda x: len(x))))

# mixed_list = ['tuesday', 'abroad', 'abuse', 'beside', 'monday', 'abate', 'accessory', 'absorb', 1384878, 'sunday',
#               'about', 454805, 'saturday', 'abort', 2121919, 2552839, 977970, 1772933, 1564063, 'abduct', 901271,
#               2680434, 'bicycle', 'accelerate', 1109147, 942908, 'berry', 433507, 'bias', 'bestow', 1875665, 'besides',
#               'bewilder', 1586517, 375290, 1503450, 2713047, 'abnormal', 2286106, 242192, 701049, 2866491, 'benevolent',
#               'bigot', 'abuse', 'abrupt', 343772, 'able', 2135748, 690280, 686008, 'beyond', 2415643, 'aboard', 'bet',
#               859105, 'accident', 2223166, 894187, 146564, 1251748, 2851543, 1619426, 2263113, 1618068, 'berth',
#               'abolish', 'beware', 2618492, 1555062, 'access', 'absent', 'abundant', 2950603, 'betray', 'beverage',
#               'abide', 'abandon', 2284251, 'wednesday', 2709698, 'thursday', 810387, 'friday', 2576799, 2213552,
#               1599022, 'accept', 'abuse', 'abound', 1352953, 'bid', 1805326, 1499197, 2241159, 605320, 2347441]
#
# print(max(filter(( lambda key: type(key) == int), mixed_list)))


# mixed_list = ['beside', 48, 'accelerate', 28, 'beware', 'absorb', 'besides', 'berry', 15, 65, 'abate', 'thursday', 76,
#               70, 94, 35, 36, 'berth', 41, 'abnormal', 'bicycle', 'bid', 'sunday', 'saturday', 87, 'bigot', 41, 'abort',
#               13, 60, 'friday', 26, 13, 'accident', 'access', 40, 26, 20, 75, 13, 40, 67, 12, 'abuse', 78, 10, 80,
#               'accessory', 20, 'bewilder', 'benevolent', 'bet', 64, 38, 65, 51, 95, 'abduct', 37, 98, 99, 14, 'abandon',
#               'accept', 46, 'abide', 'beyond', 19, 'about', 76, 26, 'abound', 12, 95, 'wednesday', 'abundant', 'abrupt',
#               'aboard', 50, 89, 'tuesday', 66, 'bestow', 'absent', 76, 46, 'betray', 47, 'able', 11]
#
# srt_num = sorted(filter(lambda x: type(x) == int, mixed_list))
# srt_wrd = sorted(filter(lambda w: type(w) == str, mixed_list))
# print(*srt_num, *srt_wrd)


# rgb = list(map(int, input().split()))
# print(*list(map(lambda x: 255-x,list(map(int, input().split())))))

# data = ['год', 'человек', 'время', 'дело', 'жизнь', 'день', 'рука', 'раз', 'работа', 'слово', 'место', 'лицо', 'друг',
#         'глаз', 'вопрос', 'дом', 'сторона', 'страна', 'мир', 'случай', 'голова', 'ребенок', 'сила', 'конец', 'вид',
#         'система', 'часть', 'город', 'отношение', 'женщина', 'деньги']

# srt_data = sorted(data)
# print(" ".join(sorted(data, key=lambda x: (len(x), x))))
# (7, год) (7. человек)

# mixed_list = ['beside', 48, 'accelerate', 28, 'beware', 'absorb', 'besides', 'berry', 15, 65, 'abate', 'thursday', 76,
#               70, 94, 35, 36, 'berth', 41, 'abnormal', 'bicycle', 'bid', 'sunday', 'saturday', 87, 'bigot', 41, 'abort',
#               13, 60, 'friday', 26, 13, 'accident', 'access', 40, 26, 20, 75, 13, 40, 67, 12, 'abuse', 78, 10, 80,
#               'accessory', 20, 'bewilder', 'benevolent', 'bet', 64, 38, 65, 51, 95, 'abduct', 37, 98, 99, 14, 'abandon',
#               'accept', 46, 'abide', 'beyond', 19, 'about', 76, 26, 'abound', 12, 95, 'wednesday', 'abundant', 'abrupt',
#               'aboard', 50, 89, 'tuesday', 66, 'bestow', 'absent', 76, 46, 'betray', 47, 'able', 11]

# srt_num = sorted(filter(lambda x: type(x) == int, mixed_list))
# srt = sorted(mixed_list, key=lambda w: (type(w) != int, w))
# print(*srt)


# print(all([]))

# abscissas = list(map(float,input().split(" ")))
# ordinates = list(map(float,input().split(" ")))
# applicates = list(map(float,input().split(" ")))
#
# print(all(map(lambda x: (x[0]**2 + x[1]**2 + x[2]**2) <= 4, zip(abscissas, ordinates, applicates))))


# print(all(map(lambda x: x.isdigit() and 0<=int(x)<=255, list(input().split(".")))))

# a, b = int(input()), int(input())
# print(*[i for i in [j for j in range(a, b+1) if "0" not in str(j)] if all([True  if i % int(d) == 0 else False for d in str(i)])])


# a, b = int(input()), int(input())
# filter_l = []
#
# for i in range(a, b+1):
#     if 0 < i <= 9:
#         filter_l.append(i)
#         continue
#     if '0' in str(i):
#         continue
#     tmp = []
#     for d in str(i):
#         if i % int(d) == 0:
#             tmp.append(True)
#         else:
#             tmp.append(False)
#     if all(tmp):
#         filter_l.append(i)
# print(*filter_l)


# paswrd = list(input())
#
# print("YES" if all([len(paswrd) >= 7, any(map(lambda x: x.isdigit(), paswrd)),
#                     any(map(lambda x: x.isupper(), paswrd)), any(map(lambda x: x.islower(), paswrd))]) else "NO")

# a = int(input())
# s = 0
# while a > 0:
#     s += a % 10
#     a //= 10
#     print(s)
#     print(a)

# a = int(input())
# print(sum(map(int, list(str(a)))))


# 3248
# 8
# 324
# 24
# 2 // 10 = 0

# all_list = []
#
# for _ in range(int(input())):
#     any_list = []
#     for __ in range(int(input())):
#         any_list.append(True if input().split()[1] == '5' else False)
#     all_list.append(any(any_list))
# print(all(all_list))


# num = input().split()
#
# print(*sorted(num, key = (lambda x: (sum(map(int, list(x))), num))))

# num = sorted(tuple(map(int,input().split())))
# print(*sorted(num, key = (lambda x: sum(int(x)), num)))


# def del_simb(stroka):
#     unic_str = []
#     for w in stroka:
#         if w not in unic_str:
#             unic_str.append(w)
#     return "".join(unic_str)
#
# print(del_simb(input()))


# def next_ser(num, curs):
#     print(len(num))
#     num.add(curs)
#     ind_ser = sorted(list(num)).index(curs)+1
#     return sorted(list(num))[ind_ser]
#
#
#
# print(next_ser(set(map(int, input().split(", "))), int(input())))

# num = list(sorted(tuple(map(int,input().split()))))
#
# print(*num)
# print(list(map(lambda x: sum(x), num), num))

# num = sorted(list(input().split()))
#
# print(*sorted(num, key = (lambda x: (sum(map(int, x)), int(x)))))

# a = input().split()
#
# def get_weight(*args):
#     s = 0
#     for num in args:
#         s += num
#     if s < max_weight:
#         return 'Повезло'
#     else:
#         return 'Не повезло'
#
# nums = map(float, input().split())
# max_weight = int(input())
# print(get_weight(*nums))


# def get_winner(a, b, c, d=0, e=0):
#
#     return a , b, c, d, e
#
#
# print(get_winner(*list(map(int,input().split()))))

# Sample Input:
# bugs, features, design, test
# Добавить в bugs: исправить верстку блока
# Добавить в features: добавить рекламу
# Добавить в bugs: улучшить валидацию формы
# Убрать задание из bugs
# Добавить в design: увеличить логотип
# Убрать задание из features
# Добавить в design: изменить цвет у footer
# Добавить в features: добавить испанский язык
# Убрать задание из design
# Добавить в bugs: поправить добавление в корзину
# Добавить в design: увеличить шрифт на главной
# Убрать задание из design
# Релиз!
# Sample Output:
#
# поправить добавление в корзину
# добавить испанский язык
# увеличить логотип
# Все исправлено

# https://stepik.org/lesson/243400/step/3?unit=215746
# d = {group: [] for group in input().split(", ")}
# while True:
#     a = input()
#     if a == 'Релиз!':
#         break
#     if a.startswith("Добавить"):
#         a = a.split(": ")
#         d[a[0].split()[-1]].append(a[-1])
#     elif a.startswith("Убрать"):
#         d[a.split()[-1]].pop()
#
# for lst in d.values():
#     print(lst[-1] if lst else "Все исправлено!!!!!!!!!!")

# Добавить: обговорить сроки с командой разработки. 15:41
# Выполнить: поговорить о повышении. 14:15
# Добавить: провести собеседование. 16:00
# Добавить: договориться о поставках на завтра. 12:59
# Добавить: поговорить о повышении. 16:27

#v_1.0
# todo_dict = {}
# for _ in range(int(input())):
#     act = (input().split())
#     time = int(act[-1][:2])*60 + int(act[-1][3:])
#     if act[0] == 'Добавить:':
#         todo_dict[time] = str(" ".join(act[1:-1:]))
# # print(todo_dict)
#     elif act[0] == 'Выполнить:':
#         todo_dict.pop((list(todo_dict.values()).index(" ".join(act[1:-1:]))))
# print((", ".join(todo_dict.values()).replace(".","")))

# todo_dict = {}
# for _ in range(int(input())):
#     act = (input().split())
#     time = int(act[-1][:2])*60 + int(act[-1][3:])
#     todo_dict[time] = [*act[:1], str(" ".join(act[1:-1:]))]
# srt_dict = dict(sorted(todo_dict.items()))
# print(srt_dict)
# for k, val in srt_dict.items():
#     if 'Выполнить:' in val:
#         act_2 = val[1:]
#         for k2, v2 in srt_dict.items():
#             if v2[1:] == act_2:
#                 srt_dict.pop(k2)
# # srt_dict.pop((srt_dict[act_2]))
# print(srt_dict)
# print((", ".join(todo_dict.values()).replace(".","")))


# add = []
# done = []
# for _ in range(int(input())):
#     act = input()
#     act_lst = act.split()
#     time = int(act_lst[-1][:2])*60 + int(act_lst[-1][3:])
#     action = str(" ".join(act_lst[1:-1:]))[:-1]
#     if act.startswith("Добавить"):
#         add.append((action, time))
#     elif act.startswith("Выполнить"):
#         done.append((action, time))
#
#
# for d in done:
#     for i in range(len(add)):
#         if d[0] == add[i][0] and d[1] > add[i][1]:
#             add.pop(i)
#             break
#
# print(", ".join([t[0] for t in sorted(add, key = lambda x: x[1])]))


# a + (b - c) * d —> в a b c - d * +
# 500 12 10 - 5 * +
# v = input().split()
# stack = []
# for el in v:
#     if el in "+-*/":
#         b = stack.pop()
#         a = stack.pop()
#         if el == "+":
#             stack.append(a+b)
#         elif el == "-":
#             stack.append(a-b)
#         elif el == "*":
#             stack.append(a*b)
#         elif el == "/":
#             stack.append(a/b)
#     else:
#         stack.append(int(el))
# print(stack[0])
#
# from fractions import Fraction
# from math import factorial
#
# n = int(input())
#
# r = 0
# for i in range(1, n+1):
#     r += Fraction(1, factorial(i))
#
# print(r)

# import math
# from fractions import Fraction
#
# n = int(input())
# frac = []
# for a in range(1, n+1):
#     for b in range(1, (n-a)+1):
#        if a+b == n and a<b and math.gcd(a, b) == 1:
#            frac.append(Fraction(a, b))
# print(max(frac))


import math
# from fractions import Fraction
#
# n = int(input())
# f = []
# for a in range(1, n+1):
#     for b in range(1, n+1):
#         if 1 > a/b > 0:
#             f.append((Fraction(a, b)))
# f_set = set(f)
# sort_f = sorted(list(f_set), key = lambda x: float(x))
# for fr in sort_f:
#     print(f'{fr.numerator}/{fr.denominator}')