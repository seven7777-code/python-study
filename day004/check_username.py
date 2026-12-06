current_users=['Krien', 'Amy', 'Tom', 'Carry', 'Marry']
#current_users1=['krien', 'amy', 'tom', 'carry', 'marry']
current_users1=[]#创建current_user副本
for user in current_users:
    current_users1.append(user.lower())
new_users=['jonh', 'luke', 'Amy', 'TOM', 'lee']
for new_user in  new_users:
    if new_user.lower() in current_users1:
        print("请输入别的用户名")
    else:
        print("该用户名没有被使用")
