try:
    text = input("Enter a number: ")
    num = int(text)

except ValueError:
    print("Error: Invalid integer input.")

else:
    print("Square =", num ** 2)

finally:
    print("Program finished")
