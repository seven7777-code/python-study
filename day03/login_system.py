count_num = 3
while count_num>0:
    username=input('输入用户名:')
    password=input('输入密码:')
    if (username== 'admin') and (password=='123456'):
        print('登陆成功')
        break
    else:
        count_num-=1
        print(f'用户名或密码错误,还有{count_num}次机会')


