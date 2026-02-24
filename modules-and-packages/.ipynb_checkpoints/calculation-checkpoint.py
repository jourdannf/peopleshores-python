"""This is the calculation module which contains that addOne and subtractOne functions. Both functions take one integer argument each."""

import listoperations

def main():
    print("This is being called from the top level module")
    print(listoperations.addOne([2,5,9,22,4]))

if __name__=='__main__':
    main()
    
def addOne(n):
    return n+1

def subtractOne(n):
    return n-1

