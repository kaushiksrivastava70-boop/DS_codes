i = 1
passes = 0
fails = 0
total = 0

highest = 0
lowest = 100

while i <= 15:
    marks = int(input("Enter marks of student {}: ".format(i)))

    # Classify marks
    if marks >= 90:
        print("Outstanding")
        passes += 1
    elif marks >= 75:
        print("Distinction")
        passes += 1
    elif marks >= 40:
        print("Pass")
        passes += 1
    else:
        print("Fail")
        fails += 1

    # Calculate highest and lowest
    if marks > highest:
        highest = marks

    if marks < lowest:
        lowest = marks

    total += marks
    i += 1

# Final results
print("\n----- Result Summary -----")
print("Number of Passes:", passes)
print("Number of Fails:", fails)
print("Highest Marks:", highest)
print("Lowest Marks:", lowest)
print("Average Marks:", total / 15)