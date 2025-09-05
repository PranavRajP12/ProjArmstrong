num2=0
count=0
num3=0
num=int(input("Enter a number.  "))
num4=num
while num4>0:
        count=count+1
        num4=num4//10

while num2<count:
        num3=num3+((num//10**(count - num2 - 1))%10)**count
        num2=num2+1
        
if num3==num:
        print(num,"is an Armstrong number.")

else:
        print(num,"is not an Armstrong number.")





