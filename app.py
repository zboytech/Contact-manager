import pandas as pd

database = []


def add():
    name = input('Please enter the new contacts name : ')
    number = input('Please enter the new contacts phone number: ')
    lnums = list(number)
    nspace = []
    for i in range(len(lnums)):
        if lnums[i] == ' ':
            continue
        nspace.append(lnums[i])
    if len(nspace) != 10:
        print('\nInvalid Phone Number. Returning to home screen')
    else:
        database.append([name.lower(),number])
        print('New contact added succesfully\n')
        print('Returning to home screen ...\n')
def remove():
    name = input('Please enter the name of the contact you wish to remove: ')
    for i in range(len(database)):
        if name.lower() in database[i]:
            index = i
            break
    database.pop(index)
    print('The contact was successfully removed\n')

def view():
    contacts = pd.DataFrame(database, columns = ['Name', 'Number'])
    print(contacts)
    print('      \n')
    home = input('Would you like to return to the home screen: ')
    if home.lower() != 'yes':
        print('Press enter to return to the Home Screen')
        temp = input()

close = True

while close:
    print('\n Welcome To Contact Manager\n')
    print('1: Add a contact')
    print('2: Remove a contact')
    print('3: View all Contacts')
    print('4: Exit\n')
    choice = int(input('What would you like to do: '))
    print('       \n')
    if choice == 1:
        add()
    elif choice == 2:
        remove()
    elif choice == 3:
        view()
    elif choice == 4:
        print('Terminating session ...\n')
        close = False