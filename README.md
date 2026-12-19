
# Exercise 1: Array Processing

## Description

This program generates an array containing 100 random integers
between 1 and 100.

It then creates a second array containing the average of every
three consecutive elements from the first array.

The program uses a sliding window approach, moving one position
forward each time.

Finally, both arrays and all calculation results are displayed
in the terminal.

## Requirements

- Python 3.x
- No external libraries required.

## How to Run

1. Open a terminal.
2. Navigate to the project directory.
3. Run the following command:

```bash
python main.py
```

On Linux or macOS, you can use:

```bash
python3 main.py
```

## How It Works

1. The `random` library generates 100 random integers.
2. The integers are stored in the first array (`array1`).
3. An empty second array (`array2`) is created.
4. A `for` loop selects three consecutive elements at a time.
5. The average of these three elements is calculated.
6. Each calculated average is stored in the second array.
7. Both arrays and the calculation details are printed.

## Example

If the first array starts with:

```text
[10, 20, 30, 40, 50]
```

The calculated averages are:

```text
(10 + 20 + 30) / 3 = 20
(20 + 30 + 40) / 3 = 30
(30 + 40 + 50) / 3 = 40
```

## Expected Result

- First array: 100 elements.
- Second array: 98 elements.

The number of averages is calculated using:

```text
100 - 3 + 1 = 98
```

## Project Structure

```text
Exercise_1/
│
├── main.py
└── README.md
```
