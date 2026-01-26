import math
a,b,c,d,e = 9,8,12,33,5
total =   a + b + c + d + e 
mean = total / 5
mean_difference_a = (mean - a) ** 2 
mean_difference_b= (mean - b) ** 2 
mean_difference_c = (mean - c) ** 2 
mean_difference_d = (mean - d) ** 2 
mean_difference_e = (mean - e) ** 2 
total_2 = mean_difference_a + mean_difference_b + mean_difference_c + mean_difference_d + mean_difference_e
variance = total_2 / 5
sd = math.sqrt(variance)
print(sd)