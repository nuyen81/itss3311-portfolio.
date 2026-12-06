# FILE HEADER
# =========================================================
# ITSS 3311 - Assignment 2: Profile Card Builder
# Student Name: Nathan Nguyen
# Date: 9/7/26
# File: profile_card.py
#
# Description:
# Collects a user's name, age, hobby, and city, calculates
# their birth year, and prints a labeled profile card.
# Uses: variables, input(), int(), subtraction, print()
# =========================================================
#
name = input("Enter your name: ")
age = int(input("Enter your age: " ))
current_year = 2026
birth_year = current_year - age
hobby = input("Enter your hobby: ")
city = input("Enter your city: ")

print("\n----- PROFILE CARD -----")
print("Name: ",name)
print("Age: ",age)
print("Birth Year: ",birth_year)
print("Hobby: ",hobby)
print("City: ",city)
print("-------------------------")