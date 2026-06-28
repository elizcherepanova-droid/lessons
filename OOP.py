# from csv import DictReader
# from curses import start_color
# from time import sleep


# class Car:
#     '''Class Car Test'''
#     TEST = "test"
#     def __init__(self, model, color, year):
#         self.model = model
#         self.color = color
#         self.year = year
#         # print(self)
#
#     def drive(self):
#         print(f"car {self.model} drive with color {self.color}")
#
#     # def __del__(self):
#     #     print(f"Del {self.model}")
#
#
# # class ElectroCar(Car):
#
#
# class Bike:
#
#     def __init__(self, model, color, year):
#         self.model = model
#         self.color = color
#         self.year = year
#
#     def drive(self):
#         print(f"bike {self.model} drive with color {self.color}")
#
#
# car1 = Car("BMW", "Yellow", 2020)
# bike1 = Bike("BMW_bike", "Yellow_bike", 2019)
# Car.TEST = "1"
# print(car1.TEST)
# car1._Car__drive()
# del car1
# car2 = Car("Mazda", "Red", 2015)
# sleep(5)
# print(car1.color)
# print(car2.color)
# print(car1.TEST)
# print(car2.TEST)
# print(Car.TEST)
# print(Car.model) # error
# print(type([1, 2]))
# print(car1, type(car1), car1.__doc__, car2.__dict__)
# print(Car.__dict__)
# print(sum(car1, car2))

# car1.drive()
# car2.drive()



# pk: 1
# title: "Классы и объекты"
# author: "Сергей Балакирев"
# views: 14356
# comments: 12

# class Figures:
#     type = 'ellipse'
#     color = 'red'
#
#
# fig1 = Figures()
# print(fig1.color)


# class MediaPlayer:
#
#     def open(self, file):
#         print(self)
#         self.filename = file
#
#     def play(self):
#         print(f"Воспроизведение {self.filename}")
#
#
# media1 = MediaPlayer()
# media2 = MediaPlayer()
#
# media1.open("filemedia1")
# print(media1)
# # media2.open("filemedia2")
#
# print(media1.filename)
# # media1.play()
# media2.play()

# class Graph:
#     LIMIT_Y = [0, 10]
#
#     def set_data(self, data):
#         self.data = data
#
#     def draw(self):
#         print(*[el for el in self.data if Graph.LIMIT_Y[0] <= el <= self.LIMIT_Y[1]])
#
#
# graph_1 = Graph()
# graph_2 = Graph()
# # graph_1.set_data([10, -5, 100, 20, 0, 80, 45, 2, 5, 7])
# # graph_1.draw()
# graph_1.LIMIT_Y = 111
# print(graph_2.LIMIT_Y)


# class Money:
#     def __init__(self, money):
#         self.money = money
#
# my_money = Money(100)
# your_money = Money(1000)

# import random
# class Line:
#     def __init__(self, a=0, b=0, c=0, d=0):
#         self.sp = (a, b)
#         self.ep = (c, d)
#
# class Rect:
#     def __init__(self, a, b, c, d):
#         self.sp = (a, b)
#         self.ep = (c, d)
#
#
# class Ellips:
#     def __init__(self, a, b, c, d):
#         self.sp = (a, b)
#         self.ep = (c, d)
#
# elements = [(Line, Rect, Ellips)[random.randint(0,2)](1, 2, 3, 4) for i in range(217)]
# for el in elements:
#     if isinstance(el, Line):
#         el.sp = 0


# class TriangleChecker:
#     def __init__(self, a, b, c):
#         self.a = a
#         self.b = b
#         self.c = c
#
#     def  is_triangle(self):
#         if not all(map(lambda x: type(x) in (float, int), (self.a, self.b, self.c))):
#             return 1
#         if not all(map(lambda x: x>0, (self.a, self.b, self.c))):
#             return 1
#
#         a, b, c = self.a, self.b, self.c
#         if a>b+c or b>a+c or c>a+b:
#             return 2
#         else:
#             return 3
#
#
# a, b, c = map(int, input().split())
#
# tr = TriangleChecker(a, b, c)
# print(tr.is_triangle())


# class Graph:
#     is_show = True
#     def __init__(self, data):
#         self.data = data.copy()
#         # is_show = is_show
#         # print("init", self)
#
#     def set_data(self, data):
#         self.data = data.copy()
#         print(self)
#
#     def __str__(self):
#         return f"{self.data} {self.is_show}"
#
# g1 = Graph([1, 2, 3])
# g2 = Graph([1, 2, 3, 4, 5])
# print(Graph.is_show)
# print(g1.is_show)
# Graph.is_show = False
# print(g2.is_show)
# str_g1 = str(g1)
# print(g1)
# print(g2)
# g1.set_data([3, 4, 5])


