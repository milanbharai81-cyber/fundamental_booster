
print("Wlcome to the Data Analyzer and Transformer Program")

dataset = []
dataset_summary = {}

# Function 1: Input Data
def input_data():
    """This function is used to input 1D or 2D data."""

    global dataset

    print("\n1. Manual Data")
    print("2. Sample Data")

    choice = input("Enter Your Choice: ")

    print("\n1. 1D Data")
    print("2. 2D Data")

    dimension = input("Select Data Type: ")

    if choice == "1":

        if dimension == "1":

            values = input("Enter Numbers: ")
            dataset = [int(x) for x in values.split()]

        elif dimension == "2":

            rows = int(input("Enter Number of Rows: "))
            columns = int(input("Enter Number of Columns: "))

            dataset = []

            for i in range(rows):

                row = []

                for j in range(columns):

                    value = int(input("Enter Value: "))
                    row.append(value)

                dataset.append(row)

        else:
            print("Invalid Data Type!")
            return

    elif choice == "2":

        if dimension == "1":

            dataset = [54, 12, 90, 67, 34, 21]

        elif dimension == "2":

            dataset = [
                [12, 21, 34],
                [45, 56, 67]
            ]

        else:
            print("Invalid Data Type!")
            return

    else:
        print("Invalid Choice!")
        return

    print("\nData Input Successfully!")
    print("Your Data:", dataset)


# Function 2: Convert 2D Data into 1D
def get_values():
    """This function converts 2D list into 1D list."""

    if len(dataset) == 0:
        return []

    if isinstance(dataset[0], list):

        values = [x for row in dataset for x in row]

    else:

        values = dataset.copy()

    return values


# Function 3: Calculate Sum using *args
def calculate_sum(*args):
    """This function calculates sum using multiple arguments."""

    return sum(args)


# Function 4: Dataset Information using **kwargs
def dataset_info(**kwargs):
    """This function stores dataset information using keyword arguments."""

    return kwargs


# Function 5: Calculate Factorial using Recursion
def factorial(n):
    """This function calculates factorial using recursion."""

    if n == 0 or n == 1:
        return 1

    else:
        return n * factorial(n - 1)


# Function 6: Calculate Multiple Statistics
def calculate_statistics(values):
    """This function returns multiple statistical values."""

    global dataset_summary

    total = sum(values)
    maximum = max(values)
    minimum = min(values)

    average = total / len(values)

    sorted_values = sorted(values)

    middle = len(sorted_values) // 2

    if len(sorted_values) % 2 == 0:

        median = (
            sorted_values[middle - 1] +
            sorted_values[middle]
        ) / 2

    else:

        median = sorted_values[middle]

    dataset_summary = {
        "Total": total,
        "Count": len(values),
        "Average": average
    }

    return minimum, maximum, average, median, average


# Main Program
print("========================================")
print(" DATA ANALYZER AND TRANSFORMER PROGRAM")
print("========================================")

print("\nFunction Details:")
print(input_data.__doc__)
print(get_values.__doc__)
print(calculate_sum.__doc__)
print(dataset_info.__doc__)
print(factorial.__doc__)
print(calculate_statistics.__doc__)


while True:

    print("\n========== MAIN MENU ==========")

    print("1. Input Data")
    print("2. Display Data Summary")
    print("3. Calculate Factorial")
    print("4. Filter Data by Threshold")
    print("5. Sort Data")
    print("6. Display Dataset Statistics")
    print("7. Exit Program")

    choice = input("\nEnter Your Choice: ")

    try:

        # Option 1: Input Data
        if choice == "1":

            input_data()

        # Option 2: Display Data Summary
        elif choice == "2":

            print("\n--- Data Summary ---")

            values = get_values()

            if len(values) == 0:

                print("No Data Available!")

            else:

                total = calculate_sum(*values)

                info = dataset_info(
                    total=total,
                    count=len(values),
                    minimum=min(values),
                    maximum=max(values)
                )

                print("Total Elements:", info["count"])
                print("Minimum Value:", info["minimum"])
                print("Maximum Value:", info["maximum"])
                print("Sum of All Values:", info["total"])
                print("Average Value:", total / len(values))

                if isinstance(dataset[0], list):

                    print("\n2D Data Grid:")

                    for row in dataset:
                        print(row)

        # Option 3: Calculate Factorial
        elif choice == "3":

            print("\n--- Calculate Factorial ---")

            num = int(input("Enter a Number: "))

            if num < 0 or num > 900:

                print("Enter Number Between 0 and 900!")

            else:

                print("Factorial of", num, "is:", factorial(num))

        # Option 4: Filter Data by Threshold
        elif choice == "4":

            print("\n--- Filter Data ---")

            values = get_values()

            if len(values) == 0:

                print("No Data Available!")

            else:

                threshold = int(input("Enter Threshold Value: "))

                print("1. Above Threshold")
                print("2. Below Threshold")

                filter_choice = input("Enter Your Choice: ")

                if filter_choice == "1":

                    filtered = list(
                        filter(lambda x: x > threshold, values)
                    )

                elif filter_choice == "2":

                    filtered = list(
                        filter(lambda x: x < threshold, values)
                    )

                else:

                    print("Invalid Choice!")
                    filtered = []

                print("Filtered Data:", filtered)

                doubled = list(map(lambda x: x * 2, filtered))

                print("Doubled Filtered Data:", doubled)

        # Option 5: Sort Data
        elif choice == "5":

            print("\n--- Sort Data ---")

            values = get_values()

            if len(values) == 0:

                print("No Data Available!")

            else:

                print("1. Ascending Order")
                print("2. Descending Order")

                sort_choice = input("Enter Your Choice: ")

                if sort_choice == "1":

                    if isinstance(dataset[0], list):

                        sorted_data = sorted(values)

                    else:

                        dataset.sort()
                        sorted_data = dataset

                    print("Sorted Data:", sorted_data)

                elif sort_choice == "2":

                    if isinstance(dataset[0], list):

                        sorted_data = sorted(values, reverse=True)

                    else:

                        dataset.sort(reverse=True)
                        sorted_data = dataset

                    print("Sorted Data:", sorted_data)

                else:

                    print("Invalid Choice!")

        # Option 6: Display Dataset Statistics
        elif choice == "6":

            print("\n--- Dataset Statistics ---")

            values = get_values()

            if len(values) == 0:

                print("No Data Available!")

            else:

                minimum, maximum, mean, median, average = calculate_statistics(values)

                print("Minimum Value:", minimum)
                print("Maximum Value:", maximum)
                print("Mean Value:", mean)
                print("Median Value:", median)
                print("Average Value:", average)

                print("\nGlobal Dataset Summary:")
                print(dataset_summary)

        # Option 7: Exit
        elif choice == "7":

            print("\nThank You For Using Data Analyzer and Transformer Program.")
            print("Goodbye!")

            break

        else:

            print("Invalid Choice! Please Try Again.")

    except ValueError:

        print("Invalid Input! Please Enter Correct Values.")

    except Exception as e:

        print("Error:", e)
