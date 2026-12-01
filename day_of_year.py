"""
CISC 131 Lab 3 - Ian Olson and Oscar Diaz

Validates a date (with leap-year rules) and converts it to its day number
within the year.
"""

def main():
    print(calDayNum(3, 10, 2024))   # 70
    print(calDayNum(1, 1, 2023))    # 1
    print(calDayNum(12, 31, 2024))  # 366
    print(calDayNum(2, 30, 2023))   # -1 (invalid)

def leapYear(year):
    if year % 4 == 0:
        if year % 100 == 0:
            if year % 400 == 0:
                return True
            else:
                return False
        else:
            return True
    return False

def validDate(month, day, year):
    if month < 1 or month > 12:
        return False
    if day < 1 or day > 31:
        return False
    if month in (4, 6, 9, 11) and day > 30:
        return False
    if month == 2:
        max_days = 29 if leapYear(year) else 28
        if day > max_days:
            return False
    return True

def calDayNum(month, day, year):
    if not validDate(month, day, year):
        return -1
    days_in_previous_months = [0, 31, 59, 90, 120, 151, 181, 212, 243, 273, 304, 334]
    day_num = days_in_previous_months[month-1] + day
    if leapYear(year) and month > 2:
        day_num = day_num + 1
    return day_num

main()
