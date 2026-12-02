#recursive function to obtain fibbonaci2 values
#fibbonaci2 begins with 0, 0, 1
#Every subsequent value is the sum of the values 1 and 3 positions prior
#So the first 10 fibbonaci2 values are 0, 0, 1, 1, 1, 2, 3, 4, 6, 9
def fibTwo(i):
    if (i == 0 or i == 1):
        return 0
    elif (i == 2):
        return 1
    else:
        return fibTwo(i - 1) + fibTwo(i - 3)


#       ---main program---
#request positive integers until a valid one is recieved
while True:
    try:
        count_left = int(input("Enter a natural number: "))
        if 1 <= count_left:
            break
        else:
            print("That isn't a natural number. Please try again.")
    except ValueError:
        print("Invalid input. Please try again.")

#print desired number of fibbonaci2 values
print(f"The first {count_left} fibbonaci2 numbers are:")
for i in range(count_left):
    print(str(fibTwo(i)))
