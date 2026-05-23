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
        num.append(randint(-100,100))
    num.sort()
    print(num)
    return num

def linearGen():
    from random import randint
    num = []
    #generate a random slope and a random starting point for testing 
    start = randint(-100,100)
    slope = randint(-100,100)
    yIntercept = randint(-100,100)
    for i in range(-3, 4):
        #using y = mx + c formula/function to create linear set of numbers
        digit = slope * (start+i) + yIntercept
        num.append(digit)
    print(num)
    return num

def detectLinear(num):
    #linear functions has the same step between numbers, aka a constant slope.
    step = num[1] - num[0]
    for i in range(len(num)-1):
        if num[i+1] - num[i] != step:
            return print("Not a linear function")
    print("It follows a linear pattern")





def main():
    detectLinear(randomGen())
    detectLinear(linearGen())
    

main()