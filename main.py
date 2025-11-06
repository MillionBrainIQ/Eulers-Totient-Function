import math

user_input = int(input("Provide a positive integer: "))

def totient(x):
    coprime_list = []
   
    if x==1:
        return 1
    
    for i in range(1,x):
        if math.gcd(x, i) == 1:
            coprime_list.append(i)
        
    return len(coprime_list), coprime_list
    


count, coprime_list = totient(user_input)

print(f"\n\u03C6({user_input}) = {count}")

print(f"\nThe amount of integers coprime with {user_input} is {count}")
print(f"\tThe numbers are: {coprime_list}")
