my_list = [10, 20, 30, 40, 50]

try:
    index = int(input("Enter index: "))
    print("Element:", my_list[index])

except ValueError:
    print("Error: Please enter a valid integer index.")

except IndexError:
    print("Error: Index out of range.")
