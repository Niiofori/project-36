n = int(input("Enter a number: "))
temp = n
sum = 0
### Whether it is Armstrong Number or Not
l = len(str(n))
while(l):
 x = int(temp%10)
 sum += x**3
 temp = temp / 10
 l = l - 1
if sum == n:
  print("Armstrong Number")
else:
  print("Not an Armstrong Number")