

def solve_riddel()
    for i in range(100):
        if i & 2 == 1 and i % 3 != 0:
            return i
        return -1
    
result = solve_riddel()
print(f"Cücenin {result} tane şekeri var")
