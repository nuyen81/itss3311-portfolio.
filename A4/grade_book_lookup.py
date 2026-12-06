# FILE HEADER
# =========================================================
# ITSS 3311 - Assignment 4: Student Grade Book Lookup
# Student Name: Nathan Nguyen
# Date: September 21, 2026
# File: grade_book_lookup.py
#
# Description:
# Looks up a student in a grade book dictionary. If found,
# reports stats. If not found, offers to add the student.
# Uses: dictionaries, lists, sum(), len(), max(), sorted()
# =========================================================

gradebook = {
    "Peter": [80,92,86],
    "Nathan": [68,77,73],
    "Mary": [98,95,94]
}

name = input("Enter a student's name: ")
if name in gradebook:
    scores = gradebook[name]
    average = sum(scores)/len(scores)
    highest = max(scores)
    above_count = 0
    #Gives number for scores that reach above the average grade
    for s in scores:
        if s > average:
            above_count = above_count + 1
    sorted_scores = sorted(scores, reverse = True)

    print(f"Name: {name}")
    print(f"Scores: {scores}")
    print(f"\tAverage score: {average:.2f}")
    print(f"\tHighest score: {highest}")
    print(f"\tScores above average: {above_count}")
    print(f"\tSorted scores: {sorted_scores}")
else:
    #If name is not in database
    print(f"{name} is not in the gradebook.")
    choice = input(f"Would you like to add {name}? Enter Y or N: ")
    if choice.upper() == "Y":
        raw_scores = input(f"Enter {name}'s scores, seperated by commas: ")
        scores = [int(score) for score in raw_scores.split(",")]
        gradebook[name] = scores
        print(name, "added!")

    scores = gradebook[name]
    average = sum(scores)/len(scores)
    highest = max(scores)
    above_count = 0
    for s in scores:
        if s > average:
            above_count = above_count + 1
    sorted_scores = sorted(scores, reverse = True)
    
    print(f"Name: {name}")
    print(f"Scores: {scores}")
    print(f"\tAverage score: {average:.2f}")
    print(f"\tHighest score: {highest}")
    print(f"\tScores above average: {above_count}")
    print(f"\tSorted scores: {sorted_scores}")