# class Graph:
#     def __init__(self, data):
#         self.data = data.copy()
#         self.is_show = True
#
#     def set_data(self, data):
#         self.data = data.copy()
#
#     def set_show(self, fl_show):
#         self.is_show = fl_show
#
#     def show_table(self):
#         if self.is_show:
#             return " ".join(map(str, self.data))
#         else:
#             return "Отображение данных закрыто"
#
#
# data_graph = list(map(int, input().split()))
# g1 = Graph(data_graph)
# print(g1.show_table())
# g1.set_show(False)
# print(g1.show_table())
# g1.set_show(True)
# g1.set_data([5, 6, 7])
# print(g1.show_table())


# class CPU:
#     def __init__(self, name, fr):
#         self.name = name
#         self.fr = fr
#
#
# class Memory:
#     def __init__(self, name, volume):
#         self.name = name
#         self.volume = volume
#
#
# class MotherBoard:
#     def __init__(self, name, cpu, mem_slots):
#         self.name = name
#         self.cpu = cpu
#         self.total_mem_slots = 4
#         self.mem_slots = mem_slots
#
#     def get_config(self):
#         l = ';'.join([f"{el.name}-{el.volume}" for el in self.mem_slots])
#         return [f'Материнская плата: {self.name}',
#                 f'Центральный процессор: {self.cpu.name}, {self.cpu.fr}',
#                 f'Слотов памяти: {self.total_mem_slots}',
#                 f"Память: {l}"]
#
#
# mb = MotherBoard('mb', CPU('cpu', '2'), [Memory('mem_1', 'v_1'), Memory('mem_2', 'v_2')])
# print(mb.get_config())


# class Graph:
#     def __init__(self, data):
#         self.data = data.copy()
#         self.is_show = True
#
#     def set_data(self, data):
#         self.data = data.copy()
#
#     def set_show(self, fl_show):
#         self.is_show = fl_show
#
#     def show_table(self):
#         if self.is_show:
#             return " ".join(map(str, self.data))
#         else:
#             return "Отображение данных закрыто"
#
#     def show_graph(self):
#         if self.is_show:
#             return f'Графическое отображение данных: {" ".join(map(str, self.data))}'
#         else:
#             return "Отображение данных закрыто"
#
#     def show_bar(self):
#         if self.is_show:
#             return f'Столбчатая диаграмма: {" ".join(map(str, self.data))}'
#         else:
#             return "Отображение данных закрыто"
#
# data_graph = list(map(int, input().split()))
# g1 = Graph(data_graph)
# print(g1.show_bar())
# g1.set_show(False)
# print(g1.show_table())


# class Cart:
#     def __init__(self):
#         self.goods = []
#
#     def add(self, gd):
#         self.goods.append(gd)
#
#     def remove(self, indx):
#         self.goods.pop(indx)
#
#     def get_list(self):
#         return [f'{i.name}: {i.price}' for i in self.goods]
#
# class Table:
#     def __init__(self, name, price):
#         self.name = name
#         self.price = price
#
# class TV:
#     def __init__(self, name, price):
#         self.name = name
#         self.price = price
#
# class Notebook:
#     def __init__(self, name, price):
#         self.name = name
#         self.price = price
#
# class Cup:
#     def __init__(self, name, price):
#         self.name = name
#         self.price = price
#
#
# cart = Cart()
# cart.add(TV('Huawei', 60000))
# cart.add(TV('LG', 100000))
# cart.add(Table('IKEA', 10000))
# cart.add(Notebook('ASUS', 150000))
# cart.add(Notebook('ACER', 70000))
# cart.add(Cup('Starbucks', 3000))
# print(cart.get_list())

# class Factory:
#     @staticmethod
#     def build_sequence():
#         return []
#
#     @staticmethod
#     def build_number(sub):
#         return int(sub)
#
#
# class Loader:
#     @staticmethod
#     def parse_format(string, factory):
#         seq = factory.build_sequence()
#         for sub in string.split(","):
#             item = factory.build_number(sub)
#             seq.append(item)
#
#         return seq
#
#
# # эти строчки не менять!
# res = Loader.parse_format("1, 2, 3, -5, 10", Factory)


# class Video:
#
#     def create(self, name):
#         self.name = name
#
#     def play(self):
#         print(f'воспроизведение видео {self.name}')
#
# class YouTube:
#     videos = []
#
#     @classmethod
#     def add_video(cls, video):
#         YouTube.videos.append(video)
#
#     @classmethod
#     def play(cls, video_indx):
#         return Video.play(YouTube.videos[video_indx])
#
#
# v1 = Video()
# v2 = Video()
#
# v1.create('Python')
# YouTube.add_video(v1)
# YouTube.play(0)
#
# v2.create('Python ООП')
# YouTube.add_video(v2)
# YouTube.play(1)

#
# a = 5
#
# def func(b):
#     global a
#     a = b
#
# func(6)
# print(a)

