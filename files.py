# with open('data.txt', 'r', encoding='utf-8') as file:
#     print(file.read(2))
#     print(file.tell())
#     file.seek(6)
#     print(file.read(2))
#     print(file.tell())
# print(file.read())
# f.write(" world")
from operator import index


#----
# 1
# names = []
# with open("people.txt", "r", encoding="UTF-8") as file:
#     for line in file:
#         # print(line.replace("\n", ""))
#         names.append(line.replace("\n", ""))
#
# for i in range(len(names)):
#     print(f'{i+1}. {names[i]}')

# with open("people.txt", "r", encoding="UTF-8") as file:
#     i = 1
#     for line in [line.replace("\n", "") for line in file]:
#         print(f'{i}. {line}')
#         i += 1

# with open("people.txt", "r", encoding="UTF-8") as file:
#     i = 1
#     for line in file:
#         print(f'{i}. {line}', end="")
#         i += 1

# ---
# 2
# people = None
# ages = None
# with open("people.txt", "r", encoding="UTF-8") as file_people:
#     people = [name.replace("\n", "") for name in file_people]
#
# with open("ages.txt", "r", encoding="UTF-8") as file_ages:
#     ages = [age.replace("\n", "") for age in file_ages]
#
# for i in range(len(people)):
#     print(f'{people[i]} - {ages[i]} лет')

# file_names = ['people.txt', 'ages.txt']
# # people_ages = []
# # for file_name in file_names:
# #     with open(file_name, "r", encoding="UTF-8") as file:
# #         people_ages.append([line.replace("\n", "") for line in file])
# #
# # for name, age in zip(people_ages[0],people_ages[1]):
# #     print(f'{name} - {age} лет')


#3
# print('сколько машин?')
# car_num = int(input())
#
# with open('cars.txt', 'w', encoding="UTF-8") as file:
#     for i in range(car_num):
#         car_data = input('введите марку, цвет, год выпуска\n')
#         file.write(f"{car_data}\n")
#
# print('все,хватит')

#4
# kids_sec = {}
# with open("hobbies.txt", "r", encoding="UTF-8") as file:
#     for line in file:
#         name, sport = line.split()[0], line.split()[1]
#         if sport not in kids_sec:
#             kids_sec[sport] = [name]
#         else:
#             kids_sec[sport].append(name)
# ---
#         kids_sec[sport] = kids_sec.get(sport, []) + [name]
# 1) Вывести в консоль имена тех детей, которые занимаются (вводится с консоли)(футболом).
# print(f'вывести детей, которые любят:')
# sport = input()
# print(" и ".join(kids_sec[sport]))

# 2) Вывести количество человек в каждой секции, секции расположить в алфавитном порядке
# sports_srt = sorted(kids_sec.keys())
# for sport in sports_srt:
#     print(f'{sport}: {len(kids_sec[sport])}')

#----------------------
#5
# stud_marks = {}
# with open("marks.txt", "r", encoding= "UTF-8") as file:
#     for line in file:
#         stud_marks[line.split()[0]] = list(map(int, line.split()[1:]))
#
# no_2 = []
# av_marks = {}
# count_5 = {}
# for st, m_mark in stud_marks.items():
#     av_marks[st] = round(sum(m_mark)/len(m_mark), 3)
#
#     if 2 not in m_mark:
#         no_2.append(st)
#
#     count_5[st] = m_mark.count(5)
#
#
# print(*no_2)
# print(max(av_marks, key = av_marks.get))
#
# max_5 = max(count_5.values())
# print(*[st for st, mark_5 in count_5.items() if mark_5 == max_5])

#7

# def make_matrix(sz, sz_1, sz_2):
#     from random import randint
#     return [[randint(sz_1, sz_2) for _ in range(sz)] for __ in range(sz)]

#
# def write_to_file(file_n, mtrx):
#     with open(file_n, 'w', encoding="UTF-8") as file_new:
#         for row in mtrx:
#             # file_new.write(f"{"\t".join(map(str, row))}\n")
#             file_new.write(f"{row}\n")
#
# def sum_matrix(mx):
#     s = 0
#     for line in mx:
#         s += sum(line)
#     return str(s)
#
# def sum_line(mx):
#     sum_l = []
#     for line in mx:
#         sum_l.append(sum(line))
#     return sum_l
#
# def sum_col(mx):
#     s_col = []
#     for i in range(len(mx)):
#         s = 0
#         for j in range(len(mx)):
#             s += (mx[j][i])
#         s_col.append(s)
#     return s_col
#
#
# def min_el(mx):
#     min_l = min([min(line) for line in mx])
#     return min_l
#
# def max_el(mx):
#     max_l = max([max(line) for line in mx])
#     return max_l
#
# n = int(input())
# a, b = map(int, input().split())
# SIZE = 5
#
# for i in range(1, n+1):
#     file_name = f"matrix_folder/matrix{i}.txt"
#     matrix = None
#     with open(file_name, "w", encoding="utf-8") as file:
#         matrix = make_matrix(SIZE, a, b)
#         SIZE *= 2
#         write_to_file(file_name, matrix)
#
#     with open(file_name, "a", encoding="utf-8") as fl:
#         fl.write("\n")
#         # 1
#         fl.write(f'Сумма всех элементов: {sum_matrix(matrix)}')
#         # 2 ...
#         fl.write("\n")
#         fl.writelines(f'Сумма каждой строки:{"\n"}{"\n".join(map(str, sum_line(matrix)))}')
#         # 3
#         fl.write("\n")
#         fl.writelines(f'Сумма каждого столбца:{"\n"}{"\n".join(map(str, sum_col(matrix)))}')
#         # 4
#         fl.write("\n")
#         fl.write(f'Максимальный элемент: {max_el(matrix)}')
#         # 5
#         fl.write("\n")
#         fl.write(f'Минимальный элемент: {min_el(matrix)}')

