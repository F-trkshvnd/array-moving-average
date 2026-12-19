
import random

# Create an array containing 100 random integers
array1 = []

for i in range(100):
    number = random.randint(1, 100)
    array1.append(number)

# Create an empty array to store the averages
array2 = []

# Calculate the average of every three consecutive elements
for i in range(len(array1) - 2):
    average = (array1[i] + array1[i + 1] + array1[i + 2]) / 3
    array2.append(average)


print("Array 1 100 random integers:")
print(array1)

# Display the second array
print("\nArray 2 :")
print(array2)

# calculation details
print("\nCalculation details:")

for i in range(len(array2)):
    a = array1[i]
    b = array1[i + 1]
    c = array1[i + 2]

    print(
        f"Group {i + 1}: "
        f"{a}, {b}, {c} "
        f"=> Average = {array2[i]:.2f}"
    )

# number of elements in both arrays
print("\nNumber of elements in Array 1:", len(array1))
print("Number of elements in Array 2:", len(array2))