# from string import ascii_lowercase, ascii_uppercase, digits
#
# class CardCheck:
#     CHARS_FOR_NAME = ascii_lowercase.upper() + digits
#
#     @classmethod
#     def check_card_number(cls, number):
#         if type(number) != str:
#             return False
#         num = number.split("-")
#         if len(num) != 4:
#             return False
#         if not all(map(lambda x: len(x) == 4, num)):
#             return False
#         if all(map(lambda x: x.isdigit(), num)):
#             return False
#
#
#     @classmethod
#     def check_name(cls,name):
#         spl_name = name.split()
#         if type(name) != str:
#             return False
#         if len(spl_name) != 2:
#             return False
#         chrs_nm = set(cls.CHARS_FOR_NAME)
#         return all(map(lambda x: set(x) < chrs_nm, spl_name))
#
#
# is_name = CardCheck.check_name("SERGEI BALAKIREV")

# class AppStore:
#     def __init__(self):
#         self.app_list = []
#
#     def add_application(self, app):
#         if app not in self.app_list:
#             self.app_list.append(app)
#
#
#     def remove_application(self, app):
#         if app in self.app_list:
#             self.app_list.remove(app)
#
#     def block_application(self, app):
#         if app not in self.app_list:
#             return False
#         app.blocked = True
#         return True
#
#     def total_apps(self):
#         return len(self.app_list)
#
# class Application:
#     def __init__(self, name):
#         self.name = name
#         self.blocked = False


# class Clock:
#     def __init__(self, time=0):
#         if Clock.__check_time(time):
#             self.__time = time
#         else:
#             self.__time = 0
#
#     @staticmethod
#     def __check_time(tm):
#         return True if type(tm) == int and 0 <= tm < 10 ** 5 else False
#
#     def set_time(self, tm):
#         if self.__check_time(tm):
#             self.__time = tm
#
#     def get_time(self):
#         return self.__time
#
#
# clock = Clock()
# print(clock.__check_time(111))
# print(clock._Clock__time)


# class Money:
#     def __init__(self, money):
#         if self.__check_money(money):
#             self.__money = money
#
#     @staticmethod
#     def __check_money(money):
#         return type(money) == int and money >= 0
#
#     def set_money(self, money):
#         if self.__check_money(money):
#             self.__money = money
#
#     def get_money(self):
#         return self.__money
#
#     def add_money(self, mn):
#         self.__money += mn.get_money()
#
#
# mn_1 = Money(10)
# # mn_1.money=10 так нельзя!!!!!!!!
# mn_2 = Money(20)
# mn_1.set_money(100)
# mn_2.add_money(mn_1)
# print(mn_1.get_money())   # 100
# print(mn_2.get_money())    # 120

# class Message:
#     def __init__(self, text, fl_like):
#         self.text = text
#         self.fl_like = False
#
# class Viber:
#     msgs = {}
#
#     @classmethod
#     def add_message(cls, msg):
#         cls.msgs[id(msg)] = msg
#
#     @classmethod
#     def remove_message(cls, msg):
#         k = id(msg)
#         if k in cls.msgs:
#             cls.msgs.pop(msg)
#
#     @classmethod
#     def set_like(cls, msg):
#         msg.fl_like = not msg.fl_like
#
#     @classmethod
#     def show_last_message(cls, num):
#         for m in tuple(cls.msgs.values())[-num:]:
#             print (m)
#
#     @classmethod
#     def total_messages(cls):
#         return len(cls.msgs)


# class Book:
#     '''gdfgdgdgd'''
#     def __init__(self, author, title, price):
#         self.__author = author
#         self.__title = title
#         self.__price = price
#
#     def set_title(self, title):
#         self.__title = title
#
#     def set_author(self, author):
#         self.__author = author
#
#     def set_price(self, price):
#         self.__price = price
#
#     def get_title(self):
#         return self.__title
#
#     def get_author(self):
#         return self.__author
#
#     def get_price(self):
#         return self.__author
#
#
# print(Book.__dict__)
# obj = Book("HHHH", "hfieuc", 3557)
# print(obj.__dict__)


# class Point:
#
#     def __init__(self, x, y, z):
#         self.__x = x
#         self.y = y
#         self.z = z
#
#     def __getattribute__(self, item):
#         if item == '_Point__x':
#             raise Exception("private value")
#         return object.__getattribute__(self, item)
#
#     def __setattr__(self, key, value):
#         if key == 'z' and type(value) != int:
#             raise AttributeError("недопустимое значение атрибута")
#         elif key == "y":
#             object.__setattr__(self, key, f"test_{value}")
#         else:
#             object.__setattr__(self, key, value)
#
#     def __delattr__(self, item):
#         print("__delattr__: " + item)
#
#     def __del__(self):
#         print("del")
#
#
# p = Point(2, 4, 5)
# print(p._Point__x)
# print(p.z)
# p.z = "dacsd"
# p.z = 123
# print(p.y)
# del p.y

# class Book:
#     def __init__(self, title="", author="", pages=0, year=0):
#         self.title = title
#         self.author = author
#         self.pages = pages
#         self.year = year
# 
#     def __setattr__(self, key, value):
#         if (key in ("title", "author") and type(value) is str) or (key in ("pages", "year") and type(value) is int):
#             object.__setattr__(self, key, value)
#         else:
#             raise TypeError("Неверный тип присваиваемых данных.")
# 
# 
# book = Book("Python ООП", "Сергей Балакирев", 123, 2022)

