# 📓 PR. 8 — NumPy Analyzer — Case-by-Case Explanation

## 📌 Project Description

This project is an interactive Python program that uses NumPy and object-oriented programming to create and analyze arrays. The current version of the program provides a simple menu-driven system where the user can create arrays, access elements, slice data, perform mathematical operations, combine or split arrays, search or sort values, and calculate statistics.

The application is built around a class named `DataAnalytics`, and all array-related operations are organized inside this class.


---
# 🔗 Resources

* Explanation video: https://drive.google.com/file/d/19_HcqQ5nyhIEDju1yACR9qs1h_KG-TtM/view?usp=sharing

---

# 🚀 Features

* Menu-driven interaction
* Create 1D, 2D, and 3D arrays
* Access elements using indexing
* Slice arrays using range-based input
* Perform arithmetic and matrix operations
* Combine or split arrays
* Search, sort, and filter values
* Compute summary statistics
* Calculate correlation inside the statistics section
* Use object-oriented programming concepts such as classes, methods, class methods, and static methods

---

# 📂 Project Structure

```bash
PR. 8
├── main.py
├── README.md
```

---

# Data structures & utilities used

* Class: `DataAnalytics` handles all array operations.
* NumPy Arrays: Used to store and process data efficiently.
* Input Handling: Takes user input for dimensions, indexes, ranges, and values.
* Exception Handling: Prevents crashes when invalid input is entered.
* Lists and Tuples: Used for input conversion and index handling.
* Functions and Methods: Separate reusable logic for each feature.

---

# 🧠 Code Explanation (summary)

The current version of the program creates an object of the `DataAnalytics` class and displays a menu. Depending on the user’s choice, it calls the related method.

Unlike the earlier version, this file uses a shorter menu with 6 main options. The first option performs creation, indexing, and slicing together. The statistics option also displays the total arrays created and the program information.

---

# 🧾 Main Menu Options

The current `main()` function contains the following options:

* 1 — Create a NumPy Array
* 2 — Perform Mathematical Operations
* 3 — Combine or Split Arrays
* 4 — Search, Sort, or Filter Arrays
* 5 — Compute Aggregates and Statistics
* 6 — Exit

---

# ▶️ How the Program Works

When the program starts, it creates an object of the `DataAnalytics` class and enters a loop. Each time the user chooses an option, the program calls the matching method.

The program continues until the user selects the exit option.

---

# ▶️ How to Run

Install NumPy if it is not already available:

```powershell
pip install numpy
```

Run the program from the project folder:

```powershell
python main.py
```

---

# Class and Constructor Explanation

## Class Definition

Code:

```python
class DataAnalytics:
```

Detailed explanation:

1. The `DataAnalytics` class groups all array-related operations into one structure.
2. Using a class improves code organization and readability.
3. Each method inside the class performs one specific task such as creation, indexing, slicing, or analysis.
4. This project follows the object-oriented programming approach.

---

## Constructor (`__init__`)

Code:

```python
def __init__(self):
    self.__array = None
```

Detailed explanation:

1. The constructor runs automatically when an object of the class is created.
2. `self.__array` stores the current array being used by the program.
3. Initially, it is set to `None`, which means no array exists yet.
4. This makes it easy to check whether the user has created an array before using other methods.

---

# Case 1 — Create a NumPy Array

Code:

```python
print("\nSelect the type of array to create:")
print("1. 1D Array")
print("2. 2D Array")
print("3. 3D Array")

choice = int(input("Enter your choice: "))
```

Detailed explanation:

1. This block shows the menu for choosing the type of array.
2. `print()` displays the available options to the user.
3. `input()` reads the selected option.
4. `int()` converts the input to an integer so it can be compared with the menu values.

### Part 2 — Creating 1D Arrays

```python
if choice == 1:
    size = int(input("Enter number of elements: "))
    elements = list(map(int, input(f"Enter {size} elements separated by space: ").split()))
    self.__array = np.array(elements)
```

Explanation:

1. If the user chooses 1D, the program asks for the number of elements.
2. `input()` reads the values as text.
3. `split()` separates the values into individual items.
4. `map(int, ...)` converts each value into an integer.
5. `np.array(elements)` converts the list into a NumPy array.

### Part 3 — Creating 2D Arrays

```python
elif choice == 2:
    rows = int(input("Enter number of rows: "))
    cols = int(input("Enter number of columns: "))
    total = rows * cols
    elements = list(map(int, input(f"Enter {total} elements separated by space: ").split()))
    self.__array = np.array(elements).reshape(rows, cols)
```

Explanation:

