text = input("Enter a line of text: ")

file = open("output.txt", "w")
file.write(text)
file.close()

print("Text written to output.txt successfully.")
