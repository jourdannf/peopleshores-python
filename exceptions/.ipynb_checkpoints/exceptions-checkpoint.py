class OutOfBoundsError(Exception):
    """Called when values outside of minimum, maximum bounds"""

def divide(x,y):
    #minimum x, y is -20 and maximum is 20
    
    MINIMUM = -20
    MAXIMUM = 20

    if type(x) is str or type(y) is str:
        raise TypeError("Strings are not allowed")

    if x < MINIMUM or x > MAXIMUM:
        raise OutOfBoundsError("Your first value is below the minimum or above the maximum: ", x)
    elif y < MINIMUM or y > MAXIMUM:
        raise OutOfBoundsError("Your second value is below the minimum or above the maximum: ", y)
    
    print(x/y)
    
        
try:
    divide(6,3)
    divide("4", 3)
    divide(-30,5)
    divide(-5, 26)
except ValueError as e:
    print(e)