1. For a 2D array, the program asks for the number of rows and columns.
2. `total = rows * cols` calculates how many values the user must enter.
3. The values are collected as a list and reshaped into a 2D structure using `.reshape(rows, cols)`.

### Part 4 — Creating 3D Arrays

```python
elif choice == 3:
    depth = int(input("Enter depth: "))
    rows = int(input("Enter rows: "))
    cols = int(input("Enter columns: "))
    total = depth * rows * cols
    elements = list(map(int, input(f"Enter {total} elements separated by space: ").split()))
    self.__array = np.array(elements).reshape(depth, rows, cols)
```

Explanation:

1. For a 3D array, the program asks for depth, rows, and columns.
2. The total number of elements is calculated using all three dimensions.
3. `.reshape(depth, rows, cols)` makes the array 3-dimensional.

### Part 5 — Final Confirmation

```python
DataAnalytics.total_arrays += 1
print("\nArray created successfully:")
print(self.__array)
```

Explanation:

1. The class variable `total_arrays` is increased by one.
2. A success message is printed.
3. The newly created array is displayed for the user.

---

# Case 2 — Indexing

Code:

```python
if self.__array is None:
    print("No array found!")
    return
```

Detailed explanation:

1. This block checks whether an array exists before indexing.
2. If the array is missing, the method stops and shows a message.
3. This prevents errors caused by trying to access a nonexistent array.

### Part 2 — Reading the Index Input

```python
index = tuple(map(int, input("Enter index positions separated by space: ").split()))
print("Element:", self.__array[index])
```

Explanation:

1. The user enters the index positions.
2. `split()` separates the values.
3. `map(int, ...)` converts them into integers.
4. `tuple(...)` creates a tuple for NumPy indexing.
5. `self.__array[index]` returns the selected element.

---

# Case 3 — Slicing

Code:

```python
if self.__array.ndim == 1:
    rng = input("Enter slice range (start:end): ")
    start, end = map(int, rng.split(":"))
    print(self.__array[start:end])
```

Detailed explanation:

1. If the array is 1D, the user enters a slice range such as `1:4`.
2. `split(":")` separates the start and end values.
3. `map(int, ...)` converts them into integers.
4. `self.__array[start:end]` returns the sliced portion.

### Part 2 — Slicing 2D or Higher Arrays

```python
elif self.__array.ndim >= 2:
    row_range = input("Enter row range (start:end): ")
    col_range = input("Enter column range (start:end): ")
    rs, re = map(int, row_range.split(":"))
    cs, ce = map(int, col_range.split(":"))
    print(self.__array[rs:re, cs:ce])
```

Explanation:

1. For 2D or 3D arrays, the program asks for both row and column ranges.
2. The selected rows and columns are extracted as a smaller sub-array.
3. This helps the user view only part of the data.

---

# Case 4 — Mathematical Operations

Code:

```python
print("\nChoose a mathematical operation:")
print("1. Addition")
print("2. Subtraction")
print("3. Multiplication")
print("4. Division")
print("5. Dot Product")
print("6. Matrix Multiplication")
```

Detailed explanation:

1. This block shows the available mathematical choices.
2. The user selects one operation.
3. Each option uses a different NumPy method.

### Part 2 — Preparing the Second Array

```python
shape = self.__array.shape
size = self.__array.size

elements = list(map(int, input(f"Enter {size} elements for second array: ").split()))
second_array = np.array(elements).reshape(shape)
```

Explanation:

1. `shape` stores the dimensions of the current array.
2. `size` stores the total number of values.
3. The user enters values for a second array with the same structure.
4. `.reshape(shape)` keeps both arrays compatible.

### Part 3 — Applying the Operation

```python
if choice == 1:
    result = self.__array + second_array
elif choice == 2:
    result = self.__array - second_array
elif choice == 3:
    result = self.__array * second_array
elif choice == 4:
    result = self.__array / second_array
elif choice == 5:
    result = np.dot(self.__array.flatten(), second_array.flatten())
elif choice == 6:
    result = np.matmul(self.__array, second_array)
```

Explanation:

1. Each branch performs a different operation.
2. Arithmetic operations work element-wise.
3. `np.dot()` is used for dot product.
4. `np.matmul()` is used for matrix multiplication.

---

# Case 5 — Combine or Split Arrays

Code:

```python
print("\nChoose an option:")
print("1. Combine Arrays")
print("2. Split Array")
```

Detailed explanation:

1. This block gives the user two choices.
2. The first option combines arrays.
3. The second option splits one array into smaller parts.

### Part 2 — Combining Arrays

