favorite_languages={
    'jen': 'python',
    'sarah': 'c',
    'edward': 'rust',
    'phil': 'python',
}
people = ['jen', 'phil', 'mike', 'amy']
for person in people:
    if person in favorite_languages.keys():
        print(f"{person.title()},感谢")
    else:
        print(f"{person.title()},请参与调查")
