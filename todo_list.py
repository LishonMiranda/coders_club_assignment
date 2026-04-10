import shelve
from termcolor import cprint


todo_list = shelve.open('todo_list')
current_id = todo_list.get('last_id', 0)    

def delete():
    print(f'These are the keys: {[i for i in todo_list.keys() if i != "last_id"]}')
    key = input("Enter the id for deletion: ")
    try:
        del todo_list[key]
    except:
        print("Invalid Key...")

def create():
    global current_id
    todo = input("Enter a new to-do: ")
    if not todo:
        print("Enter something....")
        return
    current_id += 1
    todo_list[str(current_id)] = todo

def view():
    for i in todo_list.keys():
        try:
            int(i)
            cprint(f"{i}: {todo_list[i]}", 'green', attrs=['bold'])
        except:
            continue 
def edit():
    key = input("Enter the id for the edit: ")
    if key in todo_list:
        todo = input("Enter the edited todo: ")
        if not todo:
            print("Enter something...", attrs=['bold'])
            return
        todo_list[key] = todo
    else:
        cprint("Invalid Key...", 'red', attrs=['bold'])

def main():
    global todo_list, current_id
    cprint("To Do List App".center(50, '-'), 'cyan', attrs=['bold'])
    while True:
        choice = input("Enter your choice:\n1.Delete todo\n2.Create todo\n3.View todo\n4.Edit todo\n5.Exit\n").strip()
        match choice:   
            case '1':                
                delete()
            case '2':                
                create()
            case '3':                
                view()
            case '4':                
                edit()
            case '5':
                todo_list['last_id'] = current_id
                todo_list.close()
                break
            case _:
                cprint("Invalid choice...", 'red', attrs=['bold'])


if __name__ == "__main__":    main()



