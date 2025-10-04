def swap_numbers(a: int, b: int):
    a = a ^ b
    b = a ^ b
    a = a ^ b
    return a, b

print(swap_numbers(7, 3)) 
