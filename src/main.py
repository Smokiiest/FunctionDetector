'''
Main block of code, finds if sequence is linear or not
1. create a random set of numbers following a linear pattern
2. detect whether the set of numbers is linear or not
3.
'''

def randomGen():
    from random import randint
    num = []
    for i in range(5):
        num.append(randint(0,100))
    print(num)
    return num

def linearGen():
    from random import randint
    num = []
    digit = randint(0,100)
    step = randint(0,100)
    for i in range(5):
        digit += step
        num.append(digit)
    print(num)
    return num

def detectLinear(num):
    #linear functions has the same step
    
    step = num[1] - num[0]
    for i in range(len(num)-1):
        if num[i+1] - num[i] != step:
            return print("Not a linear function")
    print("It follows a linear pattern")





def main():
    detectLinear(randomGen())
    detectLinear(linearGen())
    

main()