#-------------
#6

# seasons = ["winter", "spring", "summer", "autumn"]
# temp_seas = {}
# temp_month = {}
#
# with open("all_year.txt", "w", encoding="utf-8") as file_all:
#     for season in seasons:
#         with open(f"{season}.txt", "r", encoding="utf-8") as file:
#             sum_season_av = 0
#             for line in file:
#                 lst_line = line.split()
#                 av_month = round(sum(map(int, lst_line[1:]))/len(lst_line[1:]),2)
#                 sum_season_av += av_month
#                 temp_month[lst_line[0]] = av_month
#             temp_seas[season] = round(sum_season_av/3,2)
#     for s, a_t in temp_seas.items():
#         file_all.write(f'average temperature in {s}: {a_t}\n')
#     file_all.write("\n")
#     for s, a_t in temp_month.items():
#         file_all.write(f'средняя температура за {s}: {a_t}\n')

#8

# count_train = {}
# av_train = {}
#
# with open("trainings.txt", "r", encoding="UTF-8") as file:
#     for line in file:
#         lst_line = line.split()
#         day, hours = lst_line[0], int(lst_line[2])
#         if hours > 0:
#             count_train[day] = count_train.get(day, 0) + 1
#             av_train[day] = av_train.get(day, 0) + hours
#
# # 1
# print(count_train)
#
# for day in count_train.keys():
#     av_train[day] = round(av_train[day] / count_train[day], 3)
#
# # 2
# print(av_train)
#
# max_av = max(av_train.values())
# #3
# print(*[day for day, av in av_train.items() if av == max_av])

menu = ['0 - Выход',
'1 - Вывести всех сотрудников',
'2 - Добавить сотрудника',
'3 - Изменить данные сотрудника (по номеру)', # id оставляем, все остальные данные меняем одной строкой
'4 - Удалить сотрудника (по номеру)', # вынести в функцию, файл в список , списки перебирать , находим совпадение по ид и через ремув удаляем
'5 - Найти среднюю зарплату по должности',
'6 - Найти средний возраст по введенному отделу',
'7 - Удалить сотрудников по отделу',
'8 - Провести индексацию на х% у кого стаж выше n лет',
'9 - Отсортировать по зп в порядке убывания и по стажу по возрастанию',
'10 - Найти всех сотрудников по диапазону возраста (start end)']
#вынести в функцию чтение файла в список и запись списка в файл

def print_menu():
    print("\n\n" + '\n'.join(menu) + "\n")


def print_employees(file_name):
    with open(file_name, "r", encoding="UTF-8") as file:
        for line in file:
            print(line, end="")


def add_employee(file_name):
    from random import randint
    cols = None
    new_id = None
    exist_ids = []
    with open(file_name, "r", encoding="UTF-8") as file:
        cols = file.readline()
        exist_ids = [int(line.split()[0]) for line in file.readlines()]
    empl = input(f'введите поля через пробел\n{" ".join(cols.split()[1:])}\n')
    while True:
        new_id = randint(1, 999)
        if new_id not in exist_ids:
            break
    with open(file_name, "a", encoding="UTF-8") as file:
        file.write(f'\n{new_id} {empl}')


def average_salary(file_name):
    post_salary = {}
    with open(file_name, "r", encoding="UTF-8") as file:
        for line in file.readlines()[1:]:
            lst = line.strip().split()
            job, salary = lst[4], int(lst[-1])
            if job not in post_salary:
                post_salary[job] = [salary, 1]
            else:
                post_salary[job][0] += salary
                post_salary[job][1] += 1
        return {job: round(lst[0] / lst[1], 3) for job, lst in post_salary.items()}


def change_data(file_name):
    pers_id = int(input('id сотрудника: '))
    new_data = input('введите фамилия имя возраст должность отдел стаж зарплата\n').split()

    lst = []
    with open(file_name, "r", encoding="UTF-8") as file:
        for line in file.readlines():
            lst.append(line.strip().split())
        for i in range(1, len(lst)):
            id_ = int(lst[i][0])
            if id_ == pers_id:
                lst[i] = [str(id_)] + new_data
                break

    with open(file_name, "w", encoding="UTF-8") as file:
        ln = len(lst)
        for i in range(ln):
            line = " ".join(lst[i])
            if i != ln - 1:
                file.writelines(line + "\n")
            else:
                file.writelines(line)