# class Line:
#     def __init__(self, x1, y1, x2, y2):
#         self.set_coords(x1, y1, x2, y2)
#
#     def set_coords(self, x1, y1, x2, y2):
#         self.__x1 = x1
#         self.__y1 = y1
#         self.__x2 = x2
#         self.__y2 = y2
#
#     def get_coords(self):
#         return self.__x1, self.__y1, self.__x2, self.__y2
#
#     def draw(self):
#         return print(*self.get_coords())


# class Point:
#     def __init__(self, x, y):
#         self.__x = x
#         self.__y = y
#
#     def get_coords(self):
#         return self.__x, self.__y
#
#
# # a = Point(1, 3)
# # print(a.get_coords())
#
#
# class Rectangle:
#     def __init__(self, x1, y1, x2=None, y2=None):
#         self.__sp = None
#         self.__ep = None
#
#         if type(x1) == Point and isinstance(y1, Point):
#             self.__sp = x1
#             self.__ep = y1
#         elif all(map(lambda x: type(x) in (int, float), (x1, y1, x2, y2))):
#             self.__sp = Point(x1, y1)
#             self.__ep = Point(x2, y2)
#
#     def set_coords(self, sp, ep):
#         self.__sp = sp
#         self.__ep = ep
#
#     def get_coords(self):
#         return self.__sp, self.__ep
#
#     def draw(self):
#         print(f"Прямоугольник с координатами: {self.__sp.get_coords()}, {self.__ep.get_coords()}")


#rect = Rectangle(0, 0, 20, 34)
# rect = Rectangle(Point(0, 0), Point(20, 34))
# rect.draw()


# class Shop:
#     def __init__(self, name):
#         self.name = name
#         self.goods = []
#
#     def add_product(self, product):
#         self.goods.append(product)
#
#     def remove_product(self, product):
#         if product in self.goods:
#             self.goods.remove(product)
#
#
# class Product:
#     ID = 1
#
#     def __init__(self, name, weight, price):
#         self.uid = Product.ID
#         Product.ID += 1
#         self.name = name
#         self.weight = weight
#         self.price = price
#
#     def __setattr__(self, key, value):
#         if (key == 'name' and type(value) is str) or (
#                 key in ('uid', 'weight', 'price') and type(value) in (int, float) and value > 0):
#             object.__setattr__(self, key, value)
#         else:
#             raise TypeError("Неверный тип присваиваемых данных.")
#
#     def __delattr__(self, item):
#         if item == 'uid':
#             raise AttributeError("Атрибут uid удалять запрещено.")
#         object.__delattr__(self, item)
#
# shop = Shop("Балакирев и К")
# book = Product("Python ООП", 100.5, 1024)
# shop.add_product(book)
# shop.add_product(Product("Python", 150, 512))
# for p in shop.goods:
#     print(f"{p.uid} {p.name}, {p.weight}, {p.price}")

# class Course:
#     def __init__(self, name):
#         self.name = name
#         self.modules = []
#
#     def add_module(self, module):
#         self.modules.append(module)
#
#     def remove_module(self, ind):
#         self.modules.pop(ind)
#
#
# class Module:
#     def __init__(self, name):
#         self.name = name
#         self.lessons = []
#
#     def add_lesson(self, lesson):
#         self.lessons.append(lesson)
#
#     def remove_lesson(self, ind):
#         self.lessons.pop(ind)
#
# class LessonItem:
#     def __init__(self, title , practices, duration):
#         self.title = title
#         self.practices = practices
#         self.duration =duration
#
#
#     def __setattr__(self, key, value):
#          if (key == 'title' and type(value) is str) or (
#                 key in ('practices', 'duration') and type(value) is int and value > 0):
#              object.__setattr__(self, key, value)
#          else:
#              raise TypeError("Неверный тип присваиваемых данных.")
#
#     def __getattr__(self, item):
#         return False
#
#     def __delattr__(self, item):
#          if item in ('title', 'practices', 'duration'):
#              raise AttributeError("Ахтунг удалять нельзя!!!!!")
#          object.__delattr__(self, item)


# class Point:
#     def __init__(self, x, y):
#         self.__x = x
#         self.__y = y
#
#     @property
#     def x(self):
#         return self.__x
#
#     @x.setter
#     def f(self, new_x):
#         self.__x = new_x
#
# p = Point(2, 4)
# # print(p.x)
# # print(p.y)
# p.f = 7
# print(p.x)
# print(p.f)

# class Museum:
#     def __init__(self, name):
#         self.name = name
#         self.exhibits = []
#
#     def add_exhibit(self, obj):
#         self.exhibits.append(obj)
#
#     def remove_exhibit(self, obj):
#         self.exhibits.remove(obj)
#
#     def get_info_exhibit(self, indx):
#         exp = self.exhibits[indx]
#         return f"Описание экспоната {exp.name}: {exp.descr}"
#
#
# class Picture:
#     def __init__(self, name, author, descr):
#         self.name = name
#         self.author = author
#         self.descr = descr
#
#
# class Mummies:
#     def __init__(self, name, location, descr):
#         self.name = name
#         self.location = location
#         self.descr = descr
#
#
# class Papyri:
#     def __init__(self, name, date, descr):
#         self.name = name
#         self.date = date
#         self.descr = descr


