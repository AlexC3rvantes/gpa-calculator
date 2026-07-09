# GPA Calculator

A simple command-line Python script that calculates a weighted GPA from a list of classes.

## What it does

- Asks how many classes you want to enter
- For each class, asks for your letter grade (A, B, C, D, or F) and the class type (Regular, Honors, or AP)
- Adds bonus points for weighted classes:
  - AP: +1.0
  - Honors: +0.5
  - Regular: no bonus
- Calculates and prints your overall weighted GPA

## How to run it

Make sure you have Python installed, then in your terminal:

```bash
python3 gpa-calculator.py
```

(On Windows, use `python gpa-calculator.py` if `python3` isn't recognized.)

## Example

```
=== Weighted GPA Calculator ===

How many classes? 3

Class 1:
  Letter grade (A/B/C/D/F): A
  Type (Regular/Honors/AP): AP

Class 2:
  Letter grade (A/B/C/D/F): B
  Type (Regular/Honors/AP): Honors

Class 3:
  Letter grade (A/B/C/D/F): A
  Type (Regular/Honors/AP): Regular

Your weighted GPA is: 4.17
```

## Possible future improvements

- Support +/- grades (e.g. A- = 3.7)
- Read classes from a CSV file instead of typing them in each time
- Add a simple GUI
