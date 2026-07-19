Week 1 Project — Python Basics
Data Science Internship | The Developers Arena | July 2026 Batch

*Project Overview
This is a beginner-level Python program that collects a user's personal details (name, age, and hobby)
through the terminal and then prints a friendly, personalized welcome message. The goal of this project was to practice the core building blocks of Python:
Taking input from a user with input()
Storing data in variables
Working with strings and f-strings for formatted output
Displaying output with print()

*Setup Instructions
Make sure Python 3 is installed on your system.
Check with: python3 --version
If not installed, download it from python.org
Alternative: run this project directly in Google Colab with no installation needed — this is how I built and tested it.

Clone or download this repository.
Open a terminal in the project folder.
Run the program:
python3 personal_intro.py
Follow the prompts and enter your details when asked.

*Code Structure
personal-intro-week1/
├── personal_intro.py   # Main program file
├── README.md           # Project documentation (this file)
├── requirements.txt     # Dependencies (none needed for this project)
└── screenshot.png       # Screenshot of the program running

*Technical Details / How I Met the Requirements
->input(): Used three times to ask the user for their name, age, and hobby, so the program is interactive rather than hardcoded.
->Variables: The answers are stored in name, age, and hobby,which act like labeled containers holding the user's data in memory.
->print(): Used to display the final welcome message back to the user.
->f-strings: Used to insert the variables directly into the welcome message (e.g. f"Welcome {name}!"), which is a clean way to combine text and variables without manually joining strings.
->String vs. numeric data: I learned that everything typed into input() is stored as text (a string) by default — I checked this using type() while building the project.

*Testing Evidence
The program was tested with the following sample input:
PromptSample InputName:Ammu Age:22 Hobby:Creating content around beauty and skincare

Sample Output:
Welcome Ammu!
You are 22 years old and love creating content around beauty and skincare.

The program was run multiple times with different inputs to confirm it handles different names, ages, and hobbies correctly without errors. See screenshot.png for a live run of the program in Google Colab.

*What I Learned
This week I learned the fundamentals of Python programming how to take input from a user, store it in variables, and use f-strings to build a personalized, readable message. I also learned a practical debugging.
lesson: when I first wrote the welcome message, my output accidentally read "love love creating content..." because my print statement already included the word "love" and my hobby answer also started with "love." This taught me that Python only does exactly what the code says, not what I intended — so testing  and reading your own output carefullymatters. I also learned how to properly export a Colab notebook as a clean .py file and upload a project to GitHub for the first time,including creating a repository and committing files directly to the main branch. This is my first step toward building more advanced data science programs in the coming weeks.