# class SmartPhone:
#     def __init__(self, model):
#         self.model = model
#         self.apps = []
#
#     def add_app(self, app):
#         if type(app) not in [type(el) for el in self.apps]:
#             self.apps.append(app)
#
#     def remove_app(self, app):
#         if app in self.apps:
#             self.apps.remove(app)
#
#
# class AppVK:
#     def __init__(self, name = 'ВКонтакте'):
#         self.name = name
#
#
# class AppYouTube:
#     def __init__(self, memory_max, name = 'YouTube'):
#         self.name = name
#         self.memory_max = memory_max
#
# class AppPhone:
#     def __init__(self, phone_list, name = 'Phone'):
#         self.name = name
#         self.phone_list = phone_list

# class Circle:
#     def __init__(self, x, y, radius):
#         self.__x = x
#         self.__y = y
#         self.__radius = radius
#
#     @staticmethod
#     def check_type(x):
#         if type(x) in (int, float):
#             return True
#         raise TypeError("Неверный тип присваиваемых данных.")
#
#     @property
#     def x(self):
#         return self.__x
#
#     @x.setter
#     def x(self, new_x):
#         if Circle.check_type(new_x):
#             self.__x = new_x
#
#     @property
#     def y(self):
#         return self.__y
#
#     @y.setter
#     def y(self, new_y):
#         if Circle.check_type(new_y):
#             self.__y = new_y
#
#     @property
#     def radius(self):
#         return self.__radius
#
#     @radius.setter
#     def radius(self, new_radius):
#         if Circle.check_type(new_radius) and new_radius > 0:
#             self.__radius = new_radius
#
#     def __getattr__(self, item):
#         return False
#
#     def __setattr__(self, key, value):
#         if key in ('_Circle__x', '_Circle__y'):
#             if Circle.check_type(value):
#                 object.__setattr__(self, key, value)
#             else:
#                 raise TypeError("Неверный тип присваиваемых данных.")
#         elif key in ('_Circle__radius'):
#             if not Circle.check_type(value):
#                 raise TypeError("Неверный тип присваиваемых данных.")
#             elif value > 0:
#                 super().__setattr__(key, value)
#
#     def __str__(self):
#         # return self.__x
#         return f"circle {self.__x} {self.__y}"
#
#     def __len__(self):
#         import math
#         return int(2 * math.pi * self.__radius)
#
#     def __abs__(self):
#         return -1 * self.__radius
#
#
#
# circle1 = Circle(10.5, 7, 11)
# circle2 = Circle(12, 4, 17)
# # print(circle1, circle2)
# # print(len(circle1), len(circle2))
# print(abs(circle1))
# print(circle.__dict__)
# circle.radius = "sdf"
# print(circle.radius)
# circle.radius = -10 # прежнее значение не должно меняться, т.к. отрицательный радиус недопустим
# x, y = circle.x, circle.y
# res = circle.name # False, т.к. атрибут name не существует

# class InputValues:
#     def __init__(self, render):
#         self.render = render
#
#     def __call__(self, func):
#         def wrapper(*args, **kwargs):
#             # здесь строчки программы
#         return wrapper
#
# render = RenderDigit()


# class Box3D:
#     def __init__(self, width, height,depth):
#         self.width = width
#         self.height = height
#         self.depth = depth
#
#
#     def __add__(self, other):
#         return Box3D(self.width + other.width, self.height + other.height, self.depth + other.depth)
#
#
#     def __mul__(self, other):
#         return Box3D(self.width * other, self.height * other, self.depth * other)
#
#
#     def __rmul__(self, other):
#         return Box3D(self.width * other, self.height * other, self.depth * other)
#
#
#     def __sub__(self, other):
#         return Box3D(self.width - other.width, self.height - other.height, self.depth - other.depth)
#
#
#     def __floordiv__(self, other):
#         return Box3D(self.width // other, self.height // other, self.depth // other)
#
#
#     def __mod__(self, other):
#         return Box3D(self.width % other, self.height % other, self.depth % other)
#
#
#     def __str__(self):
#         return f"Box3D: width={self.width}, height={self.height}, depth={self.depth}"
#
# box1 = Box3D(1, 2, 3)
# box2 = Box3D(2, 4, 6)


#box = box1 + box2
#box = box1 * 2    # Box3D: width=2, height=4, depth=6 (каждая размерность умножается на 2)
#box = 3 * box2    # Box3D: width=6, height=12, depth=18
#box = box2 - box1 # Box3D: width=1, height=2, depth=3 (соответствующие размерности вычитаются)
#box = box1 // 2   # Box3D: width=0, height=1, depth=1 (соответствующие размерности целочисленно делятся на 2)
#box = box2 % 3    # Box3D: width=2, height=1, depth=0
#print(box)

