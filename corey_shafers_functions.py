# def hello_func():
#     return 'hello function.'

# print(hello_func())








# def student_info(*args, **kwargs):
#     print(args)
#     print(kwargs)

# courses = ['maths', 'art']
# info = {'name': 'john', 'age': 22}

# student_info(*courses, **info)










# month_days = [0, 31, 28, 31, 30, 31, 31, 30, 31, 30, 31]


# def is_leap(year):
#     # return True for leap years, false for non_leap years.
#     return year % 4 == 0 and (year % 100 != 0 or year % 400 == 0)


# def days_in_month(year, month):
#     if not 1 <= month <= 12:
#         return 'invalid month'
    
#     if month == 2 and is_leap(year):
#         return 29
    
#     return month_days[month]

# print(is_leap(2020))
# print(days_in_month(2017, 2))


































