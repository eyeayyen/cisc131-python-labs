# CISC 131 Python Labs

Selected lab work from CISC 131 (Introduction to Programming in Python) at the University of St. Thomas, Fall 2025. Some labs were completed with partners, credited at the top of each file.

| File | What it does | Concepts |
|------|--------------|----------|
| [applicant_ranking.py](applicant_ranking.py) | Reads applicants from a CSV and ranks the top 10 by overall GPA, major GPA, or a weighted custom score | File I/O, dictionaries, sorting |
| [pretty_print.py](pretty_print.py) | Pretty-prints arbitrarily nested lists with indentation | Recursion |
| [day_of_year.py](day_of_year.py) | Validates a date and converts it to a day number, handling leap years | Conditionals, validation |
| [grade_graph.py](grade_graph.py) | Converts scores to letter grades and prints a text histogram | Lists, helper functions |
| [remove_duplicates.py](remove_duplicates.py) | Detects and removes duplicates, returning a new list or editing in place | List mutation, nested loops |
| [golf_scoring.py](golf_scoring.py) | Scores hands in the card game Golf and finds the winner(s) | String processing |
| [gcd.py](gcd.py) | Finds factors and the greatest common divisor of two numbers | Loops, list building |

## Running

Each file runs on its own with Python 3:

```
python day_of_year.py
```

`applicant_ranking.py` expects an `applicants.csv` in the same folder with the columns
`fname, lname, gender, age, overall_gpa, major_gpa, intro_gpa, intermediate_gpa, advanced_gpa, years_experience`.
