import prob2mod

userinput = input("enter numbers: ")

createlist = [int(j) for j in userinput.split()]

print(createlist)

sumofnum = prob2mod.prob2(createlist)
print(f"sum of numbers in list is: {sumofnum}")
