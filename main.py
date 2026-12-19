
import random

# Create an array containing 100 random integers
array1 = []

for i in range(100):
    number = random.randint(1, 100)
    array1.append(number)

# Create an empty array to store weighted averages
array2 = []

# Calculate weighted average of every three consecutive elements
for i in range(len(array1) - 2):

    a = array1[i]
    b = array1[i + 1]
    c = array1[i + 2]

    # Generate random weights
    w1 = random.randint(1, 10)
    w2 = random.randint(1, 10)
    w3 = random.randint(1, 10)

    # Calculate weighted average
    weighted_average = (
        a * w1 + b * w2 + c * w3
    ) / (w1 + w2 + w3)

    array2.append(weighted_average)

# Display the first array
print("Array 1 (100 random integers):")
print(array1)

# Display the second array
print("\nArray 2 (Weighted Averages):")
print(array2)

# Display calculation details
print("\nCalculation details:")

for i in range(len(array2)):

    a = array1[i]
    b = array1[i + 1]
    c = array1[i + 2]

    # Generate the same weights used in calculation
    # (Weights are stored separately below in the improved version)

    print(
        f"Group {i + 1}: "
        f"{a}, {b}, {c} "
        f"=> Weighted Average = {array2[i]:.2f}"
    )

# Display number of elements
print("\nNumber of elements in Array 1:", len(array1))
print("Number of elements in Array 2:", len(array2))
