original = "Hello, World"
reversed_str = ""
i=len(original)-1
while i > -1:
    reversed_str += original[i]
    i-=1 
print(reversed_str)