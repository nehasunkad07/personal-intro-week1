# -*- coding: utf-8 -*-
"""
Personal Introduction Program
Week 1 Project - Python Basics
Author: Neha Sunkad (Ammu)

Description:
Asks the user for their name, age, and hobby, stores the answers in
variables, and then displays a friendly, personalized welcome message
using f-strings.
"""

# Ask the user for their personal information
name = input("What is your name? ")
age = input("How old are you? ")
hobby = input("What is your favorite hobby? ")

# Display a friendly welcome message using f-strings
print(f" Welcome {name}! ")
print(f"You are {age} years old and love {hobby}.")
