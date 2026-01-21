def problem1(string):
    vowels = "aeiou"
    counter = 0
    
    for s in string:
        if s in vowels:
            counter += 1
    return counter

text = str(input("Enter the string: "))
result = problem1(text)
print(f"total vowels are {result}")
            
    
    