```python
combined = np.vstack((self.__array, second_array))
```

Explanation:

1. `np.vstack()` stacks two arrays vertically.
2. The result is a new combined array.
3. This is useful when the user wants to join datasets.

### Part 3 — Splitting Arrays

```python
sections = int(input("Enter number of splits: "))
split_array = np.array_split(self.__array, sections)

for arr in split_array:
    print(arr)
```

Explanation:

1. The user enters how many parts the array should be divided into.
2. `np.array_split()` splits the array evenly.
3. A loop prints each split array separately.

---

# Case 6 — Search, Sort, or Filter Arrays

Code:

```python
print("\nChoose an option:")
print("1. Search a value")
print("2. Sort the array")
print("3. Filter values")
```

Detailed explanation:

1. This block gives the user three choices.
2. The program can search for a value, sort the array, or filter values based on a condition.

### Part 2 — Search Operation

```python
value = int(input("Enter value to search: "))
positions = np.where(self.__array == value)
```

Explanation:

1. The user enters the value to search.
2. `self.__array == value` creates a comparison.
3. `np.where()` returns the matching positions.

### Part 3 — Sort Operation

```python
sorted_array = np.sort(self.__array)
```

Explanation:

1. `np.sort()` arranges the values in ascending order.
2. The sorted array is printed so the user can view it.

### Part 4 — Filter Operation

```python
condition = int(input("Show values greater than: "))
filtered = self.__array[self.__array > condition]
```

Explanation:

1. The user enters a threshold value.
2. `self.__array > condition` creates a true/false mask.
3. Only values greater than the threshold are kept in `filtered`.

---

# Case 7 — Aggregates and Statistics

Code:

```python
print("\nChoose an operation:")
print("1. Sum")
print("2. Mean")
print("3. Median")
print("4. Standard Deviation")
print("5. Variance")
print("6. Minimum")
print("7. Maximum")
print("8. Percentile")
```

Detailed explanation:

1. This block shows the statistics menu.
2. The user selects the operation they want to perform.

### Part 2 — Statistical Calculations

```python
if choice == 1:
    print("Sum:", np.sum(self.__array))
elif choice == 2:
    print("Mean:", np.mean(self.__array))
elif choice == 3:
    print("Median:", np.median(self.__array))
elif choice == 4:
    print("Standard Deviation:", np.std(self.__array))
elif choice == 5:
    print("Variance:", np.var(self.__array))
elif choice == 6:
    print("Minimum:", np.min(self.__array))
elif choice == 7:
    print("Maximum:", np.max(self.__array))
elif choice == 8:
    p = int(input("Enter percentile value: "))
    print(f"{p}th Percentile:", np.percentile(self.__array, p))
```

Explanation:

1. Each branch calculates one summary statistic.
2. These values are commonly used in data analysis.
3. The result is printed immediately for the user.

### Part 3 — Correlation Calculation

```python
size = self.__array.size
elements = list(map(int, input(f"Enter {size} elements for second array: ").split()))
second_array = np.array(elements).reshape(self.__array.shape)
corr = np.corrcoef(self.__array.flatten(), second_array.flatten())
print("\nCorrelation Coefficient Matrix:")
print(corr)
```

Explanation:

1. In the current file, correlation is executed inside the statistics section.
2. The user enters values for a second array.
3. `np.corrcoef()` calculates the relationship between the two arrays.
4. The result is printed as a matrix.

---

# Class Methods and Static Methods

## Class Method

Code:

```python
@classmethod
def total_created(cls):
    print(f"\nTotal Arrays Created: {cls.total_arrays}")
```

Explanation:

* A class method works with the class itself rather than a single object.
* It can access the class variable `total_arrays`.

## Static Method

Code:

```python
@staticmethod
def about():
    print("\nNumPy Analyzer using OOP and NumPy")
```

Explanation:

* A static method does not require access to `self` or `cls`.
* It is useful for showing general information about the program.

---

# Exception Handling Used

The program uses `try` and `except` blocks to handle invalid input safely.

Examples include:

* Invalid indexing
* Invalid slicing range
* Invalid menu selection
* Incorrect number of values entered

This prevents the program from crashing unexpectedly.

---

# Learning Outcomes

After completing this project, the following concepts were successfully implemented:

✅ NumPy Arrays

✅ 1D, 2D, and 3D Array Creation

✅ Indexing and Slicing

✅ Mathematical Operations

✅ Array Combination and Splitting

✅ Searching, Sorting, and Filtering

✅ Statistics and Aggregates

✅ Correlation Analysis

✅ Classes and Objects

✅ Class Methods and Static Methods
