import random as r
arr = []
b = None
c = 0
g = int(input("Enter 1 for Bubble sort, 2 for Insertion sort and 3 for Bogo sort= "))
if g == 1:
    while b != 0:
        b = int(input("enter a number or stop by entering 0= "))
        if b != 0:
            arr.append(b)
    print("The set of numbers as you entered is", arr)
    n = len(arr)
    for i in range(n - 1):
        swapped = False
        for j in range(n - i - 1):
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
                swapped = True
            c = c + 1
            display = arr.copy
            print(display, "this is step", j + 1)
        if swapped != True:
            break
    print("Bubble sort")
elif g == 2:
    while b != 0:
        b = int(input("Enter any number, to stop just enter 0 = "))
        if b != 0:
            arr.append(b)
    n = len(arr)
    for i in range(1, n):
        key = arr[i]
        j = i - 1
        while j >= 0 and arr[j] > key:
            arr[j + 1] = arr[j]
            j = j - 1
        arr[j + 1] = key
        if i <= n:
            c = c + 1
            print(arr, "this is step", c)
    print("Insertion sort")
elif g == 3:
    c=0
    while b != 0:
        b = int(input("Enter any number, to stop just enter 0 = "))
        if b != 0:
            arr.append(b)
    sorted = all(arr[i] <= arr[i + 1] for i in range(len(arr) - 1))
    while not sorted:
        r.shuffle(arr)
        c = c + 1
        sorted = all(arr[i] <= arr[i + 1] for i in range(len(arr) - 1))
        print(arr, "this is step", c)
    print("Bogo sort")
else:
    print("KERNAL ERROR! \nrestart program")