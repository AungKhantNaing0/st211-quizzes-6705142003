from datetime import date
import time

def get_year():
    return date.today().year

def report_name():
    return f"Report-{get_year()}"

def get_timestamp():
    return int(time.time())
