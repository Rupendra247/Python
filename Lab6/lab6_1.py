def view_contacts(contacts):
   print("\n view contacts")
   print('-' * 20)
   for i in range(len(contacts)):
      name, number = contacts[i]
      print(i + 1, name,number)

def add_contacts(contacts):
    print("\n view contacts")
    print('-' * 20)
    
    name = input('enter contact name: ')
    number = input('enter contact number: ')
    contacts.append((name, number))
    print(f"{name} has added to contact")

def delete_contacts(contacts):
   print("\n delet contact")
   print('-' * 20)
   
   view_contacts(contacts)
   choice = int(input('Enter the number of contact to delete: '))
   if 1 <= choice <= len(contacts):
        removed = contacts.pop(choice - 1)
        print(removed[0], "has been deleted.")
   else:
        print("Invalid selection.")

def main(contacts=[('stish', '123'),('Rita',"321")]): 
   while True: 
     print('Select an operation: ')
     print("v view contacts")
     print('a add contact')
     print('d delet contact')
     print('q quit')
     print("\n")
     print("Enter choice(v/a/d/q- to quit): ")

     choice = input('Enter your choice: ').lower()

     
     if choice == "v":
        view_contacts(contacts)

     elif choice == "a":
        add_contacts(contacts)

     elif choice == "d":
        delete_contacts(contacts)

     elif choice == "q":
        print("Goodbye")
        break

if __name__ == '__main__':
    main()
