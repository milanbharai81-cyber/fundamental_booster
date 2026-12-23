# Functional Treat
## Python - Data Science
### Data Analyzer and Transformer

## Project Description
Functional Treat is a menu-driven Python program that accepts numerical data in 1D or 2D form and performs basic data analysis and transformation.

## Objectives
- Accept manual or sample data.
- Support 1D and 2D lists.
- Display dataset summaries.
- Calculate factorial using recursion.
- Filter data using a threshold.
- Sort data in ascending or descending order.
- Display dataset statistics.

## Software Requirements
- Python 3
- Python IDLE, Visual Studio Code, or another Python editor
- No external libraries are required.

## Project Files
- `main.py` — main Python source code.
- `README.md` — project description and instructions.
- 'output.png' - project output
## How to Run
1. Install Python 3.
2. Open the folder containing `Functional_Treat.py`.
3. Open a terminal in that folder.
4. Run:

   ```bash
   python Functional_Treat.py
   ```

5. Select an option from the menu.

## Menu Options
1. **Input Data:** Enter manual numbers or choose sample data, in 1D or 2D.
2. **Display Data Summary:** Show count, minimum, maximum, sum, and average.
3. **Calculate Factorial:** Calculate factorial using recursion.
4. **Filter Data by Threshold:** Show values above or below a chosen threshold; also demonstrates `map()`.
5. **Sort Data:** Sort values in ascending or descending order.
6. **Display Dataset Statistics:** Show minimum, maximum, mean, median, and a global summary.
7. **Exit Program:** Close the program.

## Python Concepts Used
- Built-in functions: `len()`, `sum()`, `min()`, `max()`, `sorted()`, `isinstance()`
- User-defined functions
- `*args` and `**kwargs`
- Docstrings and `__doc__`
- Recursion
- Lambda expressions
- `global` keyword
- Returning multiple values
- 1D lists and nested lists (2D data)
- List comprehension
- `map()` and `filter()`
- Loops and conditional statements

## Notes and Limitations
- Data is stored in memory only and is cleared when the program exits.
- The program accepts integer values.
- For 2D data, summary and sorting operations use a flattened list of the values.
- The original 2D rows are shown in the data summary.
- Factorial input is limited to values from 0 to 900.



```

## Conclusion
This project demonstrates how Python functions and collection operations can be used to analyze and transform numerical data in a simple menu-driven application.
