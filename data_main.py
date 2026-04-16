from data_package import (
    remove_duplicates,
    strip_whitespaces,
    calculate_mean,
    find_maximum,
    find_minimum
)

data = input("Enter a comma-separated list of numbers (e.g., 12, 5, 12, 8 , 21): ")

try:
    split_data = data.split(",")
    cleaned_strings = strip_whitespaces(split_data)

    numbers = [float(x) for x in cleaned_strings]
    unique_numbers = remove_duplicates(numbers)

    print()
    print("Cleaned and unique data:", unique_numbers)
    print("--------------------")
    print("Mean:", round(calculate_mean(unique_numbers), 2))
    print("Maximum:", find_maximum(unique_numbers))
    print("Minimum:", find_minimum(unique_numbers))

except ValueError:
    print()
    print("Data Error: Please make sure you only enter numbers separated by commas.")