# class NewList:
#     def __init__(self, lst = []):
#         self.lst = lst
#
#     @staticmethod
#     def sub_list(lst1, lst2):
#         res = lst1.copy()
#         for el in lst2:
#             # Ищем элемент с таким же значением И типом
#             for i, item in enumerate(res):
#                 if item == el and type(item) == type(el):
#                     res.pop(i)
#                     break
#         return res
#
#     def __sub__(self, other):
#         sub_lst = None
#         if type(other) == NewList:
#             sub_lst = other.lst
#         elif type(other) == list:
#             sub_lst = other
#         return NewList(NewList.sub_list(self.lst, sub_lst))
#
#     def __isub__(self, other):
#         if type(other) == NewList:
#             self.lst = NewList.sub_list(self.lst, other.lst)
#         elif type(other) == list:
#             self.lst = NewList.sub_list(self.lst, other)
#         return self
#
#
#     def __rsub__(self, other):
#         sub_lst = None
#         if type(other) == NewList:
#             sub_lst = other.lst
#         elif type(other) == list:
#             sub_lst = other
#         return NewList(NewList.sub_list(sub_lst, self.lst))
#
#     def get_list(self):
#         return self.lst

# lst1 = NewList([1, 5, 7, False])
# lst2 = NewList([1, 7])
# print(NewList.sub_list(lst1, lst2))
# res1 = lst1 - lst2
# res2 = lst1 - [5]
# lst1 -= lst2
#lst2 -= [4, 7]
# res3  = [1, 2, 5, 7, False, True] - lst1
# print(res3.get_list())

# lst = NewList()
#lst1 = NewList([0, 1, -3.4, "abc", True])
# lst2 = NewList([1, 0, True])
#
# assert lst1.get_list() == [0, 1, -3.4, "abc", True] and lst.get_list() == [], "метод get_list вернул неверный список"
#
# res1 = lst1 - lst2
# res2 = lst1 - [0, True]
# print(res2.get_list())
# res3 = [1, 2, 3, 4.5] - lst2
# lst1 -= lst2
#
# assert res1.get_list() == [-3.4, "abc"], "метод get_list вернул неверный список"
# assert res2.get_list() == [1, -3.4, "abc"], "метод get_list вернул неверный список"
# assert res3.get_list() == [2, 3, 4.5], "метод get_list вернул неверный список"
# assert lst1.get_list() == [-3.4, "abc"], "метод get_list вернул неверный список"

# lst_1 = NewList([1, 0, True, False, 5.0, True, 1, True, -7.87])
# lst_2 = NewList([10, True, False, True, 1, 7.87])
# res = lst_1 - lst_2
# assert res.get_list() == [0, 5.0, 1, True, -7.87], "метод get_list вернул неверный список"
#
# a = NewList([2, 3])
# res_4 = [1, 2, 2, 3] - a # NewList: [1, 2]
# assert res_4.get_list() == [1, 2], "метод get_list вернул неверный список"


# class Book:
#     def __init__(self, title, author, year):
#         self.title = title
#         self.author = author
#         self.year = year
#
#
#     def __str__(self):
#         return f"'{self.title}' ({self.year}) - {self.author}"
#
#
# class Lib:
#     def __init__(self):
#         self.book_list = []
#
#     def __add__(self, other):
#         self.book_list.append(other)
#         return self
#
#
#     def __iadd__(self, other):
#         self.book_list.append(other)
#         return self
#
#
#     def __sub__(self, other):
#         if type(other) == Book and other in self.book_list:
#             self.book_list.remove(other)
#         elif type(other) == int and other <= len(self.book_list):
#             self.book_list.pop(other)
#         return self
#
#
#     def __isub__(self, other):
#         if type(other) == Book and other in self.book_list:
#             self.book_list.remove(other)
#         elif type(other) == int and other <= len(self.book_list):
#             self.book_list.pop(other)
#         return self
#
#
#     def __str__(self):
#         books_str = ", ".join(str(book) for book in self.book_list)
#         return f"Книги: {books_str}"
#
#     def __len__(self):
#         return len(self.book_list)

# book = Book('Война и мир', 'Л.Толстой', 1869)
# book2 = Book('Муму', 'И.Тургенев', 1852)
# book3 = Book('Ведьмак: Последнее желание', 'А.Сапковский', 1993)

# lib = Lib()
# lib = lib + book + book2 # добавление новой книги в библиотеку
# lib += book3
#
# lib = lib - book # удаление книги book из библиотеки (удаление происходит по ранее созданному объекту book класса Book)
# lib -= book2
#
# n = len(lib) # n - число книг
# print(n)
# lib = lib - 0 # удаление книги по ее порядковому номеру (индексу: отсчет начинается с нуля)
# lib -= 0
# print(lib)



