num = int(input("Enter a number: "))

if num % 2 == 0:
    print("The number is even")
else:
    print("The number is odd")
if num<=1:
    print("the num is not prime")
else:
    is_prime=True

    for i in range(2,num):
        if num%i==0:
            is_prime=False
            break
    if is_prime:
        print("the num is prime")
    else:
        print("the num is not prime")
