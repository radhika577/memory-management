# def add_marks(marks):
#     marks.append(95)
#     print("Inside functon :",marks)
# student_marks=[80,85,90,95]
# add_marks(student_marks)
# print("Outside Function :",student_marks)



# def add_marks(marks):
#     marks.append(95)
#     print("Inside functon :",marks)
# student_marks=(80,85,90,95)
# add_marks(student_marks)
# print("Outside Function :",student_marks)


#RECURSION
# def p(n):
#     if(n==1):
#         print(1)
#         return
#     p(n-1)
#     print(n)
# p(10)

# def p(n):
#     if(n==1):
#         print(1)
#         return
    
#     print(n)
#     p(n-1)
# p(10)


# def greet_user():
#     print("Welcome to the application")
# def execute_task(task):
#     print("Starting task......")
#     task()
#     print("Task Completed")
# execute_task(greet_user)
#---------------------------------------------------------------------------------------------------------
#TASK--MeMORY MANAGEMENT
#-------------------------------------------
# import sys
# a=[10,20,30,40,50]
# b=a
# c=a
# print("Checking whether the variable refer to same object using id()")
# print("a :",id(a))
# print("b :",id(b))
# print("c :",id(c))
# print("Checking whether the variable refer to same object using is")
# print(a is b)
# print(b is c)
# print(a is c)
# print("Before :",sys.getrefcount(a))
# del b
# print("After b del :",sys.getrefcount(a))
# del c
# print("After c del :",sys.getrefcount(a))
#--------------------------------------------------------------------
# import copy
# student = {
#     "name": "Asha",
#     "marks": [80, 90, 85],
#      "address": {
#         "city": "Hyderabad",
#         "state": "Telangana"
#     }}
# deep=copy.deepcopy(student)
# shallow=copy.copy(student)
# shallow["marks"][0]=65
# shallow["address"]["city"]="Banglore"
# print("Shallow Copy :",shallow)
# print("Original after Shallow Copy :",student)
# print("--------------------------------------------------------")
# deep["marks"][1]=100
# deep["address"]["state"]="Tamil Nadu"
# print("Deep Copy :",deep)
# print("Original after Deep Copy :",student)
#------------------------------------------------------------------------------------------------------------

# def payment_process(amount,status,success_callback,fail_callback):
#     if status=="Success":
#         success_callback(amount)
#     else:
#         fail_callback(amount)
        

# def success_payment(amount):
#     print(f"Amount ₹{amount} payment is successful. Transaction Completed")

# def failed_payment(amount):
#     print(f"Amount ₹{amount} payment is Failed. Transaction Failed")

# payment_process(300,"Success",success_payment,failed_payment)
# payment_process(700,"Failed",success_payment,failed_payment)
#----------------------------------------------------------------------------------------------------

# myList=[1,2,3,4,5]
# def apply_operation(callback):
#     result=[]
#     for n in myList:
#      result.append(callback(n))
#     return result

# def square_num(n):
#     return n**2
# def cube_num(n):
#     return n**3

# print("Squares :",apply_operation(square_num))
# print("Cubes :",apply_operation(cube_num))

#---------------------------------------------------------------------------------------------------------

# prices = [500, 1000, 1500, 2000, 2500]
# final_price=list(map(lambda price:price +(price*0.18),prices))
# print(final_price)

# def gst_price(price):
#         return price+(price*0.18)

# final_price=list(map(gst_price,prices))
# print(final_price)
#-----------------------------------------------------------------------------------------------------------

# employees = [
#     {"name": "Asha", "salary": 45000},
#     {"name": "Rahul", "salary": 25000},
#     {"name": "Priya", "salary": 60000},
#     {"name": "Kiran", "salary": 35000},
#     {"name": "Arjun", "salary": 75000}
# ]
# def high_salary(employee):
#     return employee["salary"]>40000
# filter_list=list(filter(high_salary,employees))
# print(filter_list)

#-----------------------------------------------------------------------------------------------------------
# from functools import reduce
# numbers = [10, 20, 30, 40, 50]

# def multiply(a,b):
#     return a*b
# res=reduce(multiply,numbers)
# print(res)
#-------------------------------------------------------------------------------------------------------

# from functools import reduce
# numbers = [10, 15, 20, 25, 30, 35, 40, 45, 50]

# def div_by_5(number):
#     return number%5==0

# filter_list=list(filter(div_by_5,numbers))
# print("Filtered Elements :",filter_list)

# def square_num(num):
#     return num*num

# square_list=list(map(square_num,filter_list))
# print("square of filtered elements :",square_list)

# def sum_of_num(a,b):
#     return a+b

# sum_num=reduce(sum_of_num,square_list)
# print("sum of squared elements :",sum_num)
#---------------------------------------------------------------------------------------------------------

# from functools import reduce
# students = [
#     {"name": "Radha", "marks": [80, 75, 90]},
#     {"name": "Krishna", "marks": [60, 70, 65]},
#     {"name": "Janu", "marks": [85, 95, 90]}
# ]
# def caluculate_avg(student):
#     marks=student["marks"]
#     total=sum(marks)
#     avg=total/len(marks)
#     return avg

# average_marks=list(map(caluculate_avg,students))
# print("Average Marks using map :",average_marks)

# def high_avg(average):
#     return average>75
# high_avgs=list(filter(high_avg,average_marks))
# print("Highest Average using filter :",high_avgs)

# def pass_fail(average):
#     if average>40 :
#         return "Pass"
#     else:
#         return "Fail"

# res=list(map(pass_fail,average_marks))
# print(res)

# def class_avg(a,b):
#     return a+b

# class_average=reduce(class_avg,average_marks)
# total_class_average=class_average/len(average_marks)
# print("Total class average using reduce :",total_class_average)

#----------------------------------------------------------------------------------------------------------

# from copy import deepcopy
# from functools import reduce

# employees = [
#     {"name": "Asha", "salary": 45000, "performance": 85},
#     {"name": "Rahul", "salary": 30000, "performance": 70},
#     {"name": "Priya", "salary": 60000, "performance": 95}
# ]
# backup = deepcopy(employees)

# def high_performance(employee):
#     return employee["performance"] > 80

# high_performers = list(filter(high_performance, employees))
# print("High performers:", high_performers)

# def updated_salary(employee):
#     return employee["salary"] + (employee["salary"] * 0.10)

# updated_salaries = list(map(updated_salary, employees))
# print("Updated salaries:", updated_salaries)

# def add(a, b):
#     return a + b

# total_expenditure = reduce(add, updated_salaries)
# print("Total updated salary expenditure:", total_expenditure)

# def performance_feedback(employee):
#     if employee["performance"] > 80:
#         return employee["name"] + ": Excellent performance"
#     else:
#         return employee["name"] + ": Needs improvement"

# feedback = list(map(performance_feedback, employees))
# print("Feedback:", feedback)

# employees[0]["salary"] = 70000

# print("Modified original records:", employees)
# print("Backup records:", backup)