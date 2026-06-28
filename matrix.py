# a = [[1, 3, 5],
#      [2, 6, 7],
#      [9, 8, 0]]
# s = 0
#
# for i in range(3):
#     for j in range(3):
#         # print(i, j, a[i][j])
#         s += a[i][j]
# print(s)

# s = 0
# for list_ in a:
#     s += sum(list_)
# print(s)


# n = int(input("Введите кол-во строк: "))
# m = int(input("Введите кол-во столбцов: "))
#
# lst = []
# for i in range(1, n+1):
#     print(f"введите {i} строку")
#     while True:
#         line = input().split()
#         if len(line) == m:
#             lst.append(list(map(int, line)))
#             break
#         print("неверное кол-во элементов")
#
#
# print(lst)

# ---

# for j in range(m):
#     s = 0
#     for i in range(n):
#         s += lst[i][j]
#     print(s)
