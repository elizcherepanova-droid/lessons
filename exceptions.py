# print(5 + "hello")

# a = int(input())
# b = int(input())
# if b == 5:
#     raise TypeError("dont like divide 5")
# print(a / b)


a = int(input())
b = int(input())

try:
    print(a / b)
except (ValueError,  ZeroDivisionError):
    print("None")
# except ZeroDivisionError:
#     print(0)
finally:
    print("FINAL")