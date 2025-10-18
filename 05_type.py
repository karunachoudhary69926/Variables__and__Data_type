a = 78   # class 'int'
B = "hello"  # class 'str'
C = 38.9  # class 'float'
D = True  # class 'bool'  
E = None  # class 'NoneType'

t = type(a)   # class 'int'
T1 = type(B)   # class 'str'
T2 = type(C)  # class 'float'
T3 = type(D)  # class 'bool'
T4 = type(E)  # class 'NoneType'

print(t)
print(T1)
print(T2)
print(T3)
print(T4)   



# kisi bhi variable ko kisi bhi type ke variable ma badala ja sakta hai agar vo valid ho to
z = "29.45"
# z = float(z)  # ab z ka type float ho gaya hai
T = type(z)
print(T)
# str(38) = "38"    # integer to string
# int("45") = 45    # string to integer
# float("45.89") = 45.89   # string to float
# str(45.89) = "45.89"   # float to string
# int(45.89) = 45    # float to integer (decimal part will be removed)
# float(45) = 45.0   # integer to float.....an so on
