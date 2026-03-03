import random
import time
def generate_random_date(start_date, end_date):
    start_timestamp = time.mktime(time.strptime(start_date, "%Y-%m-%d"))
    end_timestamp = time.mktime(time.strptime(end_date, "%Y-%m-%d"))
    random_timestamp = random.uniform(start_timestamp, end_timestamp)
    return time.strftime("%Y-%m-%d", time.localtime(random_timestamp))


startdate = input("Enter the start date (YYYY-MM-DD): ")
enddate = input("Enter the end date (YYYY-MM-DD): ")
t=generate_random_date(startdate, enddate)
print("Randomly generated date between", startdate, "and", enddate, "is:", t)

