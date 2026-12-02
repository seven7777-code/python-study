guests=['Krien','liuyifie','Newton']
print(f"{guests[0]},would you like to have a dinner with me?")
print(f"{guests[1]},would you like to have a dinner with me?")
print(f"{guests[-1]},would you like to have a dinner with me?")

print(f"\n{guests[-1]} couldn't make it to a dinner.")
guests[-1]='Amy'
print(f"{guests[0]},would you like to have a dinner with me?")
print(f"{guests[1]},would you like to have a dinner with me?")
print(f"{guests[-1]},would you like to have a dinner with me?")

print("\nI find a bigger table.")
guests.insert(0,'Shelton')
guests.insert(2,'CoCo')
guests.append('Alice')
print(f"{guests[0]},would you like to have a dinner with me?")
print(f"{guests[1]},would you like to have a dinner with me?")
print(f"{guests[2]},would you like to have a dinner with me?")
print(f"{guests[3]},would you like to have a dinner with me?")
print(f"{guests[-1]},would you like to have a dinner with me?")

print(len(guests))
print("\nI only invite two guests for the dinner.")
first_cancle=guests.pop()
print(f"{first_cancle},I am sorry.")
second_cancle=guests.pop()
print(f"{second_cancle},I am sorry.")
third_cancle=guests.pop()
print(f"{third_cancle},I am sorry.")
fourth_cancle=guests.pop()
print(f"{fourth_cancle},I am sorry.")
print(f"{guests[0]},You are still invited.")
print(f"{guests[1]},You are still invited.")
del guests[0]
del guests[0]
print(guests)


