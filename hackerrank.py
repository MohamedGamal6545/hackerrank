if __name__ == '__main__':
    print("Hello, World!")
--------------------------------------------
import math
import os
import random
import re
import sys

if __name__ == '__main__':
    n = int(input().strip())

    if n % 2 != 0:
        print("Weird")
    elif 2 <= n <= 5:
        print("Not Weird")
    elif 6 <= n <= 20:
        print("Weird")
    else:
        print("Not Weird")
--------------------------------------------
if n % 2 != 0:
        print("Weird")
    elif 2 <= n <= 5:
        print("Not Weird")
    elif 6 <= n <= 20:
        print("Weird")
    else:
        print("Not Weird")
-----------------------------------------------
if __name__ == '__main__':
    a = int(input())
    b = int(input())
    
    print(a + b)
    print(a - b)
    print(a * b)
---------------------------------------------------
if __name__ == '__main__':
    a = int(input())
    b = int(input())
    
    print(a // b)
    print(a / b)
----------------------------------------------------
if __name__ == '__main__':
    n = int(input())
    
    for i in range(n):
        print(i ** 2)
----------------------------------------------------
def is_leap(year):
    leap = False
    
    if (year % 4 == 0 and year % 100 != 0) or (year % 400 == 0):
        leap = True
        
    return leap

year = int(input())
print(is_leap(year))
-------------------------------------------------------------
if __name__ == '__main__':
    n = int(input())
    
    for i in range(1, n + 1):
        print(i, end='')
----------------------------------------------------
if __name__ == '__main__':
    x = int(input())
    y = int(input())
    z = int(input())
    n = int(input())
    
    result = [[i, j, k] for i in range(x + 1) for j in range(y + 1) for k in range(z + 1) if i + j + k != n]
    print(result)
--------------------------------------------------------------------
if __name__ == '__main__':
    n = int(input())
    
    for i in range(1, n + 1):
        print(i, end='')
------------------------------------
def merge_the_tools(string, k):
    for i in range(0, len(string), k):
        sub_string = string[i:i + k]
        seen = set()
        result = []
        for char in sub_string:
            if char not in seen:
                seen.add(char)
                result.append(char)
        print(''.join(result))

if __name__ == '__main__':
    string, k = input(), int(input())
    merge_the_tools(string, k)
----------------------------------------------
def merge_the_tools(string, k):
    for i in range(0, len(string), k):
        sub_string = string[i:i + k]
        seen = set()
        result = []
        for char in sub_string:
            if char not in seen:
                seen.add(char)
                result.append(char)
        print(''.join(result))

if __name__ == '__main__':
    string, k = input(), int(input())
    merge_the_tools(string, k)
------------------------------------------------
cube = lambda x: x ** 3

def fibonacci(n):
    fib_list = []
    a, b = 0, 1
    for _ in range(n):
        fib_list.append(a)
        a, b = b, a + b
    return fib_list

if __name__ == '__main__':
    n = int(input())
    print(list(map(cube, fibonacci(n))))
--------------------------------------------------
import re

def fun(s):
    pattern = r'^[a-zA-Z0-9_-]+@[a-zA-Z0-9]+\.[a-zA-Z]{1,3}$'
    return bool(re.match(pattern, s))

def filter_mail(emails):
    return list(filter(fun, emails))

if __name__ == '__main__':
    n = int(input())
    emails = []
    for _ in range(n):
        emails.append(input())

filtered_emails = filter_mail(emails)
filtered_emails.sort()
print(filtered_emails)
-------------------------------------------------------------
from fractions import Fraction
from functools import reduce

def product(fracs):
    t = reduce(lambda x, y: x * y, fracs)
    return t.numerator, t.denominator

if __name__ == '__main__':
    fracs = []
    for _ in range(int(input())):
        fracs.append(Fraction(*map(int, input().split())))
    result = product(fracs)
    print(*result)
-----------------------------------------------
from html.parser import HTMLParser

class MyHTMLParser(HTMLParser):
    def handle_starttag(self, tag, attrs):
        print(f"Start : {tag}")
        for attr, value in attrs:
            print(f"-> {attr} > {value}")

    def handle_endtag(self, tag):
        print(f"End   : {tag}")

    def handle_startendtag(self, tag, attrs):
        print(f"Empty : {tag}")
        for attr, value in attrs:
            print(f"-> {attr} > {value}")

parser = MyHTMLParser()
n = int(input())
html_code = "".join([input() for _ in range(n)])
parser.feed(html_code)
-------------------------------------------
from html.parser import HTMLParser

class MyHTMLParser(HTMLParser):
    def handle_comment(self, data):
        if '\n' in data:
            print(">>> Multi-line Comment")
        else:
            print(">>> Single-line Comment")
        print(data)

    def handle_data(self, data):
        if data != '\n':
            print(">>> Data")
            print(data)

html = ""
for i in range(int(input())):
    html += input().rstrip() + '\n'

parser = MyHTMLParser()
parser.feed(html)
parser.close()
------------------------------------------------------
from html.parser import HTMLParser

class MyHTMLParser(HTMLParser):
    def handle_starttag(self, tag, attrs):
        print(tag)
        for attr, value in attrs:
            print(f"-> {attr} > {value}")

    def handle_startendtag(self, tag, attrs):
        print(tag)
        for attr, value in attrs:
            print(f"-> {attr} > {value}")

parser = MyHTMLParser()
n = int(input())
html_code = "".join([input() for _ in range(n)])
parser.feed(html_code)
------------------------------------------
import re

def validate_uid(uid):
    if len(uid) != 10:
        return "Invalid"
    if not uid.isalnum():
        return "Invalid"
    if len(set(uid)) != 10:
        return "Invalid"
    if len(re.findall(r'[A-Z]', uid)) < 2:
        return "Invalid"
    if len(re.findall(r'[0-9]', uid)) < 3:
        return "Invalid"
    return "Valid"

if __name__ == '__main__':
    t = int(input())
    for _ in range(t):
        uid = input().strip()
        print(validate_uid(uid))
--------------------------------------------
import re

def validate_card(card):
    # Check general structure (16 digits or 4 groups of 4 digits separated by hyphen)
    pattern1 = r'^[456]\d{3}(-?\d{4}){3}$'
    if not re.match(pattern1, card):
        return "Invalid"
    
    # Remove hyphens to test consecutive digits
    raw_card = card.replace('-', '')
    
    # Check for 4 or more consecutive identical digits
    pattern2 = r'(\d)\1{3,}'
    if re.search(pattern2, raw_card):
        return "Invalid"
        
    return "Valid"

if __name__ == '__main__':
    n = int(input())
    for _ in range(n):
        card = input().strip()
        print(validate_card(card))
-----------------------------------------------------
regex_integer_in_range = r"^[1-9][0-9]{5}$" 
regex_alternating_repetitive_digit_pair = r"(\d)(?=\d\1)"

import re
P = input()

print (bool(re.match(regex_integer_in_range, P)) 
and len(re.findall(regex_alternating_repetitive_digit_pair, P)) < 2)
---------------------------------------------------
if __name__ == '__main__':
    x = int(input())
    y = int(input())
    z = int(input())
    n = int(input())
    
    result = [[i, j, k] for i in range(x + 1) for j in range(y + 1) for k in range(z + 1) if i + j + k != n]
    print(result)
-------------------------------------
if __name__ == '__main__':
    n = int(input())
    arr = map(int, input().split())
    
    unique_scores = list(set(arr))
    unique_scores.sort()
    print(unique_scores[-2])
-----------------------------------------------
if __name__ == '__main__':
    students = []
    for _ in range(int(input())):
        name = input()
        score = float(input())
        students.append([name, score])
    
    # Extract all unique scores and sort them
    scores = sorted(list(set(s[1] for s in students)))
    second_lowest_score = scores[1]
    
    # Get names of students with the second lowest score
    names = [s[0] for s in students if s[1] == second_lowest_score]
    
    # Sort names alphabetically and print each on a new line
    names.sort()
    for name in names:
        print(name)
----------------------------------------------
if __name__ == '__main__':
    n = int(input())
    student_marks = {}
    for _ in range(n):
        name, *line = input().split()
        scores = list(map(float, line))
        student_marks[name] = scores
    query_name = input()
    
    # Get scores for the query_name and calculate the average
    scores = student_marks[query_name]
    average = sum(scores) / len(scores)
    
    # Print the result formatted to 2 decimal places
    print(f"{average:.2f}")
----------------------------------------------------
import operator

def person_lister(f):
    def inner(people):
        # Sort people by age (index 2) converted to integer
        sorted_people = sorted(people, key=lambda x: int(x[2]))
        return [f(person) for person in sorted_people]
    return inner

@person_lister
def name_format(person):
    return ("Mr. " if person[3] == "M" else "Ms. ") + person[0] + " " + person[1]

if __name__ == '__main__':
    people = [input().split() for i in range(int(input()))]
    print(*name_format(people), sep='\n')
-------------------------------------------
if __name__ == '__main__':
    n = int(input())
    english_set = set(map(int, input().split()))
    m = int(input())
    french_set = set(map(int, input().split()))
    
    # Calculate symmetric difference and print the count
    result = english_set.symmetric_difference(french_set)
    print(len(result))
--------------------------------------------
if __name__ == '__main__':
    _ = int(input())
    A = set(map(int, input().split()))
    n = int(input())
    
    for _ in range(n):
        operation, _ = input().split()
        other_set = set(map(int, input().split()))
        
        # Call the mutation method dynamically on set A
        getattr(A, operation)(other_set)
        
    print(sum(A))
-----------------------------------------
if __name__ == '__main__':
    k = int(input())
    room_numbers = list(map(int, input().split()))
    
    unique_rooms = set(room_numbers)
    
    # Calculate the captain's room number using the mathematical formula
    captain_room = (sum(unique_rooms) * k - sum(room_numbers)) // (k - 1)
    
    print(captain_room)
-------------------------------
if __name__ == '__main__':
    t = int(input())
    for _ in range(t):
        _ = int(input())
        a = set(map(int, input().split()))
        _ = int(input())
        b = set(map(int, input().split()))
        
        print(a.issubset(b))




