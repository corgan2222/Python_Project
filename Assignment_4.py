import time as t1
import math as m1
import datetime as day_time


# Q(1): A Robot moves in a Plane starting from the origin point (0,0). The robot can move toward UP, DOWN, LEFT, RIGHT


# Q(2): program for searching specific data from that list.


def selection_sort(a_list):
    for i in range(len(a_list)):
        least = i
        for k in range(i + 1, len(a_list)):
            if a_list[k] < a_list[least]:
                least = k
        swap(a_list, least, i)


def swap(a, x, y):
    temp = a[x]
    a[x] = a[y]
    a[y] = temp


my_list = [5.76, 4.7, 25.3, 4.6, 32.4, 55.3, 52.3, 7.6, 7.3, 86.7, 43.5]
print("\n\nQ(2):\nGiven List : ", my_list)
selection_sort(my_list)
print("Sorted List : ", my_list)


# Q(3): program for such organization to find whether is it dark outside or not.


def weather_update(localtime):
    if 6 < localtime < 20:
        print("It's Day OutSide")
        return
    else:
        print("It's Dark Outside")
        return


local_time = t1.localtime().tm_hour
print("\n\nQ(3): \nCurrent Time : %d:%d" % (t1.localtime().tm_hour, t1.localtime().tm_min))
weather_update(local_time)


# Q(4): program to find distance between two locations when their latitude and longitudes are given.


def distance_calculator(lat1, lon1, lat2, lon2):
    p = 0.017453292519943295
    cal = 0.5 - m1.cos((lat2 - lat1) * p) / 2 + m1.cos(lat1 * p) * m1.cos(lat2 * p) * (
            1 - m1.cos((lon2 - lon1) * p)) / 2
    earth_radius = 6371
    radius = earth_radius * 2
    distance = round(radius * m1.asin(m1.sqrt(cal)), 2)
    return distance


lat_1 = 13.6
lon_1 = 15.6
lat_2 = 14.5
lon_2 = 17.3
print("\n\nQ(4):\nGiven Values For Distance\nLatitude 1 : %d\nLongitude 1 : %d\nLatitude 2 : %d\nLongitude 2 : %d" % (
    lat_1, lon_1, lat_2, lon_2))
print("\nDistance Between Locations : %d km" % distance_calculator(lat_1, lon_1, lat_2, lon_2))

# Q(5): Bank system. with Options:  cash withdraw, cash credit, change password. with user Input

print("\n\nQ(5):\n")

account_name = ""
deposit_amount = 0
created_password = ""


def banking():
    print("---------Apna Bank---------")
    print("Enter 0 For Create Account")
    print("Enter 1 For Cash Withdrawal")
    print("Enter 2 For Cash Deposit")
    print("Enter 3 For Change Password")
    print("Enter 4 For Account Information")
    print("Enter 5 For Exit Banking")
    print("---------------------------")
    inp = int(input("\nEnter Your Option\n"))
    if inp == 0:
        create_account()
        return
    elif inp == 1:
        cash_withdraw()
        return
    elif inp == 2:
        cash_credit()
        return
    elif inp == 3:
        change_password()
        return
    elif inp == 4:
        account_information()
        return
    else:
        print("Exit Successfully")
        return


def create_account():
    acc_name = input("Enter Your Name : ")
    dep_amt = int(input("Enter Deposit Amount : "))
    pass_word = input("Enter Your Password")
    global account_name, deposit_amount, created_password
    account_name = acc_name
    deposit_amount = dep_amt
    created_password = pass_word
    print("\nAccount Created Successfully\n")
    return banking()


def cash_withdraw():
    with_amt = int(input("Enter Withdrawal Amount : "))
    global deposit_amount
    if with_amt < deposit_amount:
        deposit_amount = deposit_amount - with_amt
        print("\nCash Withdrawal Successfully\n")
        print("Current Balance is : %d\n" % deposit_amount)
    else:
        print("\nInsufficient Account Balance\n")
    return banking()


def cash_credit():
    dep_amt = int(input("Enter Deposit Amount : "))
    global deposit_amount
    deposit_amount = deposit_amount + dep_amt
    print("\nCash Deposit Successfully\n")
    print("Current Balance is : %d\n" % deposit_amount)
    return banking()


def change_password():
    global created_password
    chge_pass = input("Enter Old Password : ")
    if created_password == chge_pass:
        new_pass = input("Enter New Password : ")
        created_password = new_pass
        print("\nPassword Changed Successfully\n")
    else:
        print("\nWrong Password Try Again\n")
    return banking()


def account_information():
    global created_password, deposit_amount, account_name
    print("---------Account Information---------")
    print("\nAccount Name : %s\nAccount Balance : %d\nAccount Password: %s\n" % (
        account_name, deposit_amount, created_password))
    print("-------------------------------------")

    return banking()


banking()


