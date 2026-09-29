"""
if 条件:
    条件成立执行的代码
"""

"""
#网吧上网 分析：年龄大于十八 输出：已经成年可以上网
age=20
if age >= 18:
    print('已经成年可以上网') #python用单引号引用
print('系统关闭')

#系统可以用户自己输入年龄
"""

"""
age = int(input('请输入您的年龄：'))#input直接输出的是字符串，需要比较的18是数字int，要进行强制转换
if age>=18:
    print(f'您的年龄是{age},已经成年可以上网')
    #f：告诉 Python，这个字符串是一个格式化字符串 {age}：表示把变量 age 的值放到这里
print('系统关闭')

#if-else
age = int(input('请输入您的年龄：'))
if age>=18:
    print(f'您的年龄是{age},已经成年可以上网')
else:
    print(f'您的年龄是{age}，小朋友，回家写作业')
print('系统关闭')
"""
#多重判断 if-elif-else
"""
if 条件一：
    成立执行的代码
elif 条件二：
    成立执行的代码
else：
    以上条件均不成立执行的代码    

age=int(input('请输入您的年龄：'))
if age<18:
    print(f'您输入的年龄为{age},为童工，不合法')
elif (age>=18) and (age<=60):#可以化简18<=age<=60
    print(f'您输入的年龄为{age},合法')
elif age>60:
    print(f'您输入的年龄为{age},退休')
"""
#猜拳游戏
"""
1.出拳
    玩家：手动输入
    电脑：1.固定：剪刀 2：随机
2.判断输赢
    2.1玩家获胜
    2.2平局
    2.3电脑获胜    


#出拳
#player:
player=int(input('请输入：石头--0，剪刀--1，布--2:'))
#computer
computer=1
#判断输赢
if ((player==0)and (computer==1)) or ((player==1)and (computer==2)) or ((player==2)and (computer==0)):
    print('player win')
elif player==computer:
    print('平局')
else:
    print('computer win')
"""
#随机做法
#导出random模块  import 模块名
#使用random模块中的随机整数功能 random.randint(开始，结束)
#import random
#num=random.randint(0,2)
#print(num)


#进阶版
"""
import  random
player=int(input('请输入：石头--0，剪刀--1，布--2:'))
#computer
computer=random.randint(0,2)
print(computer)
#判断输赢
if ((player==0)and (computer==1)) or ((player==1)and (computer==2)) or ((player==2)and (computer==0)):
    print('player win')
elif player==computer:
    print('平局')
else:
    print('computer win')
"""
#三目运算符
a=1
b=2
c=a if a>b else b
print(c)