import math
def heron(a,b,c):
    s = a + b + c / 2
    s1 = s - a 
    s2 = s - b 
    s3 = s - c
    area = math.sqrt(s*s1*s2*s3) 
    return area
user_input = heron(2,3,4)
print(user_input)
