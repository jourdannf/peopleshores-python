import time

def logger(func):
    def inner(li):
        start = time.time()
        print(func(li))
        time_passed = time.time() - start
        print(func.__name__, "took", time_passed, "to run")
    return inner


@logger
def insertion_sort(li):
    for i in range(len(li)):
        pos = i 
        if i == 0:
            continue
        while li[pos] < li[pos - 1] and pos > 0:
            to_swap = li.pop(pos)
            li.insert(pos-1, to_swap)
            pos = i -1
    return li

@logger
def quick_sort(li):
    

insertion_sort([2,1,9,3,6,4])
                
    
            


