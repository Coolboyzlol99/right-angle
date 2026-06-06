#Starting print
print("In this program I have made a right angled triangle pattern.")

#Taking input
number = int(input("Enter number of rows: "))

#Pattern
for i in range(number):
    for j in range(i + 1):
        print("* ", end="")
    print()