# class Item:
#     def __init__(self, name, money):
#         self.name = name
#         self.money = money
#
#
#     def __add__(self, other):
#         return self.money + other.money
#
# class Budget:
#     def __init__(self):
#         self.budget_lst = {}
#
#
#     def add_item(self, it):
#         if it.name not in self.budget_lst:
#             self.budget_lst[it.name] = it.money
#         else:
#             self.budget_lst[it.name] += it.money
#         return self
#
#     def remove_item(self, indx):
#         keys = list(self.budget_lst.keys())
#         self.budget_lst.pop(keys[indx])
#         return self
#
#     def get_items(self):
#         return self.budget_lst.values()



# my_budget = Budget()
# my_budget.add_item(Item("Курс по Python ООП", 2000))
# my_budget.add_item(Item("Курс по Django", 5000.01))
# my_budget.add_item(Item("Курс по NumPy", 0))
# my_budget.add_item(Item("Курс по C++", 1500.10))
# assert len(my_budget.get_items()) == 4
# my_budget.remove_item(1)
# assert len(my_budget.get_items()) == 3
# s = 0
# for k in my_budget.get_items():
#     s = s + k
# assert s == 3500.1
# # вычисление общих расходов
# s = 0
# for x in my_budget.get_items():
#     s = s + x
# assert Item('a', 150) + Item('b', 111.11)  == 261.11


# class WordString:
#     def __init__(self, string = None):
#         self._string = string
#
#
#     @property
#     def string(self):
#         return self._string
#
#     @string.setter
#     def string(self, value):
#         self._string = value
#
#     def __len__(self):
#         return len(self.string.split())
#
#     def __call__(self, *args, **kwargs):
#         return self.string.split()[args[0]]
#
#
#
#
#
# words = WordString()
# words.string = "Курс по Python"
# n = len(words)
# first = "" if n == 0 else words(0)
# print(words.string)
# print(f"Число слов: {n}; первое слово: {first}")

# import math
# class Complex:
#     def __init__(self, real, img):
#         self.__real = real
#         self.__img = img
#
#     @property
#     def real(self):
#         return self.__real
#
#     @real.setter
#     def real(self, value):
#         if type(value) in (int, float):
#                 self.__real = value
#         else:
#             raise ValueError("Неверный тип данных.")
#
#
#     @property
#     def img(self):
#         return self.__img
#
#     @img.setter
#     def img(self, value):
#         if type(value) in (int, float):
#                 self.__img = value
#         else:
#             raise ValueError("Неверный тип данных.")
#
#
#     def __abs__(self):
#         return math.sqrt(self.__real*self.__real + self.__img*self.__img)
#
#
#
# cmp = Complex(7, 8)
# cmp.real = 3
# cmp.img = 4
# c_abs= abs(cmp)

# class RenderList:
#     def __init__(self, type):
#         self.type = type if type in ("ol", "ul") else "ul"
#
#
#     def __call__(self, lst):
#         return f'<{self.type}>{" ".join([f'<li>{el}</li>' for el in lst])}</{self.type}>'
#
#
# lst = ["Пункт меню 1", "Пункт меню 2", "Пункт меню 3"]
# render = RenderList("ol")
# html = render(lst) # "<ol><li>Пункт меню 1</li>\n<li>Пункт меню 2</li>\n<li>Пункт меню 3</li>\n</ol>"
# print(html)

# class StackObj:
#
#     def __init__(self, data):
#         self.__data = data
#         self.__next = None
#
#     @property
#     def data(self):
#         return self.__data
#
#     @data.setter
#     def data(self, value):
#         self.__data = value
#
#     @property
#     def next(self):
#         return self.__next
#
#     @next.setter
#     def next(self, value):
#         self.__next = value
#
#
# class Stack:
#
#     def __init__(self):
#         self.top = None
#
#     def push_back(self, obj):
#         if self.top is None:
#             self.top = obj
#         else:
#             current = self.top
#             while current.next != None:
#                 current = current.next
#             current.next = obj
#
#     def pop_back(self):
#         current = self.top
#         while current.next.next is not None:
#             current = current.next
#         current.next = None
#
#     def __add__(self, other):
#         self.push_back(other)
#         return self
#
#     def __iadd__(self, other):
#         self.push_back(other)
#         return self
#
#     def __mul__(self, other):
#         [self.push_back(StackObj(data)) for data in other]
#         return self
#
#     def __imul__(self, other):
#         [self.push_back(StackObj(data)) for data in other]
#         return self


# s = Stack()
# s += StackObj(5)


# class Track:
#     def __init__(self, start_x, start_y):
#         self.start_x = start_x
#         self.start_y = start_y
#         self.track = []
#
#     @staticmethod
#     def get_len_line(x1, y1, x2, y2):
#         return ((x2 - x1)**2 + (y2 - y1)**2) ** 0.5
#
#     def add_track(self, tr):
#         self.track.append(tr)
#
#     def get_tracks(self):
#         return tuple(self.track)
#
#     def __len__(self):
#         if not self.track:
#             return 0
#         s = Track.get_len_line(self.start_x, self.start_y, self.track[0].to_x, self.track[0].to_y)
#         for i in range(len(self.track)-1):
#             s += Track.get_len_line(self.track[i].to_x, self.track[i].to_y, self.track[i+1].to_x, self.track[i+1].to_y)
#         return int(s)
#
#     def __eq__(self, other):
#         return len(self) == len(other)
#
#     def __lt__(self, other):
#         return len(self) < len(other)
#
#
# class TrackLine:
#     def __init__(self, to_x, to_y, max_speed):
#         self.to_x = to_x
#         self.to_y = to_y
#         self.max_speed = max_speed
#
#
# track1 = Track(0, 0)
# track2= Track(0, 1)
# track1.add_track(TrackLine(2, 4, 100))
# track1.add_track(TrackLine(5, -4, 100))
#
# track2.add_track(TrackLine(3, 2, 90))
# track2.add_track(TrackLine(10, 8, 90))
#
# res_eq = track1 == track2
# print(len(track1), len(track2))

