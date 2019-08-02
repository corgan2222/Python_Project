import time as t1
import math as m1
#
#
# # Q(1): A Robot moves in a Plane starting from the origin point (0,0). The robot can move toward UP, DOWN, LEFT, RIGHT
#
#
# # Q(2): program for searching specific data from that list.
#
#
# def selection_sort(a_list):
#     for i in range(len(a_list)):
#         least = i
#         for k in range(i + 1, len(a_list)):
#             if a_list[k] < a_list[least]:
#                 least = k
#         swap(a_list, least, i)
#
#
# def swap(a, x, y):
#     temp = a[x]
#     a[x] = a[y]
#     a[y] = temp
#
#
# my_list = [5.76, 4.7, 25.3, 4.6, 32.4, 55.3, 52.3, 7.6, 7.3, 86.7, 43.5]
# print("\n\nQ(2):\nGiven List : ", my_list)
# selection_sort(my_list)
# print("Sorted List : ", my_list)
#
#
# # Q(3): program for such organization to find whether is it dark outside or not.
#
#
# def weather_update(localtime):
#     if 6 < localtime < 20:
#         print("It's Day OutSide")
#         return
#     else:
#         print("It's Dark Outside")
#         return
#
#
# local_time = t1.localtime().tm_hour
# print("\n\nQ(3): \nCurrent Time : %d:%d" % (t1.localtime().tm_hour, t1.localtime().tm_min))
# weather_update(local_time)
#
#
# # Q(4): program to find distance between two locations when their latitude and longitudes are given.
#
#
# def distance_calculator(lat1, lon1, lat2, lon2):
#     p = 0.017453292519943295
#     cal = 0.5 - m1.cos((lat2 - lat1) * p) / 2 + m1.cos(lat1 * p) * m1.cos(lat2 * p) * (
#             1 - m1.cos((lon2 - lon1) * p)) / 2
#     earth_radius = 6371
#     radius = earth_radius * 2
#     distance = round(radius * m1.asin(m1.sqrt(cal)), 2)
#     return distance
#
#
# lat_1 = 13.6
# lon_1 = 15.6
# lat_2 = 14.5
# lon_2 = 17.3
# print("\n\nQ(4):\nGiven Values For Distance\nLatitude 1 : %d\nLongitude 1 : %d\nLatitude 2 : %d\nLongitude 2 : %d" % (
#     lat_1, lon_1, lat_2, lon_2))
# print("\nDistance Between Locations : %d km" % distance_calculator(lat_1, lon_1, lat_2, lon_2))
#
# # Q(5): Bank system. with Options:  cash withdraw, cash credit, change password. with user Input
#
# print("\n\nQ(5):\n")
#
# account_name = ""
# deposit_amount = 0
# created_password = ""
#
#
# def banking():
#     print("------------Apna Bank------------")
#     print("Enter 0 For Create Account")
#     print("Enter 1 For Cash Withdrawal")
#     print("Enter 2 For Cash Deposit")
#     print("Enter 3 For Change Password")
#     print("Enter 4 For Account Information")
#     print("Enter 5 For Exit Banking")
#     print("---------------------------------")
#     inp = int(input("\nEnter Your Option -: "))
#     print("\n")
#     if inp == 0:
#         create_account()
#         return
#     elif inp == 1:
#         cash_withdraw()
#         return
#     elif inp == 2:
#         cash_credit()
#         return
#     elif inp == 3:
#         change_password()
#         return
#     elif inp == 4:
#         account_information()
#         return
#     else:
#         print("Exit Successfully")
#         return
#
#
# def create_account():
#     print("---------Create Account---------")
#     acc_name = input("Enter Your Name : ")
#     dep_amt = int(input("Enter Deposit Amount : "))
#     pass_word = input("Enter Your Password : ")
#     global account_name, deposit_amount, created_password
#     account_name = acc_name
#     deposit_amount = dep_amt
#     created_password = pass_word
#     print("\nAccount Created Successfully\n")
#     print("---------------------------------")
#     return banking()
#
#
# def cash_withdraw():
#     print("---------Cash Withdrawal---------")
#     with_amt = int(input("Enter Withdrawal Amount : "))
#     global deposit_amount
#     if with_amt < deposit_amount:
#         deposit_amount = deposit_amount - with_amt
#         print("\nCash Withdrawal Successfully\n")
#         print("Current Balance is : %d\n" % deposit_amount)
#     else:
#         print("\nInsufficient Account Balance\n")
#     print("---------------------------------")
#     return banking()
#
#
# def cash_credit():
#     print("---------Cash Deposit---------")
#     dep_amt = int(input("Enter Deposit Amount : "))
#     global deposit_amount
#     deposit_amount = deposit_amount + dep_amt
#     print("\nCash Deposit Successfully\n")
#     print("Current Balance is : %d\n" % deposit_amount)
#     print("-------------------------------")
#     return banking()
#
#
# def change_password():
#     print("---------Change Password---------")
#     global created_password
#     chge_pass = input("Enter Old Password : ")
#     if created_password == chge_pass:
#         new_pass = input("Enter New Password : ")
#         created_password = new_pass
#         print("\nPassword Changed Successfully\n")
#     else:
#         print("\nWrong Password Try Again\n")
#     print("----------------------------------")
#     return banking()
#
#
# def account_information():
#     print("---------Account Information---------")
#     global created_password, deposit_amount, account_name
#     print("\nAccount Name : %s\nAccount Balance : %d\nAccount Password: %s\n" % (
#         account_name, deposit_amount, created_password))
#     print("-------------------------------------")
#     return banking()
#
#
# banking()
#
# # Q(6): Divisible by 7 but are not a multiple of 5, between 2000 and 3200 in a comma-separated on a single line.
# print("\n\nQ(6):\n")
# inline = []
# for x in range(2000, 3201):
#     if (x % 7) == 0:
#         y = x / 5.0
#         if (y % 5) != 0:
#             inline.append(str(x))
# print(",".join(inline))
#
# # Q(7): compute the factorial of a given numbers. Use recursion to find it.
# print("\n\nQ(7):\n")
#
#
# def recursion_factorial(number):
#     if number == 1:
#         return number
#     else:
#         return number * recursion_factorial(number - 1)
#
#
# number_input = int(input("Enter a Number: "))
# print("The Factorial of %d is : %d" % (number_input, recursion_factorial(number_input)))
#
# # Q(8): calculates and prints the value according to the given formula: Q = Square root of [(2 * C * D)/H]
#
# print("\n\nQ(8):\n")
#
#
# def square_root(i1, i2, i3):
#     c = 50
#     h = 30
#     arg = [i1, i2, i3]
#     print(type(arg))
#
#
#     # formula = (2 * c * inp_1) / h
#     # sqr_root = m1.sqrt(formula)
#     # print("Square of %d : " % inp_1, round(sqr_root))
#     return
#
#
# na = []
#
# for x in range(3):
#     number_input = int(input("Enter %d Number : " % x))
#     na.append(number_input)
#
# square_root(na[0], na[1], na[2])
# # print("The Factorial of %d is : %d" % (number_input, recursion_factorial(number_input)))
# import time as t1
# import math as m1
#
#
# # Q(1): A Robot moves in a Plane starting from the origin point (0,0). The robot can move toward UP, DOWN, LEFT, RIGHT
#
#
# # Q(2): program for searching specific data from that list.
#
#
# def selection_sort(a_list):
#     for i in range(len(a_list)):
#         least = i
#         for k in range(i + 1, len(a_list)):
#             if a_list[k] < a_list[least]:
#                 least = k
#         swap(a_list, least, i)
#
#
# def swap(a, x, y):
#     temp = a[x]
#     a[x] = a[y]
#     a[y] = temp
#
#
# my_list = [5.76, 4.7, 25.3, 4.6, 32.4, 55.3, 52.3, 7.6, 7.3, 86.7, 43.5]
# print("\n\nQ(2):\nGiven List : ", my_list)
# selection_sort(my_list)
# print("Sorted List : ", my_list)
#
#
# # Q(3): program for such organization to find whether is it dark outside or not.
#
#
# def weather_update(localtime):
#     if 6 < localtime < 20:
#         print("It's Day OutSide")
#         return
#     else:
#         print("It's Dark Outside")
#         return
#
#
# local_time = t1.localtime().tm_hour
# print("\n\nQ(3): \nCurrent Time : %d:%d" % (t1.localtime().tm_hour, t1.localtime().tm_min))
# weather_update(local_time)
#
#
# # Q(4): program to find distance between two locations when their latitude and longitudes are given.
#
#
# def distance_calculator(lat1, lon1, lat2, lon2):
#     p = 0.017453292519943295
#     cal = 0.5 - m1.cos((lat2 - lat1) * p) / 2 + m1.cos(lat1 * p) * m1.cos(lat2 * p) * (
#             1 - m1.cos((lon2 - lon1) * p)) / 2
#     earth_radius = 6371
#     radius = earth_radius * 2
#     distance = round(radius * m1.asin(m1.sqrt(cal)), 2)
#     return distance
#
#
# lat_1 = 13.6
# lon_1 = 15.6
# lat_2 = 14.5
# lon_2 = 17.3
# print("\n\nQ(4):\nGiven Values For Distance\nLatitude 1 : %d\nLongitude 1 : %d\nLatitude 2 : %d\nLongitude 2 : %d" % (
#     lat_1, lon_1, lat_2, lon_2))
# print("\nDistance Between Locations : %d km" % distance_calculator(lat_1, lon_1, lat_2, lon_2))
#
# # Q(5): Bank system. with Options:  cash withdraw, cash credit, change password. with user Input
#
# print("\n\nQ(5):\n")
#
# account_name = ""
# deposit_amount = 0
# created_password = ""
#
#
# def banking():
#     print("------------Apna Bank------------")
#     print("Enter 0 For Create Account")
#     print("Enter 1 For Cash Withdrawal")
#     print("Enter 2 For Cash Deposit")
#     print("Enter 3 For Change Password")
#     print("Enter 4 For Account Information")
#     print("Enter 5 For Exit Banking")
#     print("---------------------------------")
#     inp = int(input("\nEnter Your Option -: "))
#     print("\n")
#     if inp == 0:
#         create_account()
#         return
#     elif inp == 1:
#         cash_withdraw()
#         return
#     elif inp == 2:
#         cash_credit()
#         return
#     elif inp == 3:
#         change_password()
#         return
#     elif inp == 4:
#         account_information()
#         return
#     else:
#         print("Exit Successfully")
#         return
#
#
# def create_account():
#     print("---------Create Account---------")
#     acc_name = input("Enter Your Name : ")
#     dep_amt = int(input("Enter Deposit Amount : "))
#     pass_word = input("Enter Your Password : ")
#     global account_name, deposit_amount, created_password
#     account_name = acc_name
#     deposit_amount = dep_amt
#     created_password = pass_word
#     print("\nAccount Created Successfully\n")
#     print("---------------------------------")
#     return banking()
#
#
# def cash_withdraw():
#     print("---------Cash Withdrawal---------")
#     with_amt = int(input("Enter Withdrawal Amount : "))
#     global deposit_amount
#     if with_amt < deposit_amount:
#         deposit_amount = deposit_amount - with_amt
#         print("\nCash Withdrawal Successfully\n")
#         print("Current Balance is : %d\n" % deposit_amount)
#     else:
#         print("\nInsufficient Account Balance\n")
#     print("---------------------------------")
#     return banking()
#
#
# def cash_credit():
#     print("---------Cash Deposit---------")
#     dep_amt = int(input("Enter Deposit Amount : "))
#     global deposit_amount
#     deposit_amount = deposit_amount + dep_amt
#     print("\nCash Deposit Successfully\n")
#     print("Current Balance is : %d\n" % deposit_amount)
#     print("-------------------------------")
#     return banking()
#
#
# def change_password():
#     print("---------Change Password---------")
#     global created_password
#     chge_pass = input("Enter Old Password : ")
#     if created_password == chge_pass:
#         new_pass = input("Enter New Password : ")
#         created_password = new_pass
#         print("\nPassword Changed Successfully\n")
#     else:
#         print("\nWrong Password Try Again\n")
#     print("----------------------------------")
#     return banking()
#
#
# def account_information():
#     print("---------Account Information---------")
#     global created_password, deposit_amount, account_name
#     print("\nAccount Name : %s\nAccount Balance : %d\nAccount Password: %s\n" % (
#         account_name, deposit_amount, created_password))
#     print("-------------------------------------")
#     return banking()
#
#
# banking()
#
# # Q(6): Divisible by 7 but are not a multiple of 5, between 2000 and 3200 in a comma-separated on a single line.
# print("\n\nQ(6):\n")
# inline = []
# for x in range(2000, 3201):
#     if (x % 7) == 0:
#         y = x / 5.0
#         if (y % 5) != 0:
#             inline.append(str(x))
# print(",".join(inline))
#
# # Q(7): compute the factorial of a given numbers. Use recursion to find it.
# print("\n\nQ(7):\n")
#
#
# def recursion_factorial(number):
#     if number == 1:
#         return number
#     else:
#         return number * recursion_factorial(number - 1)
#
#
# number_input = int(input("Enter a Number: "))
# print("The Factorial of %d is : %d" % (number_input, recursion_factorial(number_input)))
#
# Q(8): calculates and prints the value according to the given formula: Q = Square root of [(2 * C * D)/H]

# print("\n\nQ(8):\n")

#
# def square_root(i1, i2, i3):
#     c = 50
#     h = 30
#     arg = [i1, i2, i3]
#     out = []
#     for x1 in range(3):
#         formula = (2 * c * arg[x1]) / h
#         sqr_root = m1.sqrt(formula)
#         output = int(sqr_root)
#         out.append(output)
#     print("Given Values for Square Roots : %d,%d,%d" % (arg[0], arg[1], arg[2]))
#     print("Square Roots  of Given Values : %d,%d,%d" % (out[0], out[1], out[2]))
#     return
#
#
# na = []
#
# number_input = input("Enter 3 Numbers with Comma For Square Root : ")
# spl_val = number_input.split(",")
# for xv in spl_val:
#     gv = int(xv)
#     na.append(gv)
#
# square_root(na[0], na[1], na[2])


# Q(9): calculates and prints the value according to the given formula: Q = Square root of [(2 * C * D)/H]





