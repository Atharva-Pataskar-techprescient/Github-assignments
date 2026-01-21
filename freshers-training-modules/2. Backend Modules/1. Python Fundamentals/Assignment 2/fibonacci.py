num = int(input("Enter till which number fibonacci: "))
a = 0
b = 1

if num <= 0:
    print("Enter positive number")
elif num == 1:
    print(f"fibonacci series upto {num} terms")
    print(a)
else:
    print("fibonacci series")
    for i in range(num):
        print(a , end=" ")
        a , b = b , a + b
        