def delete_employee(file_name):
    pers_del_id = int(input('id сотрудника для удаления: '))
    lst = []
    with open(file_name, "r", encoding="UTF-8") as file:
        for line in file.readlines():
            lst.append(line.strip().split())
        for el in lst[1:]:
            if int(el[0]) == pers_del_id:
                lst.remove(el)
                break

    with open(file_name, "w", encoding="UTF-8") as file:
        ln = len(lst)
        for i in range(ln):
            line = " ".join(lst[i])
            if i != ln - 1:
                file.writelines(line + "\n")
            else:
                file.writelines(line)




def average_age(file_name):
    depart_name = input('отдел: ')
    ages = 0
    k = 0
    with open(file_name, "r", encoding="UTF-8") as file:
        for line in file.readlines()[1:]:
            lst = line.strip().split()
            age, depart = int(lst[3]), lst[5]
            if depart == depart_name:
                ages += age
                k += 1
        return f'средний возраст по отделу {depart_name}: {round(ages/k, 1)}'


def delete_dep(file_name):
    dep_del = input('название департамента для удаления: ')
    lst = []
    with open(file_name, "r", encoding="UTF-8") as file:
        for line in file.readlines():
            lst.append(line.strip().split())
            for el in lst:
                if el[5] == dep_del:
                    lst.remove(el)

    with open(file_name, "w", encoding="UTF-8") as file:
        ln = len(lst)
        for i in range(ln):
            line = " ".join(lst[i])
            if i != ln - 1:
                file.writelines(line + "\n")
            else:
                file.writelines(line)

def indexation(file_name):
    percent = 1 + (int(input('индексация на (%): ')))/100
    year_exp = int(input('введите кол-во лет: '))

    lst = []
    with open(file_name, "r", encoding="UTF-8") as file:
        for line in file.readlines():
            lst.append(line.strip().split())
        for i in range(1, len(lst)):
            year = int(lst[i][6])
            if year >= year_exp:
                lst[i][7] = str(round(int(lst[i][7]) * percent))


    with open(file_name, "w", encoding="UTF-8") as file:
        ln = len(lst)
        for i in range(ln):
            line = " ".join(lst[i])
            if i != ln - 1:
                file.writelines(line + "\n")
            else:
                file.writelines(line)
                
'Отсортировать по зп в порядке убывания и по стажу по возрастанию'
def sort_empl(file_name):
    lst = []
    with open(file_name, "r", encoding="UTF-8") as file:
        for line in file.readlines():
            lst.append(line.strip().split())
        for i in range(1, len(lst)):
            year = int(lst[i][6])
            if year >= year_exp:
                lst[i][7] = str(round(int(lst[i][7]) * percent))

    with open(file_name, "w", encoding="UTF-8") as file:
        ln = len(lst)
        for i in range(ln):
            line = " ".join(lst[i])
            if i != ln - 1:
                file.writelines(line + "\n")
            else:
                file.writelines(line)

file_name = "employees.txt" #input('введите название файла: ')
while True:
    print_menu()
    action = int(input('какое действие делаем?: '))
    print()
    match action:
        case 0:
            break
        case 1:
            print_employees(file_name)
        case 2:
            add_employee(file_name)
        case 3:
            change_data(file_name)
        case 4:
            delete_employee(file_name)
        case 5:
            print(average_salary(file_name))
        case 6:
            print(average_age(file_name))
        case 7:
            delete_dep(file_name)
        case 8:
            indexation(file_name)
        case 9:
            sort_empl(file_name)




# if action == 3:
#     pers_id = input('id сотрудника: ')
#     edit_data = input('что меняем?: ')
#     new_data = input('на что меняем?: ')
#     if edit_data in first_str:
#         ind_new_el = first_str.index(edit_data)
#         for i in range(len(db_empl)):
#             if db_empl[i][0] == pers_id:
#                 db_empl[i][ind_new_el] = new_data
#     else:
#         print('это поменять нельзя:(')
#     with open("employees.txt", "w", encoding="UTF-8") as file_empl:
#         file_empl.writelines(" ".join(first_str))
#         for line in db_empl[1:]:
#             file_empl.writelines("\n" +" ".join(line))
#
# if action == 4:
#     del_id = input('id сотрудника: ')
#     for i in range(len(db_empl)):
#         if db_empl[i][0] == del_id:
#             db_empl.pop(i)
#     with open("employees.txt", "w", encoding="UTF-8") as file_empl:
#         file_empl.writelines(" ".join(first_str))
#         for line in db_empl[1:]:
#             file_empl.writelines("\n" +" ".join(line))
#