# assert track1 == track2

# class Dimensions:
#     MIN_DIMENSION = 10
#     MAX_DIMENSION = 10000
#
#     def __init__(self, a, b, c):
#         self.__a = a
#         self.__b = b
#         self.__c = c
#
#
#     @classmethod
#     def verify_point(cls, point):
#         if (type(point) in (int, float)) and Dimensions.MIN_DIMENSION<point<Dimensions.MAX_DIMENSION:
#             return point
#         raise ValueError('Недопустимое значение переданного размера.')
#
#     def get_volume(self):
#         return self.__a * self.__b * self.__c
#
#     @property
#     def a(self):
#         return self.__a
#
#     @a.setter
#     def a(self, width):
#         if Dimensions.verify_point(width):
#             self.__a = width
#
#     @property
#     def b(self):
#         return self.__b
#
#     @b.setter
#     def b(self, height):
#         if Dimensions.verify_point(height):
#             self.__b = height
#
#
#     @property
#     def c(self):
#         return self.__c
#
#     @c.setter
#     def c(self, depth):
#         if Dimensions.verify_point(depth):
#              self.__c = depth
#
#
#     def __le__(self, other):
#         return self.get_volume() <= other.get_volume()
#
#
#     def __lt__(self, other):
#         return self.get_volume() < other.get_volume()
#
#
#     def __ge__(self, other):
#         return self.get_volume() >= other.get_volume()
#
#     def __gt__(self, other):
#         return self.get_volume() > other.get_volume()
#
# class ShopItem:
#     def __init__(self, name, price, dim):
#         self.name = name
#         self.price = price
#         self.dim = dim
#
# # кеды; 1024; (40, 30, 120)
# # зонт; 500.24; (10, 20, 50)
# # холодильник; 40000; (2000, 600, 500)
# # табуретка; 2000.99; (500, 200, 200)
#
# lst_shop = [ShopItem("кеды", 1024, Dimensions(40, 30, 120)),
#             ShopItem("зонт", 500.24, Dimensions(10, 20, 50)),
#             ShopItem("холодильник", 40000, Dimensions(2000, 600, 500)),
#             ShopItem("табуретка", 2000.99, Dimensions(500, 200, 200))]
#
# lst_shop_sorted = sorted(lst_shop, key = lambda x: x.dim)



class Dimensions:
    MIN_DIMENSION = 10
    MAX_DIMENSION = 10000

    def __init__(self, a, b, c):
        self.__a = a
        self.__b = b
        self.__c = c


    @classmethod
    def verify_point(cls, point):
        if (type(point) in (int, float)) and Dimensions.MIN_DIMENSION<point<Dimensions.MAX_DIMENSION:
            return point
        raise ValueError('Недопустимое значение переданного размера.')

    def get_volume(self):
        return self.__a * self.__b * self.__c

    @property
    def a(self):
        return self.__a

    @a.setter
    def a(self, width):
        if Dimensions.verify_point(width):
            self.__a = width

    @property
    def b(self):
        return self.__b

    @b.setter
    def b(self, height):
        if Dimensions.verify_point(height):
            self.__b = height


    @property
    def c(self):
        return self.__c

    @c.setter
    def c(self, depth):
        if Dimensions.verify_point(depth):
             self.__c = depth


    def __le__(self, other):
        return self.get_volume() <= other.get_volume()


    def __lt__(self, other):
        return self.get_volume() < other.get_volume()


    def __ge__(self, other):
        return self.get_volume() >= other.get_volume()

    def __gt__(self, other):
        return self.get_volume() > other.get_volume()

class ShopItem:
    def __init__(self, name, price, dim):
        self.name = name
        self.price = price
        self.dim = dim

# кеды; 1024; (40, 30, 120)
# зонт; 500.24; (10, 20, 50)
# холодильник; 40000; (2000, 600, 500)
# табуретка; 2000.99; (500, 200, 200)

lst_shop = [ShopItem("кеды", 1024, Dimensions(40, 30, 120)),
            ShopItem("зонт", 500.24, Dimensions(10, 20, 50)),
            ShopItem("холодильник", 40000, Dimensions(2000, 600, 500)),
            ShopItem("табуретка", 2000.99, Dimensions(500, 200, 200))]

lst_shop_sorted = sorted(lst_shop, key = lambda x: x.dim)