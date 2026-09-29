import random
number1=int(input('请输入数字：'))
number2=random.randint(1,100)
print(number2)
if number1<number2:
    print('小了')
elif number1>number2:
    print('大了')
elif number1==number2:
    print('恭喜猜对')